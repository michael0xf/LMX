# Shaders, programs and uniforms — 1

Shaders, programs and uniforms — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2661) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\CreateGPUShader`](../../docs/core_catalog/bindings/image.lm2#L44659)

  Creates a shader to be used when creating a graphics pipeline.

  **Result:** a shader object on success, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateGPUShader`](../../docs/core_catalog/bindings/image.lm2#L44659):**

  ```lm2
  image\gpu\sdl\CreateGPUShader(input_device input_createinfo)
  ```

  <a id="worked-capi_82e0d8f475065ce9"></a>
  **LMX example · `SDL_CreateGPUShader`**

  Save the address returned by `CreateGPUShader` and check it before accessing the data.

  ```lm2
  @image\gpu\sdl\SDL_GPUShader: address := image\gpu\sdl\CreateGPUShader(device createinfo)
  int: hasAddress := address != 0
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

  Source: [SDL_gpu.h:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2705) · [LMX adapter: image.lm2:44650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44650) · [SDL_gpu.h:2778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2778) · [LMX adapter: image.lm2:44650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44650)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82e0d8f475065ce9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_CreateGPUShader](https://wiki.libsdl.org/SDL3/SDL_CreateGPUShader) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ReleaseGPUShader`](../../docs/core_catalog/bindings/image.lm2#L44416)

  Frees the given shader as soon as it is safe to do so.

  **Call shape [`SDL_ReleaseGPUShader`](../../docs/core_catalog/bindings/image.lm2#L44416):**

  ```lm2
  image\gpu\sdl\ReleaseGPUShader(input_device input_shader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must not reference the shader after calling this function.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1597)

  Source: [SDL_gpu.h:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3123) · [LMX adapter: image.lm2:44409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44409) · [SDL_gpu.h:3133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3133) · [LMX adapter: image.lm2:44409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44409)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_301af869f9a85e04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_ReleaseGPUShader](https://wiki.libsdl.org/SDL3/SDL_ReleaseGPUShader) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompileShader`](../../docs/core_catalog/bindings/image.lm2#L9145)

  **Call shape [`glCompileShader`](../../docs/core_catalog/bindings/image.lm2#L9145):**

  ```lm2
  image\gpu\sdl\glCompileShader(input_shader)
  ```

  Source: [SDL_opengl_glext.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1047) · [LMX adapter: image.lm2:9140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9140) · [glCompileShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompileShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23a55945ecc190ca).

  **Further reading:** [DevDocs: glCompileShader](https://devdocs.io/opengl~4/glcompileshader.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompileShaderARB`](../../docs/core_catalog/bindings/image.lm2#L6988)

  **Call shape [`glCompileShaderARB`](../../docs/core_catalog/bindings/image.lm2#L6988):**

  ```lm2
  image\gpu\sdl\glCompileShaderARB(input_shaderObj)
  ```

  Source: [SDL_opengl_glext.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4455) · [LMX adapter: image.lm2:6983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6983) · [gl.xml:9394](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9394)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89e343339944fcc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompileShaderIncludeARB`](../../docs/core_catalog/bindings/image.lm2#L39891)

  **Call shape [`glCompileShaderIncludeARB`](../../docs/core_catalog/bindings/image.lm2#L39891):**

  ```lm2
  image\gpu\sdl\glCompileShaderIncludeARB(input_shader input_count input_path input_length)
  ```

  Source: [SDL_opengl_glext.h:4543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4543) · [LMX adapter: image.lm2:39880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39880) · [gl.xml:9399](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9399)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0fad375836df1f3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateProgram`](../../docs/core_catalog/bindings/image.lm2#L46474)

  **Call shape [`glCreateProgram`](../../docs/core_catalog/bindings/image.lm2#L46474):**

  ```lm2
  image\gpu\sdl\glCreateProgram()
  ```

  Source: [SDL_opengl_glext.h:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1048) · [LMX adapter: image.lm2:46469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46469)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8385dd0231d3565e).

  **Further reading:** [DevDocs: glCreateProgram](https://devdocs.io/opengl~4/glcreateprogram.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L46458)

  **Call shape [`glCreateProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L46458):**

  ```lm2
  image\gpu\sdl\glCreateProgramObjectARB()
  ```

  Source: [SDL_opengl_glext.h:4456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4456) · [LMX adapter: image.lm2:46453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46453)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_342d23090b1f155c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29492)

  **Call shape [`glCreateProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29492):**

  ```lm2
  image\gpu\sdl\glCreateProgramPipelines(input_n input_pipelines)
  ```

  Source: [SDL_opengl_glext.h:3109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3109) · [LMX adapter: image.lm2:29485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29485) · [glCreateProgramPipelines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateProgramPipelines.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d698ab304e635bab).

  **Further reading:** [DevDocs: glCreateProgramPipelines](https://devdocs.io/opengl~4/glcreateprogrampipelines.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateShader`](../../docs/core_catalog/bindings/image.lm2#L5613)

  **Call shape [`glCreateShader`](../../docs/core_catalog/bindings/image.lm2#L5613):**

  ```lm2
  image\gpu\sdl\glCreateShader(input_type)
  ```

  Source: [SDL_opengl_glext.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1049) · [LMX adapter: image.lm2:5607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5607) · [glCreateShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14a0b40dfbe243d3).

  **Further reading:** [DevDocs: glCreateShader](https://devdocs.io/opengl~4/glcreateshader.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateShaderObjectARB`](../../docs/core_catalog/bindings/image.lm2#L5319)

  **Call shape [`glCreateShaderObjectARB`](../../docs/core_catalog/bindings/image.lm2#L5319):**

  ```lm2
  image\gpu\sdl\glCreateShaderObjectARB(input_shaderType)
  ```

  Source: [SDL_opengl_glext.h:4453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4453) · [LMX adapter: image.lm2:5312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5312) · [glCreateShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e4c6761bf5d2925).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L25409)

  **Call shape [`glCreateShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L25409):**

  ```lm2
  image\gpu\sdl\glCreateShaderProgramEXT(input_type input_string)
  ```

  Source: [SDL_opengl_glext.h:8435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8435) · [LMX adapter: image.lm2:25402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25402) · [gl.xml:10505](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10505)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d1ee7dd9bc1d8e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateShaderProgramv`](../../docs/core_catalog/bindings/image.lm2#L22322)

  **Call shape [`glCreateShaderProgramv`](../../docs/core_catalog/bindings/image.lm2#L22322):**

  ```lm2
  image\gpu\sdl\glCreateShaderProgramv(input_type input_count input_strings)
  ```

  Source: [SDL_opengl_glext.h:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2240) · [LMX adapter: image.lm2:22313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22313) · [gl.xml:10510](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10510)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7c5cc802f6a9977).

  **Further reading:** [DevDocs: glCreateShaderProgramv](https://devdocs.io/opengl~4/glcreateshaderprogram.xhtml#glCreateShaderProgramv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateShaderProgramvEXT`](../../docs/core_catalog/bindings/image.lm2#L22536)

  **Call shape [`glCreateShaderProgramvEXT`](../../docs/core_catalog/bindings/image.lm2#L22536):**

  ```lm2
  image\gpu\sdl\glCreateShaderProgramvEXT(input_type input_count input_strings)
  ```

  Source: [SDL_opengles2_gl2ext.h:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1904) · [LMX adapter: image.lm2:22526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22526) · [EXT_separate_shader_objects.gles.txt:368](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/extensions/EXT/EXT_separate_shader_objects.gles.txt#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5101409132a4d57d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L8456)

  **Call shape [`glDeleteFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L8456):**

  ```lm2
  image\gpu\sdl\glDeleteFragmentShaderATI(input_id)
  ```

  Source: [SDL_opengl_glext.h:6506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6506) · [LMX adapter: image.lm2:8431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8431) · [gl.xml:10742](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10742)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6083ef9abde863e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28663)

  **Call shape [`glDeleteNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28663):**

  ```lm2
  image\gpu\sdl\glDeleteNamedStringARB(input_namelen input_name)
  ```

  Source: [SDL_opengl_glext.h:4542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4542) · [LMX adapter: image.lm2:28656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28656) · [gl.xml:10775](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10775)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1a853471fdf14eb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteObjectARB`](../../docs/core_catalog/bindings/image.lm2#L6960)

  **Call shape [`glDeleteObjectARB`](../../docs/core_catalog/bindings/image.lm2#L6960):**

  ```lm2
  image\gpu\sdl\glDeleteObjectARB(input_obj)
  ```

  Source: [SDL_opengl_glext.h:4450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4450) · [LMX adapter: image.lm2:6955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6955) · [gl.xml:10786](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10786)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01df2511001a5094).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteProgram`](../../docs/core_catalog/bindings/image.lm2#L8920)

  **Call shape [`glDeleteProgram`](../../docs/core_catalog/bindings/image.lm2#L8920):**

  ```lm2
  image\gpu\sdl\glDeleteProgram(input_program)
  ```

  Source: [SDL_opengl_glext.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1050) · [LMX adapter: image.lm2:8910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8910) · [glDeleteProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b269258d5ba902a).

  **Further reading:** [DevDocs: glDeleteProgram](https://devdocs.io/opengl~4/gldeleteprogram.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29925)

  **Call shape [`glDeleteProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29925):**

  ```lm2
  image\gpu\sdl\glDeleteProgramPipelines(input_n input_pipelines)
  ```

  Source: [SDL_opengl_glext.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2242) · [LMX adapter: image.lm2:29918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29918) · [glDeleteProgramPipelines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteProgramPipelines.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d9ceb1be88f5276).

  **Further reading:** [DevDocs: glDeleteProgramPipelines](https://devdocs.io/opengl~4/gldeleteprogrampipelines.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L29936)

  **Call shape [`glDeleteProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L29936):**

  ```lm2
  image\gpu\sdl\glDeleteProgramPipelinesEXT(input_n input_pipelines)
  ```

  Source: [SDL_opengles2_gl2ext.h:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1905) · [LMX adapter: image.lm2:29929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29929) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3647f5667bb2c95).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L29947)

  **Call shape [`glDeleteProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L29947):**

  ```lm2
  image\gpu\sdl\glDeleteProgramsARB(input_n input_programs)
  ```

  Source: [SDL_opengl_glext.h:3579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3579) · [LMX adapter: image.lm2:29940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29940) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be3b2280e170ab29).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L29953)

  **Call shape [`glDeleteProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L29953):**

  ```lm2
  image\gpu\sdl\glDeleteProgramsNV(input_n input_programs)
  ```

  Source: [SDL_opengl_glext.h:12084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12084) · [LMX adapter: image.lm2:29940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29940) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ee542a0e0abe32e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteShader`](../../docs/core_catalog/bindings/image.lm2#L9150)

  **Call shape [`glDeleteShader`](../../docs/core_catalog/bindings/image.lm2#L9150):**

  ```lm2
  image\gpu\sdl\glDeleteShader(input_shader)
  ```

  Source: [SDL_opengl_glext.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1051) · [LMX adapter: image.lm2:9140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9140) · [glDeleteShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc86c3c0e8c2c2bf).

  **Further reading:** [DevDocs: glDeleteShader](https://devdocs.io/opengl~4/gldeleteshader.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L8461)

  **Call shape [`glDeleteVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L8461):**

  ```lm2
  image\gpu\sdl\glDeleteVertexShaderEXT(input_id)
  ```

  Source: [SDL_opengl_glext.h:9289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9289) · [LMX adapter: image.lm2:8431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8431) · [gl.xml:10947](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10947)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_10ce6871fcdc197c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetProgramBinarySourceQCOM`](../../docs/core_catalog/bindings/image.lm2#L33952)

  **Call shape [`glExtGetProgramBinarySourceQCOM`](../../docs/core_catalog/bindings/image.lm2#L33952):**

  ```lm2
  image\gpu\sdl\glExtGetProgramBinarySourceQCOM(input_program input_shadertype input_source input_length)
  ```

  Source: [SDL_opengles2_gl2ext.h:3879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3879) · [LMX adapter: image.lm2:33941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33941) · [gl.xml:12050](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12050)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c6f1c1bf8adef34).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtIsProgramBinaryQCOM`](../../docs/core_catalog/bindings/image.lm2#L8945)

  **Call shape [`glExtIsProgramBinaryQCOM`](../../docs/core_catalog/bindings/image.lm2#L8945):**

  ```lm2
  image\gpu\sdl\glExtIsProgramBinaryQCOM(input_program)
  ```

  Source: [SDL_opengles2_gl2ext.h:3878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3878) · [LMX adapter: image.lm2:8940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8940) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acf4bf2647ea0752).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L39801)

  **Call shape [`glGetProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L39801):**

  ```lm2
  image\gpu\sdl\glGetProgramBinary(input_program input_bufSize input_length input_binaryFormat input_binary)
  ```

  Source: [SDL_opengl_glext.h:2235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2235) · [LMX adapter: image.lm2:39787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39787) · [glGetProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramBinary.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77c21015bf462489).

  **Further reading:** [DevDocs: glGetProgramBinary](https://devdocs.io/opengl~4/glgetprogrambinary.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L39819)

  **Call shape [`glGetProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L39819):**

  ```lm2
  image\gpu\sdl\glGetProgramBinaryOES(input_program input_bufSize input_length input_binaryFormat input_binary)
  ```

  Source: [SDL_opengles2_gl2ext.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-408) · [LMX adapter: image.lm2:39805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39805) · [glGetProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramBinary.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54721b875ed166cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramResourceIndex`](../../docs/core_catalog/bindings/image.lm2#L35055)

  **Call shape [`glGetProgramResourceIndex`](../../docs/core_catalog/bindings/image.lm2#L35055):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceIndex(input_program input_programInterface input_name)
  ```

  Source: [SDL_opengl_glext.h:2786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2786) · [LMX adapter: image.lm2:35046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35046) · [gl.xml:14968](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14968)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc21477c7e015351).

  **Further reading:** [DevDocs: glGetProgramResourceIndex](https://devdocs.io/opengl~4/glgetprogramresourceindex.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramResourceLocation`](../../docs/core_catalog/bindings/image.lm2#L35035)

  **Call shape [`glGetProgramResourceLocation`](../../docs/core_catalog/bindings/image.lm2#L35035):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceLocation(input_program input_programInterface input_name)
  ```

  Source: [SDL_opengl_glext.h:2789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2789) · [LMX adapter: image.lm2:35026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35026) · [gl.xml:14974](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14974)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9666c9e529ce8b7b).

  **Further reading:** [DevDocs: glGetProgramResourceLocation](https://devdocs.io/opengl~4/glgetprogramresourcelocation.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramResourceLocationIndex`](../../docs/core_catalog/bindings/image.lm2#L35042)

  **Call shape [`glGetProgramResourceLocationIndex`](../../docs/core_catalog/bindings/image.lm2#L35042):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceLocationIndex(input_program input_programInterface input_name)
  ```

  Source: [SDL_opengl_glext.h:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2790) · [LMX adapter: image.lm2:35026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35026) · [gl.xml:14980](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14980)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e969a7900eb73df).

  **Further reading:** [DevDocs: glGetProgramResourceLocationIndex](https://devdocs.io/opengl~4/glgetprogramresourcelocationindex.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramResourceLocationIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L35068)

  **Call shape [`glGetProgramResourceLocationIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L35068):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceLocationIndexEXT(input_program input_programInterface input_name)
  ```

  Source: [SDL_opengles2_gl2ext.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1136) · [LMX adapter: image.lm2:35059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35059) · [gl.xml:14986](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14986)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_396b29119ad36e78).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramResourceName`](../../docs/core_catalog/bindings/image.lm2#L33394)

  **Call shape [`glGetProgramResourceName`](../../docs/core_catalog/bindings/image.lm2#L33394):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceName(input_program input_programInterface input_index input_bufSize input_length input_name)
  ```

  Source: [SDL_opengl_glext.h:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2787) · [LMX adapter: image.lm2:33379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33379) · [gl.xml:14992](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14992)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a9d9a7fc0a0d127).

  **Further reading:** [DevDocs: glGetProgramResourceName](https://devdocs.io/opengl~4/glgetprogramresourcename.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramResourcefvNV`](../../docs/core_catalog/bindings/image.lm2#L33453)

  **Call shape [`glGetProgramResourcefvNV`](../../docs/core_catalog/bindings/image.lm2#L33453):**

  ```lm2
  image\gpu\sdl\glGetProgramResourcefvNV(input_program input_programInterface input_index input_propCount input_props input_count input_length input_params)
  ```

  Source: [SDL_opengl_glext.h:11102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11102) · [LMX adapter: image.lm2:33434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33434) · [gl.xml:15001](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15001)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d202df39c9b47cbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramResourceiv`](../../docs/core_catalog/bindings/image.lm2#L33478)

  **Call shape [`glGetProgramResourceiv`](../../docs/core_catalog/bindings/image.lm2#L33478):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceiv(input_program input_programInterface input_index input_propCount input_props input_count input_length input_params)
  ```

  Source: [SDL_opengl_glext.h:2788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2788) · [LMX adapter: image.lm2:33458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33458) · [gl.xml:15012](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15012)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb339551ba168236).

  **Further reading:** [DevDocs: glGetProgramResourceiv](https://devdocs.io/opengl~4/glgetprogramresource.xhtml#glGetProgramResourceiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetShaderSource`](../../docs/core_catalog/bindings/image.lm2#L39767)

  **Call shape [`glGetShaderSource`](../../docs/core_catalog/bindings/image.lm2#L39767):**

  ```lm2
  image\gpu\sdl\glGetShaderSource(input_shader input_bufSize input_length input_source)
  ```

  Source: [SDL_opengl_glext.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1063) · [LMX adapter: image.lm2:39756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39756) · [glGetShaderSource.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShaderSource.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0669c49e2221ba24).

  **Further reading:** [DevDocs: glGetShaderSource](https://devdocs.io/opengl~4/glgetshadersource.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L26666)

  **Call shape [`glGetShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L26666):**

  ```lm2
  image\gpu\sdl\glGetShaderSourceARB(input_obj input_maxLength input_length input_source)
  ```

  Source: [SDL_opengl_glext.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4488) · [LMX adapter: image.lm2:26655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26655) · [gl.xml:15321](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15321)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d92de9828b0e0d35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTranslatedShaderSourceANGLE`](../../docs/core_catalog/bindings/image.lm2#L39782)

  **Call shape [`glGetTranslatedShaderSourceANGLE`](../../docs/core_catalog/bindings/image.lm2#L39782):**

  ```lm2
  image\gpu\sdl\glGetTranslatedShaderSourceANGLE(input_shader input_bufSize input_length input_source)
  ```

  Source: [SDL_opengles2_gl2ext.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-932) · [LMX adapter: image.lm2:39771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39771) · [gl.xml:15793](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15793)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_136f1d9a9003aea1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMaxShaderCompilerThreadsARB`](../../docs/core_catalog/bindings/image.lm2#L8298)

  **Call shape [`glMaxShaderCompilerThreadsARB`](../../docs/core_catalog/bindings/image.lm2#L8298):**

  ```lm2
  image\gpu\sdl\glMaxShaderCompilerThreadsARB(input_count)
  ```

  Source: [SDL_opengl_glext.h:4159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4159) · [LMX adapter: image.lm2:8293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8293) · [gl.xml:17969](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17969)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee1cf311061132df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMaxShaderCompilerThreadsKHR`](../../docs/core_catalog/bindings/image.lm2#L8303)

  **Call shape [`glMaxShaderCompilerThreadsKHR`](../../docs/core_catalog/bindings/image.lm2#L8303):**

  ```lm2
  image\gpu\sdl\glMaxShaderCompilerThreadsKHR(input_count)
  ```

  Source: [SDL_opengl_glext.h:5284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5284) · [LMX adapter: image.lm2:8293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8293) · [gl.xml:17965](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17965)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03e60d17ad2ff603).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L33894)

  **Call shape [`glProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L33894):**

  ```lm2
  image\gpu\sdl\glProgramBinary(input_program input_binaryFormat input_binary input_length)
  ```

  Source: [SDL_opengl_glext.h:2236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2236) · [LMX adapter: image.lm2:33883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33883) · [glProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramBinary.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_416832616e26228d).

  **Further reading:** [DevDocs: glProgramBinary](https://devdocs.io/opengl~4/glprogrambinary.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L33878)

  **Call shape [`glProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L33878):**

  ```lm2
  image\gpu\sdl\glProgramBinaryOES(input_program input_binaryFormat input_binary input_length)
  ```

  Source: [SDL_opengles2_gl2ext.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-409) · [LMX adapter: image.lm2:33867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33867) · [glProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramBinary.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52b8e162153b8fa2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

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

- [`image\gpu\SetGPURenderStateFragmentUniforms`](../../docs/core_catalog/bindings/image.lm2#L44929)

  Set fragment shader uniform variables in a custom GPU render state.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetGPURenderStateFragmentUniforms`](../../docs/core_catalog/bindings/image.lm2#L44929):**

  ```lm2
  image\gpu\sdl\SetGPURenderStateFragmentUniforms(input_state input_slot_index input_data input_length)
  ```

  <a id="worked-capi_d783f9c6f9e77727"></a>
  **LMX example · `SDL_SetGPURenderStateFragmentUniforms`**

  Record the answer from `SetGPURenderStateFragmentUniforms` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\SetGPURenderStateFragmentUniforms(state slot_index data length)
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

  Source: [SDL_render.h:2976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2976) · [LMX adapter: image.lm2:44916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44916) · [SDL_render.h:2994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2994) · [LMX adapter: image.lm2:44916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44916)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d783f9c6f9e77727).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_SetGPURenderStateFragmentUniforms](https://wiki.libsdl.org/SDL3/SDL_SetGPURenderStateFragmentUniforms) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glActiveProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L8915)

  **Call shape [`glActiveProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L8915):**

  ```lm2
  image\gpu\sdl\glActiveProgramEXT(input_program)
  ```

  Source: [SDL_opengl_glext.h:8434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8434) · [LMX adapter: image.lm2:8910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8910) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a904e6fecd285b80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glActiveShaderProgram`](../../docs/core_catalog/bindings/image.lm2#L8809)

  **Call shape [`glActiveShaderProgram`](../../docs/core_catalog/bindings/image.lm2#L8809):**

  ```lm2
  image\gpu\sdl\glActiveShaderProgram(input_pipeline input_program)
  ```

  Source: [SDL_opengl_glext.h:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2239) · [LMX adapter: image.lm2:8803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8803) · [glActiveShaderProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glActiveShaderProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc6cf6b64e5532a9).

  **Further reading:** [DevDocs: glActiveShaderProgram](https://devdocs.io/opengl~4/glactiveshaderprogram.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glActiveShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L8819)

  **Call shape [`glActiveShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L8819):**

  ```lm2
  image\gpu\sdl\glActiveShaderProgramEXT(input_pipeline input_program)
  ```

  Source: [SDL_opengles2_gl2ext.h:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1902) · [LMX adapter: image.lm2:8813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8813) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ad4da0658ed660f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAlphaFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L24167)

  **Call shape [`glAlphaFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L24167):**

  ```lm2
  image\gpu\sdl\glAlphaFragmentOp1ATI(input_op input_dst input_dstMod input_arg1 input_arg1Rep input_arg1Mod)
  ```

  Source: [SDL_opengl_glext.h:6514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6514) · [LMX adapter: image.lm2:24156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24156) · [gl.xml:7262](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7262)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e11743b5ecfb576a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAlphaFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L24228)

  **Call shape [`glAlphaFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L24228):**

  ```lm2
  image\gpu\sdl\glAlphaFragmentOp2ATI(input_op input_dst input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod)
  ```

  Source: [SDL_opengl_glext.h:6515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6515) · [LMX adapter: image.lm2:24214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24214) · [gl.xml:7271](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7271)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11254c8ff8a982fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAlphaFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L24270)

  **Call shape [`glAlphaFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L24270):**

  ```lm2
  image\gpu\sdl\glAlphaFragmentOp3ATI(input_op input_dst input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod input_arg3 input_arg3Rep input_arg3Mod)
  ```

  Source: [SDL_opengl_glext.h:6516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6516) · [LMX adapter: image.lm2:24253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24253) · [gl.xml:7283](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7283)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5116254a9e0ce235).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAttachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L6951)

  **Call shape [`glAttachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L6951):**

  ```lm2
  image\gpu\sdl\glAttachObjectARB(input_containerObj input_obj)
  ```

  Source: [SDL_opengl_glext.h:4457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4457) · [LMX adapter: image.lm2:6945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6945) · [gl.xml:7421](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7421)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7b593acfeaabeb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAttachShader`](../../docs/core_catalog/bindings/image.lm2#L8875)

  **Call shape [`glAttachShader`](../../docs/core_catalog/bindings/image.lm2#L8875):**

  ```lm2
  image\gpu\sdl\glAttachShader(input_program input_shader)
  ```

  Source: [SDL_opengl_glext.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1045) · [LMX adapter: image.lm2:8869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8869) · [glAttachShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glAttachShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0da02e3401669f3d).

  **Further reading:** [DevDocs: glAttachShader](https://devdocs.io/opengl~4/glattachshader.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L46492)

  **Call shape [`glBeginFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L46492):**

  ```lm2
  image\gpu\sdl\glBeginFragmentShaderATI()
  ```

  Source: [SDL_opengl_glext.h:6507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6507) · [LMX adapter: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46482)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce6997b6a22a7b99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L46497)

  **Call shape [`glBeginVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L46497):**

  ```lm2
  image\gpu\sdl\glBeginVertexShaderEXT()
  ```

  Source: [SDL_opengl_glext.h:9285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9285) · [LMX adapter: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46482)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91677fbe23073eaa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L42326)

  **Call shape [`glBindFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L42326):**

  ```lm2
  image\gpu\sdl\glBindFragDataLocation(input_program input_color input_name)
  ```

  Source: [SDL_opengl_glext.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1541) · [LMX adapter: image.lm2:42318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42318) · [gl.xml:7616](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7616)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_773e14d76797eb28).

  **Further reading:** [DevDocs: glBindFragDataLocation](https://devdocs.io/opengl~4/glbindfragdatalocation.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L42333)

  **Call shape [`glBindFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L42333):**

  ```lm2
  image\gpu\sdl\glBindFragDataLocationEXT(input_program input_color input_name)
  ```

  Source: [SDL_opengl_glext.h:7906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7906) · [LMX adapter: image.lm2:42318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42318) · [gl.xml:7622](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8258b5c4e9019e34).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindFragDataLocationIndexed`](../../docs/core_catalog/bindings/image.lm2#L42221)

  **Call shape [`glBindFragDataLocationIndexed`](../../docs/core_catalog/bindings/image.lm2#L42221):**

  ```lm2
  image\gpu\sdl\glBindFragDataLocationIndexed(input_program input_colorNumber input_index input_name)
  ```

  Source: [SDL_opengl_glext.h:1868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1868) · [LMX adapter: image.lm2:42212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42212) · [gl.xml:7629](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7629)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c25dc85605b69517).

  **Further reading:** [DevDocs: glBindFragDataLocationIndexed](https://devdocs.io/opengl~4/glbindfragdatalocationindexed.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindFragDataLocationIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L42234)

  **Call shape [`glBindFragDataLocationIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L42234):**

  ```lm2
  image\gpu\sdl\glBindFragDataLocationIndexedEXT(input_program input_colorNumber input_index input_name)
  ```

  Source: [SDL_opengles2_gl2ext.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1134) · [LMX adapter: image.lm2:42225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42225) · [gl.xml:7636](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7636)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90dc996b8237ca9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L8446)

  **Call shape [`glBindFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L8446):**

  ```lm2
  image\gpu\sdl\glBindFragmentShaderATI(input_id)
  ```

  Source: [SDL_opengl_glext.h:6505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6505) · [LMX adapter: image.lm2:8431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8431) · [gl.xml:7644](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7644)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdb6f1190e5e5888).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L5643)

  **Call shape [`glBindParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L5643):**

  ```lm2
  image\gpu\sdl\glBindParameterEXT(input_value)
  ```

  Source: [SDL_opengl_glext.h:9315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9315) · [LMX adapter: image.lm2:5638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5638) · [gl.xml:7707](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7707)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d411dbb2adb1e57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindProgramARB`](../../docs/core_catalog/bindings/image.lm2#L22964)

  **Call shape [`glBindProgramARB`](../../docs/core_catalog/bindings/image.lm2#L22964):**

  ```lm2
  image\gpu\sdl\glBindProgramARB(input_target input_program)
  ```

  Source: [SDL_opengl_glext.h:3578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3578) · [LMX adapter: image.lm2:22957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22957) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3960848456fbb665).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindProgramNV`](../../docs/core_catalog/bindings/image.lm2#L22813)

  **Call shape [`glBindProgramNV`](../../docs/core_catalog/bindings/image.lm2#L22813):**

  ```lm2
  image\gpu\sdl\glBindProgramNV(input_target input_id)
  ```

  Source: [SDL_opengl_glext.h:12083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12083) · [LMX adapter: image.lm2:22792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22792) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9b1b21a7df164bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L8837)

  **Call shape [`glBindProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L8837):**

  ```lm2
  image\gpu\sdl\glBindProgramPipeline(input_pipeline)
  ```

  Source: [SDL_opengl_glext.h:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2241) · [LMX adapter: image.lm2:8832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8832) · [glBindProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindProgramPipeline.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6825dc77e42cdc8).

  **Further reading:** [DevDocs: glBindProgramPipeline](https://devdocs.io/opengl~4/glbindprogrampipeline.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L8860)

  **Call shape [`glBindProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L8860):**

  ```lm2
  image\gpu\sdl\glBindProgramPipelineEXT(input_pipeline)
  ```

  Source: [SDL_opengles2_gl2ext.h:1903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1903) · [LMX adapter: image.lm2:8855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8855) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3591388159cf0815).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L8451)

  **Call shape [`glBindVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L8451):**

  ```lm2
  image\gpu\sdl\glBindVertexShaderEXT(input_id)
  ```

  Source: [SDL_opengl_glext.h:9287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9287) · [LMX adapter: image.lm2:8431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8431) · [gl.xml:7838](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7838)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ad5913ce74d01a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L24209)

  **Call shape [`glColorFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L24209):**

  ```lm2
  image\gpu\sdl\glColorFragmentOp1ATI(input_op input_dst input_dstMask input_dstMod input_arg1 input_arg1Rep input_arg1Mod)
  ```

  Source: [SDL_opengl_glext.h:6511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6511) · [LMX adapter: image.lm2:24197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24197) · [gl.xml:9106](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9106)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8eb0a675a1a6569c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L24248)

  **Call shape [`glColorFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L24248):**

  ```lm2
  image\gpu\sdl\glColorFragmentOp2ATI(input_op input_dst input_dstMask input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod)
  ```

  Source: [SDL_opengl_glext.h:6512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6512) · [LMX adapter: image.lm2:24233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24233) · [gl.xml:9116](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9116)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0d5057fb82b097ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L24293)

  **Call shape [`glColorFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L24293):**

  ```lm2
  image\gpu\sdl\glColorFragmentOp3ATI(input_op input_dst input_dstMask input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod input_arg3 input_arg3Rep input_arg3Mod)
  ```

  Source: [SDL_opengl_glext.h:6513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6513) · [LMX adapter: image.lm2:24275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24275) · [gl.xml:9129](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9129)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e0150dd567f46941).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDetachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L6941)

  **Call shape [`glDetachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L6941):**

  ```lm2
  image\gpu\sdl\glDetachObjectARB(input_containerObj input_attachedObj)
  ```

  Source: [SDL_opengl_glext.h:4452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4452) · [LMX adapter: image.lm2:6935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6935) · [gl.xml:11055](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11055)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e97cb098bc8f588).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDetachShader`](../../docs/core_catalog/bindings/image.lm2#L8881)

  **Call shape [`glDetachShader`](../../docs/core_catalog/bindings/image.lm2#L8881):**

  ```lm2
  image\gpu\sdl\glDetachShader(input_program input_shader)
  ```

  Source: [SDL_opengl_glext.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1052) · [LMX adapter: image.lm2:8869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8869) · [glDetachShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDetachShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e84cb4e9c56c60d).

  **Further reading:** [DevDocs: glDetachShader](https://devdocs.io/opengl~4/gldetachshader.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L46527)

  **Call shape [`glEndFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L46527):**

  ```lm2
  image\gpu\sdl\glEndFragmentShaderATI()
  ```

  Source: [SDL_opengl_glext.h:6508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6508) · [LMX adapter: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46482)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3f9bd13085a89c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L46552)

  **Call shape [`glEndVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L46552):**

  ```lm2
  image\gpu\sdl\glEndVertexShaderEXT()
  ```

  Source: [SDL_opengl_glext.h:9286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9286) · [LMX adapter: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46482)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ede8ccc82356e4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenVertexShadersEXT`](../../docs/core_catalog/bindings/image.lm2#L8990)

  **Call shape [`glGenVertexShadersEXT`](../../docs/core_catalog/bindings/image.lm2#L8990):**

  ```lm2
  image\gpu\sdl\glGenVertexShadersEXT(input_range)
  ```

  Source: [SDL_opengl_glext.h:9288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9288) · [LMX adapter: image.lm2:8980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8980) · [gl.xml:13011](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13011)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d46d1b7e0d57f90f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveSubroutineName`](../../docs/core_catalog/bindings/image.lm2#L33415)

  **Call shape [`glGetActiveSubroutineName`](../../docs/core_catalog/bindings/image.lm2#L33415):**

  ```lm2
  image\gpu\sdl\glGetActiveSubroutineName(input_program input_shadertype input_index input_bufSize input_length input_name)
  ```

  Source: [SDL_opengl_glext.h:2084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2084) · [LMX adapter: image.lm2:33398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33398) · [glGetActiveSubroutineName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_63e10693aa4b4ae5).

  **Further reading:** [DevDocs: glGetActiveSubroutineName](https://devdocs.io/opengl~4/glgetactivesubroutinename.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveSubroutineUniformName`](../../docs/core_catalog/bindings/image.lm2#L33429)

  **Call shape [`glGetActiveSubroutineUniformName`](../../docs/core_catalog/bindings/image.lm2#L33429):**

  ```lm2
  image\gpu\sdl\glGetActiveSubroutineUniformName(input_program input_shadertype input_index input_bufSize input_length input_name)
  ```

  Source: [SDL_opengl_glext.h:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2083) · [LMX adapter: image.lm2:33398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33398) · [glGetActiveSubroutineUniformName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineUniformName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14a8df0dcd5b0dcc).

  **Further reading:** [DevDocs: glGetActiveSubroutineUniformName](https://devdocs.io/opengl~4/glgetactivesubroutineuniformname.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveSubroutineUniformiv`](../../docs/core_catalog/bindings/image.lm2#L33250)

  **Call shape [`glGetActiveSubroutineUniformiv`](../../docs/core_catalog/bindings/image.lm2#L33250):**

  ```lm2
  image\gpu\sdl\glGetActiveSubroutineUniformiv(input_program input_shadertype input_index input_pname input_values)
  ```

  Source: [SDL_opengl_glext.h:2082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2082) · [LMX adapter: image.lm2:33234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33234) · [glGetActiveSubroutineUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a27c3f5036ec678).

  **Further reading:** [DevDocs: glGetActiveSubroutineUniformiv](https://devdocs.io/opengl~4/glgetactivesubroutineuniform.xhtml#glGetActiveSubroutineUniformiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveUniform`](../../docs/core_catalog/bindings/image.lm2#L41809)

  **Call shape [`glGetActiveUniform`](../../docs/core_catalog/bindings/image.lm2#L41809):**

  ```lm2
  image\gpu\sdl\glGetActiveUniform(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Source: [SDL_opengl_glext.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1056) · [LMX adapter: image.lm2:41778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41778) · [glGetActiveUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84cfdf313a24ea0a).

  **Further reading:** [DevDocs: glGetActiveUniform](https://devdocs.io/opengl~4/glgetactiveuniform.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveUniformARB`](../../docs/core_catalog/bindings/image.lm2#L26731)

  **Call shape [`glGetActiveUniformARB`](../../docs/core_catalog/bindings/image.lm2#L26731):**

  ```lm2
  image\gpu\sdl\glGetActiveUniformARB(input_programObj input_index input_maxLength input_length input_size input_type input_name)
  ```

  Source: [SDL_opengl_glext.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4485) · [LMX adapter: image.lm2:26703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26703) · [gl.xml:13108](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13108)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_704226775f15e6f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveUniformBlockName`](../../docs/core_catalog/bindings/image.lm2#L41754)

  **Call shape [`glGetActiveUniformBlockName`](../../docs/core_catalog/bindings/image.lm2#L41754):**

  ```lm2
  image\gpu\sdl\glGetActiveUniformBlockName(input_program input_uniformBlockIndex input_bufSize input_length input_uniformBlockName)
  ```

  Source: [SDL_opengl_glext.h:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1675) · [LMX adapter: image.lm2:41740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41740) · [glGetActiveUniformBlockName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformBlockName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2514615f1583564a).

  **Further reading:** [DevDocs: glGetActiveUniformBlockName](https://devdocs.io/opengl~4/glgetactiveuniformblockname.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveUniformBlockiv`](../../docs/core_catalog/bindings/image.lm2#L41133)

  **Call shape [`glGetActiveUniformBlockiv`](../../docs/core_catalog/bindings/image.lm2#L41133):**

  ```lm2
  image\gpu\sdl\glGetActiveUniformBlockiv(input_program input_uniformBlockIndex input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1674) · [LMX adapter: image.lm2:41123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41123) · [glGetActiveUniformBlock.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformBlock.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_410eeab8b5fcea2a).

  **Further reading:** [DevDocs: glGetActiveUniformBlockiv](https://devdocs.io/opengl~4/glgetactiveuniformblock.xhtml#glGetActiveUniformBlockiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveUniformName`](../../docs/core_catalog/bindings/image.lm2#L41773)

  **Call shape [`glGetActiveUniformName`](../../docs/core_catalog/bindings/image.lm2#L41773):**

  ```lm2
  image\gpu\sdl\glGetActiveUniformName(input_program input_uniformIndex input_bufSize input_length input_uniformName)
  ```

  Source: [SDL_opengl_glext.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1672) · [LMX adapter: image.lm2:41758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41758) · [glGetActiveUniformName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe330d668235d2b9).

  **Further reading:** [DevDocs: glGetActiveUniformName](https://devdocs.io/opengl~4/glgetactiveuniformname.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveUniformsiv`](../../docs/core_catalog/bindings/image.lm2#L40434)

  **Call shape [`glGetActiveUniformsiv`](../../docs/core_catalog/bindings/image.lm2#L40434):**

  ```lm2
  image\gpu\sdl\glGetActiveUniformsiv(input_program input_uniformCount input_uniformIndices input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1671) · [LMX adapter: image.lm2:40417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40417) · [glGetActiveUniformsiv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformsiv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_263bbe8ea515a1df).

  **Further reading:** [DevDocs: glGetActiveUniformsiv](https://devdocs.io/opengl~4/glgetactiveuniformsiv.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetAttachedShaders`](../../docs/core_catalog/bindings/image.lm2#L39835)

  **Call shape [`glGetAttachedShaders`](../../docs/core_catalog/bindings/image.lm2#L39835):**

  ```lm2
  image\gpu\sdl\glGetAttachedShaders(input_program input_maxCount input_count input_shaders)
  ```

  Source: [SDL_opengl_glext.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1057) · [LMX adapter: image.lm2:39824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39824) · [glGetAttachedShaders.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetAttachedShaders.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f268875bcba58ba7).

  **Further reading:** [DevDocs: glGetAttachedShaders](https://devdocs.io/opengl~4/glgetattachedshaders.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLinkProgram`](../../docs/core_catalog/bindings/image.lm2#L8925)

  **Call shape [`glLinkProgram`](../../docs/core_catalog/bindings/image.lm2#L8925):**

  ```lm2
  image\gpu\sdl\glLinkProgram(input_program)
  ```

  Source: [SDL_opengl_glext.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1073) · [LMX adapter: image.lm2:8910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8910) · [glLinkProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glLinkProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6445c3bf464b21ca).

  **Further reading:** [DevDocs: glLinkProgram](https://devdocs.io/opengl~4/gllinkprogram.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLinkProgramARB`](../../docs/core_catalog/bindings/image.lm2#L6969)

  **Call shape [`glLinkProgramARB`](../../docs/core_catalog/bindings/image.lm2#L6969):**

  ```lm2
  image\gpu\sdl\glLinkProgramARB(input_programObj)
  ```

  Source: [SDL_opengl_glext.h:4458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4458) · [LMX adapter: image.lm2:6964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6964) · [gl.xml:17292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17292)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5eff4fdde1c9a0b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameteri`](../../docs/core_catalog/bindings/image.lm2#L32019)

  **Call shape [`glProgramParameteri`](../../docs/core_catalog/bindings/image.lm2#L32019):**

  ```lm2
  image\gpu\sdl\glProgramParameteri(input_program input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2237) · [LMX adapter: image.lm2:32010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32010) · [glProgramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b4b00e5aa9ae3a1).

  **Further reading:** [DevDocs: glProgramParameteri](https://devdocs.io/opengl~4/glprogramparameter.xhtml#glProgramParameteri) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameteriARB`](../../docs/core_catalog/bindings/image.lm2#L32026)

  **Call shape [`glProgramParameteriARB`](../../docs/core_catalog/bindings/image.lm2#L32026):**

  ```lm2
  image\gpu\sdl\glProgramParameteriARB(input_program input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:3651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3651) · [LMX adapter: image.lm2:32010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32010) · [glProgramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67cdb5a8258b8927).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L32033)

  **Call shape [`glProgramParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L32033):**

  ```lm2
  image\gpu\sdl\glProgramParameteriEXT(input_program input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:7826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7826) · [LMX adapter: image.lm2:32010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32010) · [glProgramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03c1d54bba684d53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetAttachedObjectsARB`](../../docs/core_catalog/bindings/image.lm2#L26682)

  **Call shape [`glGetAttachedObjectsARB`](../../docs/core_catalog/bindings/image.lm2#L26682):**

  ```lm2
  image\gpu\sdl\glGetAttachedObjectsARB(input_containerObj input_maxCount input_count input_obj)
  ```

  Source: [SDL_opengl_glext.h:4483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4483) · [LMX adapter: image.lm2:26671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26671) · [gl.xml:13176](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13176)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aad335ffbb646d69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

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

- [`image\gpu\GetGPUShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L46936)

  Returns the supported shader formats for this GPU context.

  **Result:** a bitflag indicating which shader formats the driver is able to
  consume.

  **Call shape [`SDL_GetGPUShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L46936):**

  ```lm2
  image\gpu\sdl\GetGPUShaderFormats(input_device)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-787)

  Source: [SDL_gpu.h:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2477) · [LMX adapter: image.lm2:46929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46929) · [SDL_gpu.h:2486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2486) · [LMX adapter: image.lm2:46929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46929)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd3479b059b1ee64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_GetGPUShaderFormats](https://wiki.libsdl.org/SDL3/SDL_GetGPUShaderFormats) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L42556)

  **Call shape [`glGetFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L42556):**

  ```lm2
  image\gpu\sdl\glGetFragDataLocation(input_program input_name)
  ```

  Source: [SDL_opengl_glext.h:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1542) · [LMX adapter: image.lm2:42536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42536) · [gl.xml:13710](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13710)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77b38a24829684fe).

  **Further reading:** [DevDocs: glGetFragDataLocation](https://devdocs.io/opengl~4/glgetfragdatalocation.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L42562)

  **Call shape [`glGetFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L42562):**

  ```lm2
  image\gpu\sdl\glGetFragDataLocationEXT(input_program input_name)
  ```

  Source: [SDL_opengl_glext.h:7907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7907) · [LMX adapter: image.lm2:42536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42536) · [gl.xml:13715](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13715)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fdd728aecee358f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInvariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33922)

  **Call shape [`glGetInvariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33922):**

  ```lm2
  image\gpu\sdl\glGetInvariantBooleanvEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9321) · [LMX adapter: image.lm2:33913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33913) · [gl.xml:13996](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_226a09223a3e8bb3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInvariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L34054)

  **Call shape [`glGetInvariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L34054):**

  ```lm2
  image\gpu\sdl\glGetInvariantFloatvEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9323) · [LMX adapter: image.lm2:34045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34045) · [gl.xml:14002](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14002)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efeac21ce570e554).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInvariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L34331)

  **Call shape [`glGetInvariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L34331):**

  ```lm2
  image\gpu\sdl\glGetInvariantIntegervEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9322) · [LMX adapter: image.lm2:34322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34322) · [gl.xml:14008](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14008)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48b39584ff379429).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetLocalConstantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33929)

  **Call shape [`glGetLocalConstantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33929):**

  ```lm2
  image\gpu\sdl\glGetLocalConstantBooleanvEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9324) · [LMX adapter: image.lm2:33913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33913) · [gl.xml:14058](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14058)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d01ddac1cff0dd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetLocalConstantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L34061)

  **Call shape [`glGetLocalConstantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L34061):**

  ```lm2
  image\gpu\sdl\glGetLocalConstantFloatvEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9326) · [LMX adapter: image.lm2:34045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34045) · [gl.xml:14064](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14064)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef1574dc7f71ac73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetLocalConstantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L34338)

  **Call shape [`glGetLocalConstantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L34338):**

  ```lm2
  image\gpu\sdl\glGetLocalConstantIntegervEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9325) · [LMX adapter: image.lm2:34322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34322) · [gl.xml:14070](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14070)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93c2fbb5ef4249b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedProgramLocalParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L33633)

  **Call shape [`glGetNamedProgramLocalParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L33633):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramLocalParameterIivEXT(input_program input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7514) · [LMX adapter: image.lm2:33622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33622) · [gl.xml:14418](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14418)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f9122ae73e3bbdb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedProgramLocalParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L33686)

  **Call shape [`glGetNamedProgramLocalParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L33686):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramLocalParameterIuivEXT(input_program input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7515) · [LMX adapter: image.lm2:33675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33675) · [gl.xml:14425](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14425)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f19933dd6c9ff92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedProgramLocalParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L33601)

  **Call shape [`glGetNamedProgramLocalParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L33601):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramLocalParameterdvEXT(input_program input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7526) · [LMX adapter: image.lm2:33590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33590) · [gl.xml:14432](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14432)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b685bb2f8dbdd0a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedProgramLocalParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L33617)

  **Call shape [`glGetNamedProgramLocalParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L33617):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramLocalParameterfvEXT(input_program input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7527) · [LMX adapter: image.lm2:33606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33606) · [gl.xml:14439](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14439)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_668ce1a2e5424a93).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L31711)

  **Call shape [`glGetNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L31711):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramStringEXT(input_program input_target input_pname input_string)
  ```

  Source: [SDL_opengl_glext.h:7529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7529) · [LMX adapter: image.lm2:31701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31701) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f18e0ea939c4fa8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedProgramivEXT`](../../docs/core_catalog/bindings/image.lm2#L31796)

  **Call shape [`glGetNamedProgramivEXT`](../../docs/core_catalog/bindings/image.lm2#L31796):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramivEXT(input_program input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7528) · [LMX adapter: image.lm2:31786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31786) · [gl.xml:14453](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14453)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce56a27f66f65c05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28708)

  **Call shape [`glGetNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28708):**

  ```lm2
  image\gpu\sdl\glGetNamedStringARB(input_namelen input_name input_bufSize input_stringlen input_string)
  ```

  Source: [SDL_opengl_glext.h:4545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4545) · [LMX adapter: image.lm2:28695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28695) · [gl.xml:14472](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14472)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e23ca92bba4e3bfa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedStringivARB`](../../docs/core_catalog/bindings/image.lm2#L28690)

  **Call shape [`glGetNamedStringivARB`](../../docs/core_catalog/bindings/image.lm2#L28690):**

  ```lm2
  image\gpu\sdl\glGetNamedStringivARB(input_namelen input_name input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:4546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4546) · [LMX adapter: image.lm2:28679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28679) · [gl.xml:14480](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14480)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95b178185e45d4f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramEnvParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L24570)

  **Call shape [`glGetProgramEnvParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L24570):**

  ```lm2
  image\gpu\sdl\glGetProgramEnvParameterIivNV(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:10503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10503) · [LMX adapter: image.lm2:24561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24561) · [gl.xml:14847](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14847)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_beee7e30dd6cd4ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramEnvParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L24646)

  **Call shape [`glGetProgramEnvParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L24646):**

  ```lm2
  image\gpu\sdl\glGetProgramEnvParameterIuivNV(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:10504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10504) · [LMX adapter: image.lm2:24637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24637) · [gl.xml:14853](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14853)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b587a461445a74f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramEnvParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L24415)

  **Call shape [`glGetProgramEnvParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L24415):**

  ```lm2
  image\gpu\sdl\glGetProgramEnvParameterdvARB(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:3589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3589) · [LMX adapter: image.lm2:24406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24406) · [gl.xml:14859](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14859)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62470fa8503ed403).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramEnvParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L24514)

  **Call shape [`glGetProgramEnvParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L24514):**

  ```lm2
  image\gpu\sdl\glGetProgramEnvParameterfvARB(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3590) · [LMX adapter: image.lm2:24505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24505) · [gl.xml:14865](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14865)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c58ca8a2543dc63c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39737)

  **Call shape [`glGetProgramInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39737):**

  ```lm2
  image\gpu\sdl\glGetProgramInfoLog(input_program input_bufSize input_length input_infoLog)
  ```

  Source: [SDL_opengl_glext.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1060) · [LMX adapter: image.lm2:39726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39726) · [glGetProgramInfoLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramInfoLog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b191c6fba8d88279).

  **Further reading:** [DevDocs: glGetProgramInfoLog](https://devdocs.io/opengl~4/glgetprograminfolog.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramInterfaceiv`](../../docs/core_catalog/bindings/image.lm2#L31764)

  **Call shape [`glGetProgramInterfaceiv`](../../docs/core_catalog/bindings/image.lm2#L31764):**

  ```lm2
  image\gpu\sdl\glGetProgramInterfaceiv(input_program input_programInterface input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2785) · [LMX adapter: image.lm2:31754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31754) · [glGetProgramInterface.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramInterface.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f30a480afdef903).

  **Further reading:** [DevDocs: glGetProgramInterfaceiv](https://devdocs.io/opengl~4/glgetprograminterface.xhtml#glGetProgramInterfaceiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramLocalParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L24577)

  **Call shape [`glGetProgramLocalParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L24577):**

  ```lm2
  image\gpu\sdl\glGetProgramLocalParameterIivNV(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:10501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10501) · [LMX adapter: image.lm2:24561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24561) · [gl.xml:14886](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14886)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd359298ce3981e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramLocalParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L24653)

  **Call shape [`glGetProgramLocalParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L24653):**

  ```lm2
  image\gpu\sdl\glGetProgramLocalParameterIuivNV(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:10502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10502) · [LMX adapter: image.lm2:24637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24637) · [gl.xml:14892](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14892)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77b18fefed169ed2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramLocalParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L24422)

  **Call shape [`glGetProgramLocalParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L24422):**

  ```lm2
  image\gpu\sdl\glGetProgramLocalParameterdvARB(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:3591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3591) · [LMX adapter: image.lm2:24406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24406) · [gl.xml:14898](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b898ca69c7f21aeb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramLocalParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L24521)

  **Call shape [`glGetProgramLocalParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L24521):**

  ```lm2
  image\gpu\sdl\glGetProgramLocalParameterfvARB(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:3592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3592) · [LMX adapter: image.lm2:24505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24505) · [gl.xml:14904](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14904)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d5e2a98623e3a6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramNamedParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L40330)

  **Call shape [`glGetProgramNamedParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L40330):**

  ```lm2
  image\gpu\sdl\glGetProgramNamedParameterdvNV(input_id input_len input_name input_params)
  ```

  Source: [SDL_opengl_glext.h:10343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10343) · [LMX adapter: image.lm2:40319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40319) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a543ad9e1fd6252).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramNamedParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L40346)

  **Call shape [`glGetProgramNamedParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L40346):**

  ```lm2
  image\gpu\sdl\glGetProgramNamedParameterfvNV(input_id input_len input_name input_params)
  ```

  Source: [SDL_opengl_glext.h:10342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10342) · [LMX adapter: image.lm2:40335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40335) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e1a0523a4a2fd4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L23270)

  **Call shape [`glGetProgramParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L23270):**

  ```lm2
  image\gpu\sdl\glGetProgramParameterdvNV(input_target input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12087) · [LMX adapter: image.lm2:23259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23259) · [gl.xml:14926](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14926)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a5780114c8d5213).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L23294)

  **Call shape [`glGetProgramParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L23294):**

  ```lm2
  image\gpu\sdl\glGetProgramParameterfvNV(input_target input_index input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12088) · [LMX adapter: image.lm2:23275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23275) · [gl.xml:14934](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14934)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11a71086024dc15a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramPipelineInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39707)

  **Call shape [`glGetProgramPipelineInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39707):**

  ```lm2
  image\gpu\sdl\glGetProgramPipelineInfoLog(input_pipeline input_bufSize input_length input_infoLog)
  ```

  Source: [SDL_opengl_glext.h:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2297) · [LMX adapter: image.lm2:39693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39693) · [glGetProgramPipelineInfoLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramPipelineInfoLog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_946f580e6f43c619).

  **Further reading:** [DevDocs: glGetProgramPipelineInfoLog](https://devdocs.io/opengl~4/glgetprogrampipelineinfolog.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramPipelineInfoLogEXT`](../../docs/core_catalog/bindings/image.lm2#L39722)

  **Call shape [`glGetProgramPipelineInfoLogEXT`](../../docs/core_catalog/bindings/image.lm2#L39722):**

  ```lm2
  image\gpu\sdl\glGetProgramPipelineInfoLogEXT(input_pipeline input_bufSize input_length input_infoLog)
  ```

  Source: [SDL_opengles2_gl2ext.h:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1907) · [LMX adapter: image.lm2:39711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39711) · [gl.xml:14949](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14949)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f130381b85fcbc69).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramPipelineiv`](../../docs/core_catalog/bindings/image.lm2#L34466)

  **Call shape [`glGetProgramPipelineiv`](../../docs/core_catalog/bindings/image.lm2#L34466):**

  ```lm2
  image\gpu\sdl\glGetProgramPipelineiv(input_pipeline input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2245) · [LMX adapter: image.lm2:34456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34456) · [glGetProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramPipeline.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_773a79507df2e491).

  **Further reading:** [DevDocs: glGetProgramPipelineiv](https://devdocs.io/opengl~4/glgetprogrampipeline.xhtml#glGetProgramPipelineiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramPipelineivEXT`](../../docs/core_catalog/bindings/image.lm2#L34479)

  **Call shape [`glGetProgramPipelineivEXT`](../../docs/core_catalog/bindings/image.lm2#L34479):**

  ```lm2
  image\gpu\sdl\glGetProgramPipelineivEXT(input_pipeline input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1908) · [LMX adapter: image.lm2:34470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34470) · [gl.xml:14962](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14962)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_988dbe27b9cbf915).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramStageiv`](../../docs/core_catalog/bindings/image.lm2#L31782)

  **Call shape [`glGetProgramStageiv`](../../docs/core_catalog/bindings/image.lm2#L31782):**

  ```lm2
  image\gpu\sdl\glGetProgramStageiv(input_program input_shadertype input_pname input_values)
  ```

  Source: [SDL_opengl_glext.h:2087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2087) · [LMX adapter: image.lm2:31768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31768) · [glGetProgramStage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramStage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c5e7c5e2e81fafc).

  **Further reading:** [DevDocs: glGetProgramStageiv](https://devdocs.io/opengl~4/glgetprogramstage.xhtml#glGetProgramStageiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L16393)

  **Call shape [`glGetProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L16393):**

  ```lm2
  image\gpu\sdl\glGetProgramStringARB(input_target input_pname input_string)
  ```

  Source: [SDL_opengl_glext.h:3594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3594) · [LMX adapter: image.lm2:16385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16385) · [gl.xml:15030](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15030)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f62eebd61a34512f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramStringNV`](../../docs/core_catalog/bindings/image.lm2#L34779)

  **Call shape [`glGetProgramStringNV`](../../docs/core_catalog/bindings/image.lm2#L34779):**

  ```lm2
  image\gpu\sdl\glGetProgramStringNV(input_id input_pname input_program)
  ```

  Source: [SDL_opengl_glext.h:12090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12090) · [LMX adapter: image.lm2:34770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34770) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57aaac5ef7d6cceb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramSubroutineParameteruivNV`](../../docs/core_catalog/bindings/image.lm2#L24633)

  **Call shape [`glGetProgramSubroutineParameteruivNV`](../../docs/core_catalog/bindings/image.lm2#L24633):**

  ```lm2
  image\gpu\sdl\glGetProgramSubroutineParameteruivNV(input_target input_index input_param)
  ```

  Source: [SDL_opengl_glext.h:10522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10522) · [LMX adapter: image.lm2:24624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24624) · [gl.xml:15043](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15043)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35ccad34b92c5a87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramiv`](../../docs/core_catalog/bindings/image.lm2#L34498)

  **Call shape [`glGetProgramiv`](../../docs/core_catalog/bindings/image.lm2#L34498):**

  ```lm2
  image\gpu\sdl\glGetProgramiv(input_program input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1059) · [LMX adapter: image.lm2:34483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34483) · [glGetProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57e771111e381e16).

  **Further reading:** [DevDocs: glGetProgramiv](https://devdocs.io/opengl~4/glgetprogram.xhtml#glGetProgramiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramivARB`](../../docs/core_catalog/bindings/image.lm2#L16986)

  **Call shape [`glGetProgramivARB`](../../docs/core_catalog/bindings/image.lm2#L16986):**

  ```lm2
  image\gpu\sdl\glGetProgramivARB(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3593) · [LMX adapter: image.lm2:16886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16886) · [gl.xml:15056](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15056)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bdfafbaf0d148ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramivNV`](../../docs/core_catalog/bindings/image.lm2#L34272)

  **Call shape [`glGetProgramivNV`](../../docs/core_catalog/bindings/image.lm2#L34272):**

  ```lm2
  image\gpu\sdl\glGetProgramivNV(input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12089) · [LMX adapter: image.lm2:34256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34256) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2cd9aabd64d56922).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetShaderInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39752)

  **Call shape [`glGetShaderInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39752):**

  ```lm2
  image\gpu\sdl\glGetShaderInfoLog(input_shader input_bufSize input_length input_infoLog)
  ```

  Source: [SDL_opengl_glext.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1062) · [LMX adapter: image.lm2:39741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39741) · [glGetShaderInfoLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShaderInfoLog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04405dc1edcaec2e).

  **Further reading:** [DevDocs: glGetShaderInfoLog](https://devdocs.io/opengl~4/glgetshaderinfolog.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetShaderPrecisionFormat`](../../docs/core_catalog/bindings/image.lm2#L17233)

  **Call shape [`glGetShaderPrecisionFormat`](../../docs/core_catalog/bindings/image.lm2#L17233):**

  ```lm2
  image\gpu\sdl\glGetShaderPrecisionFormat(input_shadertype input_precisiontype input_range input_precision)
  ```

  Source: [SDL_opengl_glext.h:2232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2232) · [LMX adapter: image.lm2:17221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17221) · [glGetShaderPrecisionFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShaderPrecisionFormat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4204761f7b319695).

  **Further reading:** [DevDocs: glGetShaderPrecisionFormat](https://devdocs.io/opengl~4/glgetshaderprecisionformat.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetShaderiv`](../../docs/core_catalog/bindings/image.lm2#L34597)

  **Call shape [`glGetShaderiv`](../../docs/core_catalog/bindings/image.lm2#L34597):**

  ```lm2
  image\gpu\sdl\glGetShaderiv(input_shader input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1061) · [LMX adapter: image.lm2:34587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34587) · [glGetShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8297a8cc8d393213).

  **Further reading:** [DevDocs: glGetShaderiv](https://devdocs.io/opengl~4/glgetshader.xhtml#glGetShaderiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSubroutineIndex`](../../docs/core_catalog/bindings/image.lm2#L35098)

  **Call shape [`glGetSubroutineIndex`](../../docs/core_catalog/bindings/image.lm2#L35098):**

  ```lm2
  image\gpu\sdl\glGetSubroutineIndex(input_program input_shadertype input_name)
  ```

  Source: [SDL_opengl_glext.h:2081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2081) · [LMX adapter: image.lm2:35087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35087) · [glGetSubroutineIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSubroutineIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_467235329b68c898).

  **Further reading:** [DevDocs: glGetSubroutineIndex](https://devdocs.io/opengl~4/glgetsubroutineindex.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSubroutineUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L35083)

  **Call shape [`glGetSubroutineUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L35083):**

  ```lm2
  image\gpu\sdl\glGetSubroutineUniformLocation(input_program input_shadertype input_name)
  ```

  Source: [SDL_opengl_glext.h:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2080) · [LMX adapter: image.lm2:35072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35072) · [glGetSubroutineUniformLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSubroutineUniformLocation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24ef27094f7d03b2).

  **Further reading:** [DevDocs: glGetSubroutineUniformLocation](https://devdocs.io/opengl~4/glgetsubroutineuniformlocation.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformBlockIndex`](../../docs/core_catalog/bindings/image.lm2#L42609)

  **Call shape [`glGetUniformBlockIndex`](../../docs/core_catalog/bindings/image.lm2#L42609):**

  ```lm2
  image\gpu\sdl\glGetUniformBlockIndex(input_program input_uniformBlockName)
  ```

  Source: [SDL_opengl_glext.h:1673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1673) · [LMX adapter: image.lm2:42601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42601) · [glGetUniformBlockIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniformBlockIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f6c905e574db42e8).

  **Further reading:** [DevDocs: glGetUniformBlockIndex](https://devdocs.io/opengl~4/glgetuniformblockindex.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformBufferSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L35874)

  **Call shape [`glGetUniformBufferSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L35874):**

  ```lm2
  image\gpu\sdl\glGetUniformBufferSizeEXT(input_program input_location)
  ```

  <a id="worked-capi_0de22c7fc6106120"></a>
  **LMX example · `glGetUniformBufferSizeEXT`**

  Collect the inputs of `glGetUniformBufferSizeEXT` in one method description.

  ```lm2
  ReadGlGetUniformBufferSizeEXT:
      image\gpu\sdl\GLuint: program
      image\gpu\sdl\GLint: location
      return: image\gpu\sdl\GLAPI_GLint_APIENTRY
      run:
          return: image\gpu\sdl\glGetUniformBufferSizeEXT(program location)
  ```

  Calling `run` yields a `GLAPI_GLint_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:6814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6814) · [LMX adapter: image.lm2:35867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35867) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0de22c7fc6106120).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformIndices`](../../docs/core_catalog/bindings/image.lm2#L39875)

  **Call shape [`glGetUniformIndices`](../../docs/core_catalog/bindings/image.lm2#L39875):**

  ```lm2
  image\gpu\sdl\glGetUniformIndices(input_program input_uniformCount input_uniformNames input_uniformIndices)
  ```

  Source: [SDL_opengl_glext.h:1670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1670) · [LMX adapter: image.lm2:39864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39864) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93dbd120558b551b).

  **Further reading:** [DevDocs: glGetUniformIndices](https://devdocs.io/opengl~4/glgetuniformindices.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L42569)

  **Call shape [`glGetUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L42569):**

  ```lm2
  image\gpu\sdl\glGetUniformLocation(input_program input_name)
  ```

  Source: [SDL_opengl_glext.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1064) · [LMX adapter: image.lm2:42536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42536) · [glGetUniformLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniformLocation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d067f25ad65e1e0b).

  **Further reading:** [DevDocs: glGetUniformLocation](https://devdocs.io/opengl~4/glgetuniformlocation.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26763)

  **Call shape [`glGetUniformLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26763):**

  ```lm2
  image\gpu\sdl\glGetUniformLocationARB(input_programObj input_name)
  ```

  Source: [SDL_opengl_glext.h:4484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4484) · [LMX adapter: image.lm2:26750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26750) · [gl.xml:15824](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15824)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a0463ed1a36a772).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L35885)

  **Call shape [`glGetUniformOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L35885):**

  ```lm2
  image\gpu\sdl\glGetUniformOffsetEXT(input_program input_location)
  ```

  Source: [SDL_opengl_glext.h:6815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6815) · [LMX adapter: image.lm2:35878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35878) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4fee0c665fe04938).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformSubroutineuiv`](../../docs/core_catalog/bindings/image.lm2#L20668)

  **Call shape [`glGetUniformSubroutineuiv`](../../docs/core_catalog/bindings/image.lm2#L20668):**

  ```lm2
  image\gpu\sdl\glGetUniformSubroutineuiv(input_shadertype input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2086) · [LMX adapter: image.lm2:20656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20656) · [glGetUniformSubroutine.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniformSubroutine.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5d95af3915140eae).

  **Further reading:** [DevDocs: glGetUniformSubroutineuiv](https://devdocs.io/opengl~4/glgetuniformsubroutine.xhtml#glGetUniformSubroutineuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformdv`](../../docs/core_catalog/bindings/image.lm2#L38787)

  **Call shape [`glGetUniformdv`](../../docs/core_catalog/bindings/image.lm2#L38787):**

  ```lm2
  image\gpu\sdl\glGetUniformdv(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:2079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2079) · [LMX adapter: image.lm2:38778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38778) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b76c12e70b687dae).

  **Further reading:** [DevDocs: glGetUniformdv](https://devdocs.io/opengl~4/glgetuniform.xhtml#glGetUniformdv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformfv`](../../docs/core_catalog/bindings/image.lm2#L38801)

  **Call shape [`glGetUniformfv`](../../docs/core_catalog/bindings/image.lm2#L38801):**

  ```lm2
  image\gpu\sdl\glGetUniformfv(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1065) · [LMX adapter: image.lm2:38792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38792) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9125b4592ae72e57).

  **Further reading:** [DevDocs: glGetUniformfv](https://devdocs.io/opengl~4/glgetuniform.xhtml#glGetUniformfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L26621)

  **Call shape [`glGetUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L26621):**

  ```lm2
  image\gpu\sdl\glGetUniformfvARB(input_programObj input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:4486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4486) · [LMX adapter: image.lm2:26612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26612) · [gl.xml:15853](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15853)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cfba1ec5be066f8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L38829)

  **Call shape [`glGetUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L38829):**

  ```lm2
  image\gpu\sdl\glGetUniformi64vARB(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:3746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3746) · [LMX adapter: image.lm2:38820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38820) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8a8ab1822b2b4c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformi64vNV`](../../docs/core_catalog/bindings/image.lm2#L38843)

  **Call shape [`glGetUniformi64vNV`](../../docs/core_catalog/bindings/image.lm2#L38843):**

  ```lm2
  image\gpu\sdl\glGetUniformi64vNV(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:5881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5881) · [LMX adapter: image.lm2:38834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38834) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dda7f9e11a462929).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformiv`](../../docs/core_catalog/bindings/image.lm2#L38815)

  **Call shape [`glGetUniformiv`](../../docs/core_catalog/bindings/image.lm2#L38815):**

  ```lm2
  image\gpu\sdl\glGetUniformiv(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1066) · [LMX adapter: image.lm2:38806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38806) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2b27218f62fe739).

  **Further reading:** [DevDocs: glGetUniformiv](https://devdocs.io/opengl~4/glgetuniform.xhtml#glGetUniformiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L26635)

  **Call shape [`glGetUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L26635):**

  ```lm2
  image\gpu\sdl\glGetUniformivARB(input_programObj input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:4487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4487) · [LMX adapter: image.lm2:26626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26626) · [gl.xml:15878](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15878)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_15b62312cde93a38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L38878)

  **Call shape [`glGetUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L38878):**

  ```lm2
  image\gpu\sdl\glGetUniformui64vARB(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:3747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3747) · [LMX adapter: image.lm2:38869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38869) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ce9c478a51191fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38892)

  **Call shape [`glGetUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38892):**

  ```lm2
  image\gpu\sdl\glGetUniformui64vNV(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:5882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5882) · [LMX adapter: image.lm2:38883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38883) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff5f38608a3bce35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L38857)

  **Call shape [`glGetUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L38857):**

  ```lm2
  image\gpu\sdl\glGetUniformuiv(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1540) · [LMX adapter: image.lm2:38848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38848) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce3c0efc2865bc49).

  **Further reading:** [DevDocs: glGetUniformuiv](https://devdocs.io/opengl~4/glgetuniform.xhtml#glGetUniformuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformuivEXT`](../../docs/core_catalog/bindings/image.lm2#L38864)

  **Call shape [`glGetUniformuivEXT`](../../docs/core_catalog/bindings/image.lm2#L38864):**

  ```lm2
  image\gpu\sdl\glGetUniformuivEXT(input_program input_location input_params)
  ```

  Source: [SDL_opengl_glext.h:7905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7905) · [LMX adapter: image.lm2:38848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38848) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_586ed043481670b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVariantArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L34041)

  **Call shape [`glGetVariantArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L34041):**

  ```lm2
  image\gpu\sdl\glGetVariantArrayObjectfvATI(input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6644) · [LMX adapter: image.lm2:34032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34032) · [gl.xml:15921](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15921)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c0edff0efbdd98b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVariantArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L34301)

  **Call shape [`glGetVariantArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L34301):**

  ```lm2
  image\gpu\sdl\glGetVariantArrayObjectivATI(input_id input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6645) · [LMX adapter: image.lm2:34256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34256) · [gl.xml:15927](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15927)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01ff70fe4d94e938).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33936)

  **Call shape [`glGetVariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33936):**

  ```lm2
  image\gpu\sdl\glGetVariantBooleanvEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9317) · [LMX adapter: image.lm2:33913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33913) · [gl.xml:15933](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15933)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a8b20ea0cb6c26b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L34068)

  **Call shape [`glGetVariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L34068):**

  ```lm2
  image\gpu\sdl\glGetVariantFloatvEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9319) · [LMX adapter: image.lm2:34045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34045) · [gl.xml:15939](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15939)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24a80439e1d10a47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L34345)

  **Call shape [`glGetVariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L34345):**

  ```lm2
  image\gpu\sdl\glGetVariantIntegervEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9318) · [LMX adapter: image.lm2:34322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34322) · [gl.xml:15945](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15945)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e89b4fe40ad6984).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVariantPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L35417)

  **Call shape [`glGetVariantPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L35417):**

  ```lm2
  image\gpu\sdl\glGetVariantPointervEXT(input_id input_value input_data)
  ```

  Source: [SDL_opengl_glext.h:9320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9320) · [LMX adapter: image.lm2:35408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35408) · [gl.xml:15951](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15951)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_60794051731210a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformdv`](../../docs/core_catalog/bindings/image.lm2#L37750)

  **Call shape [`glGetnUniformdv`](../../docs/core_catalog/bindings/image.lm2#L37750):**

  ```lm2
  image\gpu\sdl\glGetnUniformdv(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:3121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3121) · [LMX adapter: image.lm2:37739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37739) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53b9ff2a4b89acf5).

  **Further reading:** [DevDocs: glGetnUniformdv](https://devdocs.io/opengl~4/glgetuniform.xhtml#glGetnUniformdv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformdvARB`](../../docs/core_catalog/bindings/image.lm2#L37758)

  **Call shape [`glGetnUniformdvARB`](../../docs/core_catalog/bindings/image.lm2#L37758):**

  ```lm2
  image\gpu\sdl\glGetnUniformdvARB(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4266) · [LMX adapter: image.lm2:37739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37739) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f91128b9989aa1a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformfv`](../../docs/core_catalog/bindings/image.lm2#L37774)

  **Call shape [`glGetnUniformfv`](../../docs/core_catalog/bindings/image.lm2#L37774):**

  ```lm2
  image\gpu\sdl\glGetnUniformfv(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:3122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3122) · [LMX adapter: image.lm2:37763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37763) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_809dad2a0fe6a77d).

  **Further reading:** [DevDocs: glGetnUniformfv](https://devdocs.io/opengl~4/glgetuniform.xhtml#glGetnUniformfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L37782)

  **Call shape [`glGetnUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L37782):**

  ```lm2
  image\gpu\sdl\glGetnUniformfvARB(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:4263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4263) · [LMX adapter: image.lm2:37763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37763) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a40b6072469cc887).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformfvEXT`](../../docs/core_catalog/bindings/image.lm2#L37797)

  **Call shape [`glGetnUniformfvEXT`](../../docs/core_catalog/bindings/image.lm2#L37797):**

  ```lm2
  image\gpu\sdl\glGetnUniformfvEXT(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:1778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1778) · [LMX adapter: image.lm2:37786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37786) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ea54e4d00940614).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformfvKHR`](../../docs/core_catalog/bindings/image.lm2#L37805)

  **Call shape [`glGetnUniformfvKHR`](../../docs/core_catalog/bindings/image.lm2#L37805):**

  ```lm2
  image\gpu\sdl\glGetnUniformfvKHR(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-175) · [LMX adapter: image.lm2:37786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37786) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6b76f16c80e0818).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L37868)

  **Call shape [`glGetnUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L37868):**

  ```lm2
  image\gpu\sdl\glGetnUniformi64vARB(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:3748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3748) · [LMX adapter: image.lm2:37857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37857) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a68d2ee4e6f2cb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformiv`](../../docs/core_catalog/bindings/image.lm2#L37821)

  **Call shape [`glGetnUniformiv`](../../docs/core_catalog/bindings/image.lm2#L37821):**

  ```lm2
  image\gpu\sdl\glGetnUniformiv(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3123) · [LMX adapter: image.lm2:37810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37810) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f05d2b92e2dcc7b).

  **Further reading:** [DevDocs: glGetnUniformiv](https://devdocs.io/opengl~4/glgetuniform.xhtml#glGetnUniformiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L37829)

  **Call shape [`glGetnUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L37829):**

  ```lm2
  image\gpu\sdl\glGetnUniformivARB(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:4264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4264) · [LMX adapter: image.lm2:37810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37810) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41830985cf34d8d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformivEXT`](../../docs/core_catalog/bindings/image.lm2#L37844)

  **Call shape [`glGetnUniformivEXT`](../../docs/core_catalog/bindings/image.lm2#L37844):**

  ```lm2
  image\gpu\sdl\glGetnUniformivEXT(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1779) · [LMX adapter: image.lm2:37833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37833) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c58875c17c7a20b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformivKHR`](../../docs/core_catalog/bindings/image.lm2#L37852)

  **Call shape [`glGetnUniformivKHR`](../../docs/core_catalog/bindings/image.lm2#L37852):**

  ```lm2
  image\gpu\sdl\glGetnUniformivKHR(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-176) · [LMX adapter: image.lm2:37833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37833) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8affaf553839bf7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37923)

  **Call shape [`glGetnUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37923):**

  ```lm2
  image\gpu\sdl\glGetnUniformui64vARB(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:3749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3749) · [LMX adapter: image.lm2:37912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37912) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7b0d1af469941ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L37884)

  **Call shape [`glGetnUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L37884):**

  ```lm2
  image\gpu\sdl\glGetnUniformuiv(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:3124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3124) · [LMX adapter: image.lm2:37873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37873) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6de17fb7787c8914).

  **Further reading:** [DevDocs: glGetnUniformuiv](https://devdocs.io/opengl~4/glgetuniform.xhtml#glGetnUniformuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformuivARB`](../../docs/core_catalog/bindings/image.lm2#L37892)

  **Call shape [`glGetnUniformuivARB`](../../docs/core_catalog/bindings/image.lm2#L37892):**

  ```lm2
  image\gpu\sdl\glGetnUniformuivARB(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengl_glext.h:4265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4265) · [LMX adapter: image.lm2:37873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37873) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2c193529904a024).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformuivKHR`](../../docs/core_catalog/bindings/image.lm2#L37907)

  **Call shape [`glGetnUniformuivKHR`](../../docs/core_catalog/bindings/image.lm2#L37907):**

  ```lm2
  image\gpu\sdl\glGetnUniformuivKHR(input_program input_location input_bufSize input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-177) · [LMX adapter: image.lm2:37896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37896) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61093158888a6f22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28652)

  **Call shape [`glIsNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28652):**

  ```lm2
  image\gpu\sdl\glIsNamedStringARB(input_namelen input_name)
  ```

  Source: [SDL_opengl_glext.h:4544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4544) · [LMX adapter: image.lm2:28645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28645) · [gl.xml:16969](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16969)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8dd5521098fd4234).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsProgram`](../../docs/core_catalog/bindings/image.lm2#L8901)

  **Call shape [`glIsProgram`](../../docs/core_catalog/bindings/image.lm2#L8901):**

  ```lm2
  image\gpu\sdl\glIsProgram(input_program)
  ```

  Source: [SDL_opengl_glext.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1071) · [LMX adapter: image.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8896) · [glIsProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb235b0160e97adb).

  **Further reading:** [DevDocs: glIsProgram](https://devdocs.io/opengl~4/glisprogram.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsProgramARB`](../../docs/core_catalog/bindings/image.lm2#L8906)

  **Call shape [`glIsProgramARB`](../../docs/core_catalog/bindings/image.lm2#L8906):**

  ```lm2
  image\gpu\sdl\glIsProgramARB(input_program)
  ```

  Source: [SDL_opengl_glext.h:3595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3595) · [LMX adapter: image.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8896) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_932facf509930c4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsProgramNV`](../../docs/core_catalog/bindings/image.lm2#L8407)

  **Call shape [`glIsProgramNV`](../../docs/core_catalog/bindings/image.lm2#L8407):**

  ```lm2
  image\gpu\sdl\glIsProgramNV(input_id)
  ```

  Source: [SDL_opengl_glext.h:12096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12096) · [LMX adapter: image.lm2:8397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8397) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecc86de5ebbe7b70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L8828)

  **Call shape [`glIsProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L8828):**

  ```lm2
  image\gpu\sdl\glIsProgramPipeline(input_pipeline)
  ```

  Source: [SDL_opengl_glext.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2244) · [LMX adapter: image.lm2:8823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8823) · [glIsProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsProgramPipeline.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce2e1b5d8035b79d).

  **Further reading:** [DevDocs: glIsProgramPipeline](https://devdocs.io/opengl~4/glisprogrampipeline.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L8851)

  **Call shape [`glIsProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L8851):**

  ```lm2
  image\gpu\sdl\glIsProgramPipelineEXT(input_pipeline)
  ```

  Source: [SDL_opengles2_gl2ext.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1909) · [LMX adapter: image.lm2:8846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8846) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f649dd34d4c4816).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsShader`](../../docs/core_catalog/bindings/image.lm2#L9136)

  **Call shape [`glIsShader`](../../docs/core_catalog/bindings/image.lm2#L9136):**

  ```lm2
  image\gpu\sdl\glIsShader(input_shader)
  ```

  Source: [SDL_opengl_glext.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1072) · [LMX adapter: image.lm2:9131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9131) · [glIsShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_783bb6dfb19841b8).

  **Further reading:** [DevDocs: glIsShader](https://devdocs.io/opengl~4/glisshader.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsVariantEnabledEXT`](../../docs/core_catalog/bindings/image.lm2#L31031)

  **Call shape [`glIsVariantEnabledEXT`](../../docs/core_catalog/bindings/image.lm2#L31031):**

  ```lm2
  image\gpu\sdl\glIsVariantEnabledEXT(input_id input_cap)
  ```

  Source: [SDL_opengl_glext.h:9316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9316) · [LMX adapter: image.lm2:31024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31024) · [gl.xml:17105](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17105)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f0e2918a6c6cbf9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-shaders-uniform"></a>
### Scalar and vector uniforms

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `count`, `value` | Value array and scalar/vector record count: one Uniform3*v record contains three components. In UniformSubroutinesuiv, count is the number of subroutine indices. |
| `program`, `location` | Program and uniform location. Variants without program modify the current program. |
| `v0`, `v1`, `v2`, `x`, `y`, `z` | Individual scalar/vector components. |
| `command_buffer`, `slot_index`, `data`, `length` | Command buffer, uniform-block slot and supplied data block. length bounds copied data in bytes. |

- [`image\gpu\PushGPUComputeUniformData`](../../docs/core_catalog/bindings/image.lm2#L43928)

  Pushes data to a uniform slot on the command buffer.

  **Call shape [`SDL_PushGPUComputeUniformData`](../../docs/core_catalog/bindings/image.lm2#L43928):**

  ```lm2
  image\gpu\sdl\PushGPUComputeUniformData(input_command_buffer input_slot_index input_data input_length)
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

  Source: [SDL_gpu.h:3227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3227) · [LMX adapter: image.lm2:43917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43917) · [SDL_gpu.h:3243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3243) · [LMX adapter: image.lm2:43917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43917)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1e624b211df726f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_PushGPUComputeUniformData](https://wiki.libsdl.org/SDL3/SDL_PushGPUComputeUniformData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\PushGPUFragmentUniformData`](../../docs/core_catalog/bindings/image.lm2#L43937)

  Pushes data to a fragment uniform slot on the command buffer.

  **Call shape [`SDL_PushGPUFragmentUniformData`](../../docs/core_catalog/bindings/image.lm2#L43937):**

  ```lm2
  image\gpu\sdl\PushGPUFragmentUniformData(input_command_buffer input_slot_index input_data input_length)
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

  Source: [SDL_gpu.h:3205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3205) · [LMX adapter: image.lm2:43917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43917) · [SDL_gpu.h:3221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3221) · [LMX adapter: image.lm2:43917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43917)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_652aa8cd0f11791e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_PushGPUFragmentUniformData](https://wiki.libsdl.org/SDL3/SDL_PushGPUFragmentUniformData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\PushGPUVertexUniformData`](../../docs/core_catalog/bindings/image.lm2#L43946)

  Pushes data to a vertex uniform slot on the command buffer.

  **Call shape [`SDL_PushGPUVertexUniformData`](../../docs/core_catalog/bindings/image.lm2#L43946):**

  ```lm2
  image\gpu\sdl\PushGPUVertexUniformData(input_command_buffer input_slot_index input_data input_length)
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

  Source: [SDL_gpu.c:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1690) · [SDL_gpu.h:3180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3180) · [LMX adapter: image.lm2:43917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43917)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5006904278b430d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_PushGPUVertexUniformData](https://wiki.libsdl.org/SDL3/SDL_PushGPUVertexUniformData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1d`](../../docs/core_catalog/bindings/image.lm2#L36015)

  **Call shape [`glProgramUniform1d`](../../docs/core_catalog/bindings/image.lm2#L36015):**

  ```lm2
  image\gpu\sdl\glProgramUniform1d(input_program input_location input_v0)
  ```

  <a id="worked-capi_161129a95ed29ead"></a>
  **LMX example · `glProgramUniform1d`**

  Count calls to `glProgramUniform1d` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glProgramUniform1d(program location v0)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:2250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2250) · [LMX adapter: image.lm2:36006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36006) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_161129a95ed29ead).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1dEXT`](../../docs/core_catalog/bindings/image.lm2#L36028)

  **Call shape [`glProgramUniform1dEXT`](../../docs/core_catalog/bindings/image.lm2#L36028):**

  ```lm2
  image\gpu\sdl\glProgramUniform1dEXT(input_program input_location input_x)
  ```

  Source: [SDL_opengl_glext.h:7578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7578) · [LMX adapter: image.lm2:36019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36019) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4621a6a73f18e9a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L37939)

  **Call shape [`glProgramUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L37939):**

  ```lm2
  image\gpu\sdl\glProgramUniform1dv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2251) · [LMX adapter: image.lm2:37928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37928) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d428cfe378717ca9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37947)

  **Call shape [`glProgramUniform1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37947):**

  ```lm2
  image\gpu\sdl\glProgramUniform1dvEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7582) · [LMX adapter: image.lm2:37928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37928) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9ad02fec35d48b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1f`](../../docs/core_catalog/bindings/image.lm2#L36516)

  **Call shape [`glProgramUniform1f`](../../docs/core_catalog/bindings/image.lm2#L36516):**

  ```lm2
  image\gpu\sdl\glProgramUniform1f(input_program input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2248) · [LMX adapter: image.lm2:36507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36507) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aef45e8958c49529).

  **Further reading:** [DevDocs: glProgramUniform1f](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform1f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1fEXT`](../../docs/core_catalog/bindings/image.lm2#L36523)

  **Call shape [`glProgramUniform1fEXT`](../../docs/core_catalog/bindings/image.lm2#L36523):**

  ```lm2
  image\gpu\sdl\glProgramUniform1fEXT(input_program input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:7464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7464) · [LMX adapter: image.lm2:36507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36507) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_559876ba1d6fdf56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L38013)

  **Call shape [`glProgramUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L38013):**

  ```lm2
  image\gpu\sdl\glProgramUniform1fv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2249) · [LMX adapter: image.lm2:38000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38000) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3047b540f51c79b).

  **Further reading:** [DevDocs: glProgramUniform1fv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform1fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1fvEXT`](../../docs/core_catalog/bindings/image.lm2#L38023)

  **Call shape [`glProgramUniform1fvEXT`](../../docs/core_catalog/bindings/image.lm2#L38023):**

  ```lm2
  image\gpu\sdl\glProgramUniform1fvEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7472) · [LMX adapter: image.lm2:38000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38000) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8b547fb0bcf805b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1i`](../../docs/core_catalog/bindings/image.lm2#L36630)

  **Call shape [`glProgramUniform1i`](../../docs/core_catalog/bindings/image.lm2#L36630):**

  ```lm2
  image\gpu\sdl\glProgramUniform1i(input_program input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:2246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2246) · [LMX adapter: image.lm2:36622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36622) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_106735ecd7becac3).

  **Further reading:** [DevDocs: glProgramUniform1i](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform1i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36651)

  **Call shape [`glProgramUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36651):**

  ```lm2
  image\gpu\sdl\glProgramUniform1i64ARB(input_program input_location input_x)
  ```

  Source: [SDL_opengl_glext.h:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3750) · [LMX adapter: image.lm2:36642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36642) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ef473e383a44c44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L36665)

  **Call shape [`glProgramUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L36665):**

  ```lm2
  image\gpu\sdl\glProgramUniform1i64NV(input_program input_location input_x)
  ```

  Source: [SDL_opengl_glext.h:5883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5883) · [LMX adapter: image.lm2:36656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36656) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_545cc73ce17e7a85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L38187)

  **Call shape [`glProgramUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L38187):**

  ```lm2
  image\gpu\sdl\glProgramUniform1i64vARB(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3754) · [LMX adapter: image.lm2:38176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38176) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b65d228e9d7c1639).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L38227)

  **Call shape [`glProgramUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L38227):**

  ```lm2
  image\gpu\sdl\glProgramUniform1i64vNV(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5887) · [LMX adapter: image.lm2:38216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38216) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fef29b2b44d7ef76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1iEXT`](../../docs/core_catalog/bindings/image.lm2#L36637)

  **Call shape [`glProgramUniform1iEXT`](../../docs/core_catalog/bindings/image.lm2#L36637):**

  ```lm2
  image\gpu\sdl\glProgramUniform1iEXT(input_program input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:7468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7468) · [LMX adapter: image.lm2:36622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36622) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_975bb624c6f52769).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L38101)

  **Call shape [`glProgramUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L38101):**

  ```lm2
  image\gpu\sdl\glProgramUniform1iv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2247) · [LMX adapter: image.lm2:38088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38088) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40f0c23e472a9265).

  **Further reading:** [DevDocs: glProgramUniform1iv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform1iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L38111)

  **Call shape [`glProgramUniform1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L38111):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ivEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7476) · [LMX adapter: image.lm2:38088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38088) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06c2f1b4f7b57de2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L38505)

  **Call shape [`glProgramUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L38505):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ui(input_program input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:2252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2252) · [LMX adapter: image.lm2:38496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31ef886f0221a143).

  **Further reading:** [DevDocs: glProgramUniform1ui](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform1ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38559)

  **Call shape [`glProgramUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38559):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ui64ARB(input_program input_location input_x)
  ```

  Source: [SDL_opengl_glext.h:3758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3758) · [LMX adapter: image.lm2:38550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38550) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9cbb7aaf4054da8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38586)

  **Call shape [`glProgramUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38586):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ui64NV(input_program input_location input_x)
  ```

  Source: [SDL_opengl_glext.h:5891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5891) · [LMX adapter: image.lm2:38577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38577) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff0ff1fb2b9d18ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L38355)

  **Call shape [`glProgramUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L38355):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ui64vARB(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3762) · [LMX adapter: image.lm2:38344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38344) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e51d3248d857410).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38433)

  **Call shape [`glProgramUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38433):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ui64vNV(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5895) · [LMX adapter: image.lm2:38422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38422) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdeea000112f7ecf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38512)

  **Call shape [`glProgramUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38512):**

  ```lm2
  image\gpu\sdl\glProgramUniform1uiEXT(input_program input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:7499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7499) · [LMX adapter: image.lm2:38496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_151a7be0cc47e88a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L38269)

  **Call shape [`glProgramUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L38269):**

  ```lm2
  image\gpu\sdl\glProgramUniform1uiv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2253) · [LMX adapter: image.lm2:38256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38256) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_323247786c460be8).

  **Further reading:** [DevDocs: glProgramUniform1uiv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform1uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L38279)

  **Call shape [`glProgramUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L38279):**

  ```lm2
  image\gpu\sdl\glProgramUniform1uivEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7503) · [LMX adapter: image.lm2:38256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38256) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_596ae983df6d45aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2d`](../../docs/core_catalog/bindings/image.lm2#L36043)

  **Call shape [`glProgramUniform2d`](../../docs/core_catalog/bindings/image.lm2#L36043):**

  ```lm2
  image\gpu\sdl\glProgramUniform2d(input_program input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2258) · [LMX adapter: image.lm2:36033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36033) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2dc01b0352a7862c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2dEXT`](../../docs/core_catalog/bindings/image.lm2#L36057)

  **Call shape [`glProgramUniform2dEXT`](../../docs/core_catalog/bindings/image.lm2#L36057):**

  ```lm2
  image\gpu\sdl\glProgramUniform2dEXT(input_program input_location input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:7579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7579) · [LMX adapter: image.lm2:36047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36047) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5dae98e17797c4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L37955)

  **Call shape [`glProgramUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L37955):**

  ```lm2
  image\gpu\sdl\glProgramUniform2dv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2259) · [LMX adapter: image.lm2:37928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37928) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bfdad5bab38d6e8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37963)

  **Call shape [`glProgramUniform2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37963):**

  ```lm2
  image\gpu\sdl\glProgramUniform2dvEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7583) · [LMX adapter: image.lm2:37928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37928) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf1766d71ff87b6f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2f`](../../docs/core_catalog/bindings/image.lm2#L36538)

  **Call shape [`glProgramUniform2f`](../../docs/core_catalog/bindings/image.lm2#L36538):**

  ```lm2
  image\gpu\sdl\glProgramUniform2f(input_program input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2256) · [LMX adapter: image.lm2:36528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36528) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27b6ec742b9fce21).

  **Further reading:** [DevDocs: glProgramUniform2f](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform2f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2fEXT`](../../docs/core_catalog/bindings/image.lm2#L36546)

  **Call shape [`glProgramUniform2fEXT`](../../docs/core_catalog/bindings/image.lm2#L36546):**

  ```lm2
  image\gpu\sdl\glProgramUniform2fEXT(input_program input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:7465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7465) · [LMX adapter: image.lm2:36528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36528) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a09a78a84fcb02d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L38033)

  **Call shape [`glProgramUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L38033):**

  ```lm2
  image\gpu\sdl\glProgramUniform2fv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2257) · [LMX adapter: image.lm2:38000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38000) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86513caf7368bc25).

  **Further reading:** [DevDocs: glProgramUniform2fv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L38043)

  **Call shape [`glProgramUniform2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L38043):**

  ```lm2
  image\gpu\sdl\glProgramUniform2fvEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7473) · [LMX adapter: image.lm2:38000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38000) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7166c875e943d8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2i`](../../docs/core_catalog/bindings/image.lm2#L36796)

  **Call shape [`glProgramUniform2i`](../../docs/core_catalog/bindings/image.lm2#L36796):**

  ```lm2
  image\gpu\sdl\glProgramUniform2i(input_program input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2254) · [LMX adapter: image.lm2:36787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36787) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3bd0d4f1aa8dee9).

  **Further reading:** [DevDocs: glProgramUniform2i](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform2i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36728)

  **Call shape [`glProgramUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36728):**

  ```lm2
  image\gpu\sdl\glProgramUniform2i64ARB(input_program input_location input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:3751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3751) · [LMX adapter: image.lm2:36718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36718) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe856768b0a2e24b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L36680)

  **Call shape [`glProgramUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L36680):**

  ```lm2
  image\gpu\sdl\glProgramUniform2i64NV(input_program input_location input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5884) · [LMX adapter: image.lm2:36670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36670) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36e6e9a281238e0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L38195)

  **Call shape [`glProgramUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L38195):**

  ```lm2
  image\gpu\sdl\glProgramUniform2i64vARB(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3755) · [LMX adapter: image.lm2:38176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38176) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b52f62622fc922d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L38235)

  **Call shape [`glProgramUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L38235):**

  ```lm2
  image\gpu\sdl\glProgramUniform2i64vNV(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5888) · [LMX adapter: image.lm2:38216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38216) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d53cacd7976ecfb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2iEXT`](../../docs/core_catalog/bindings/image.lm2#L36804)

  **Call shape [`glProgramUniform2iEXT`](../../docs/core_catalog/bindings/image.lm2#L36804):**

  ```lm2
  image\gpu\sdl\glProgramUniform2iEXT(input_program input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:7469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7469) · [LMX adapter: image.lm2:36787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36787) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a7a0f0ea19e155c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L38121)

  **Call shape [`glProgramUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L38121):**

  ```lm2
  image\gpu\sdl\glProgramUniform2iv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2255) · [LMX adapter: image.lm2:38088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38088) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25ec948967e59c69).

  **Further reading:** [DevDocs: glProgramUniform2iv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform2iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L38131)

  **Call shape [`glProgramUniform2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L38131):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ivEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7477) · [LMX adapter: image.lm2:38088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38088) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b161fe0d22577ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L38713)

  **Call shape [`glProgramUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L38713):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ui(input_program input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2260) · [LMX adapter: image.lm2:38703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38703) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a2bb5387d08db7d).

  **Further reading:** [DevDocs: glProgramUniform2ui](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform2ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38649)

  **Call shape [`glProgramUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38649):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ui64ARB(input_program input_location input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:3759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3759) · [LMX adapter: image.lm2:38639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38639) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f9635b6314d43c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38601)

  **Call shape [`glProgramUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38601):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ui64NV(input_program input_location input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5892) · [LMX adapter: image.lm2:38591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38591) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9881cea41b339eba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L38363)

  **Call shape [`glProgramUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L38363):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ui64vARB(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3763) · [LMX adapter: image.lm2:38344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38344) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2107950851c17807).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38441)

  **Call shape [`glProgramUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38441):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ui64vNV(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5896) · [LMX adapter: image.lm2:38422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38422) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c7b586fb99ec7fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38721)

  **Call shape [`glProgramUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38721):**

  ```lm2
  image\gpu\sdl\glProgramUniform2uiEXT(input_program input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:7500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7500) · [LMX adapter: image.lm2:38703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38703) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4dd195b9ff3dfeb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L38289)

  **Call shape [`glProgramUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L38289):**

  ```lm2
  image\gpu\sdl\glProgramUniform2uiv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2261) · [LMX adapter: image.lm2:38256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38256) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6baca001c4e143aa).

  **Further reading:** [DevDocs: glProgramUniform2uiv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform2uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L38299)

  **Call shape [`glProgramUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L38299):**

  ```lm2
  image\gpu\sdl\glProgramUniform2uivEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7504) · [LMX adapter: image.lm2:38256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38256) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_caf36ec29046e702).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3d`](../../docs/core_catalog/bindings/image.lm2#L36073)

  **Call shape [`glProgramUniform3d`](../../docs/core_catalog/bindings/image.lm2#L36073):**

  ```lm2
  image\gpu\sdl\glProgramUniform3d(input_program input_location input_v0 input_v1 input_v2)
  ```

  Source: [SDL_opengl_glext.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2266) · [LMX adapter: image.lm2:36062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36062) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b4d8a20dcb7cf87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3dEXT`](../../docs/core_catalog/bindings/image.lm2#L36088)

  **Call shape [`glProgramUniform3dEXT`](../../docs/core_catalog/bindings/image.lm2#L36088):**

  ```lm2
  image\gpu\sdl\glProgramUniform3dEXT(input_program input_location input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:7580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7580) · [LMX adapter: image.lm2:36077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36077) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed667466a92dc03b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L37971)

  **Call shape [`glProgramUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L37971):**

  ```lm2
  image\gpu\sdl\glProgramUniform3dv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2267) · [LMX adapter: image.lm2:37928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37928) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32dc9d191acb7cc5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37979)

  **Call shape [`glProgramUniform3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37979):**

  ```lm2
  image\gpu\sdl\glProgramUniform3dvEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7584) · [LMX adapter: image.lm2:37928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37928) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_876d9665d0026492).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-shaders-program-storage"></a>
### Program loading and residency

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `shaders`, `program`, `programs`, `pipelines` | Shader, linked program or pipeline. Attach/Detach takes a program and shader; Use selects the program for subsequent commands. |
| `target`, `format`, `string`, `len`, `stringlen` | Program category/format and source text or bytes with length. |
| `n`, `numPrograms`, `maxPrograms`, `numShaders`, `maxShaders`, `residences` | Object count/list capacity and output GPU-residency flags. |
| `id`, `name`, `namelen`, `location`, `type`, `params`, `range`, `coeffs`, `components`, `genMode` | Parameter ID/name, result location and program value-generation parameters. |

- [`image\gpu\glAreProgramsResidentNV`](../../docs/core_catalog/bindings/image.lm2#L30053)

  **Call shape [`glAreProgramsResidentNV`](../../docs/core_catalog/bindings/image.lm2#L30053):**

  ```lm2
  image\gpu\sdl\glAreProgramsResidentNV(input_n input_programs input_residences)
  ```

  Source: [SDL_opengl_glext.h:12082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12082) · [LMX adapter: image.lm2:30044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30044) · [gl.xml:7336](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7336)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d91fe17d0a62a88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExecuteProgramNV`](../../docs/core_catalog/bindings/image.lm2#L24728)

  **Call shape [`glExecuteProgramNV`](../../docs/core_catalog/bindings/image.lm2#L24728):**

  ```lm2
  image\gpu\sdl\glExecuteProgramNV(input_target input_id input_params)
  ```

  Source: [SDL_opengl_glext.h:12085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12085) · [LMX adapter: image.lm2:24719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24719) · [gl.xml:12026](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12026)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b79f01c345a5b859).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetProgramsQCOM`](../../docs/core_catalog/bindings/image.lm2#L43873)

  **Call shape [`glExtGetProgramsQCOM`](../../docs/core_catalog/bindings/image.lm2#L43873):**

  ```lm2
  image\gpu\sdl\glExtGetProgramsQCOM(input_programs input_maxPrograms input_numPrograms)
  ```

  Source: [SDL_opengles2_gl2ext.h:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3877) · [LMX adapter: image.lm2:43864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43864) · [gl.xml:12057](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12057)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f963e823e97e76fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetShadersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43899)

  **Call shape [`glExtGetShadersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43899):**

  ```lm2
  image\gpu\sdl\glExtGetShadersQCOM(input_shaders input_maxShaders input_numShaders)
  ```

  Source: [SDL_opengles2_gl2ext.h:3876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3876) · [LMX adapter: image.lm2:43890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43890) · [gl.xml:12069](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12069)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a97bdb7d3bb0d2f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenFragmentShadersATI`](../../docs/core_catalog/bindings/image.lm2#L8985)

  **Call shape [`glGenFragmentShadersATI`](../../docs/core_catalog/bindings/image.lm2#L8985):**

  ```lm2
  image\gpu\sdl\glGenFragmentShadersATI(input_range)
  ```

  <a id="worked-capi_53368d25c890b4db"></a>
  **LMX example · `glGenFragmentShadersATI`**

  Collect the inputs of `glGenFragmentShadersATI` in one method description.

  ```lm2
  ReadGlGenFragmentShadersATI:
      image\gpu\sdl\GLuint: range
      return: image\gpu\sdl\GLAPI_GLuint_APIENTRY
      run:
          return: image\gpu\sdl\glGenFragmentShadersATI(range)
  ```

  Calling `run` yields a `GLAPI_GLuint_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:6504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6504) · [LMX adapter: image.lm2:8980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8980) · [gl.xml:12843](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53368d25c890b4db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29498)

  **Call shape [`glGenProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29498):**

  ```lm2
  image\gpu\sdl\glGenProgramPipelines(input_n input_pipelines)
  ```

  Source: [SDL_opengl_glext.h:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2243) · [LMX adapter: image.lm2:29485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29485) · [glGenProgramPipelines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenProgramPipelines.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be64c3cd8df1fb8a).

  **Further reading:** [DevDocs: glGenProgramPipelines](https://devdocs.io/opengl~4/glgenprogrampipelines.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L29509)

  **Call shape [`glGenProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L29509):**

  ```lm2
  image\gpu\sdl\glGenProgramPipelinesEXT(input_n input_pipelines)
  ```

  Source: [SDL_opengles2_gl2ext.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1906) · [LMX adapter: image.lm2:29502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29502) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e430ba7d99bdf04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L29520)

  **Call shape [`glGenProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L29520):**

  ```lm2
  image\gpu\sdl\glGenProgramsARB(input_n input_programs)
  ```

  Source: [SDL_opengl_glext.h:3580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3580) · [LMX adapter: image.lm2:29513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29513) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bad287c93cfb715d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L29526)

  **Call shape [`glGenProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L29526):**

  ```lm2
  image\gpu\sdl\glGenProgramsNV(input_n input_programs)
  ```

  Source: [SDL_opengl_glext.h:12086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12086) · [LMX adapter: image.lm2:29513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29513) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7873378d67653e52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadProgramNV`](../../docs/core_catalog/bindings/image.lm2#L23692)

  **Call shape [`glLoadProgramNV`](../../docs/core_catalog/bindings/image.lm2#L23692):**

  ```lm2
  image\gpu\sdl\glLoadProgramNV(input_target input_id input_len input_program)
  ```

  Source: [SDL_opengl_glext.h:12097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12097) · [LMX adapter: image.lm2:23681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23681) · [gl.xml:17375](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17375)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d89ad7f4149e41d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L31595)

  **Call shape [`glNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L31595):**

  ```lm2
  image\gpu\sdl\glNamedProgramStringEXT(input_program input_target input_format input_len input_string)
  ```

  Source: [SDL_opengl_glext.h:7521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7521) · [LMX adapter: image.lm2:31583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31583) · [gl.xml:19622](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1cb7ac8d223c84b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L20705)

  **Call shape [`glNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L20705):**

  ```lm2
  image\gpu\sdl\glNamedStringARB(input_type input_namelen input_name input_stringlen input_string)
  ```

  Source: [SDL_opengl_glext.h:4541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4541) · [LMX adapter: image.lm2:20692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20692) · [gl.xml:19678](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19678)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a22a00d5c5b1add1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramPathFragmentInputGenNV`](../../docs/core_catalog/bindings/image.lm2#L36312)

  **Call shape [`glProgramPathFragmentInputGenNV`](../../docs/core_catalog/bindings/image.lm2#L36312):**

  ```lm2
  image\gpu\sdl\glProgramPathFragmentInputGenNV(input_program input_location input_genMode input_components input_coeffs)
  ```

  Source: [SDL_opengl_glext.h:11101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11101) · [LMX adapter: image.lm2:36298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36298) · [gl.xml:20979](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20979)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_621e145ebfc1f4ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L15714)

  **Call shape [`glProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L15714):**

  ```lm2
  image\gpu\sdl\glProgramStringARB(input_target input_format input_len input_string)
  ```

  Source: [SDL_opengl_glext.h:3577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3577) · [LMX adapter: image.lm2:15704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15704) · [gl.xml:20987](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20987)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91d1fd240531dc5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-shaders-program-params"></a>
### Extension-program parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `program`, `target`, `id`, `index`, `bindingIndex`, `wordIndex` | Program, parameter category/index, binding index or parameter-word index. |
| `x`, `y`, `z`, `w`, `v`, `params`, `count` | Value components or parameter array and record count. |
| `name`, `len` | Parameter name and name length. |

- [`image\gpu\glNamedProgramLocalParameter4dEXT`](../../docs/core_catalog/bindings/image.lm2#L33160)

  **Call shape [`glNamedProgramLocalParameter4dEXT`](../../docs/core_catalog/bindings/image.lm2#L33160):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameter4dEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:7522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7522) · [LMX adapter: image.lm2:33146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33146) · [gl.xml:19526](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19526)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82cf280ab781ab92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParameter4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L33702)

  **Call shape [`glNamedProgramLocalParameter4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L33702):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameter4dvEXT(input_program input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7523) · [LMX adapter: image.lm2:33691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33691) · [gl.xml:19537](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19537)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80b9e2e883591859).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParameter4fEXT`](../../docs/core_catalog/bindings/image.lm2#L33269)

  **Call shape [`glNamedProgramLocalParameter4fEXT`](../../docs/core_catalog/bindings/image.lm2#L33269):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameter4fEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:7524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7524) · [LMX adapter: image.lm2:33255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33255) · [gl.xml:19544](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19544)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c86219a99c0ab255).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParameter4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L33718)

  **Call shape [`glNamedProgramLocalParameter4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L33718):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameter4fvEXT(input_program input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7525) · [LMX adapter: image.lm2:33707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33707) · [gl.xml:19555](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19555)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7d779f1c79e27a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParameterI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L33356)

  **Call shape [`glNamedProgramLocalParameterI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L33356):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameterI4iEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:7508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7508) · [LMX adapter: image.lm2:33342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33342) · [gl.xml:19562](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ddbfab5a941bf28b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParameterI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L33734)

  **Call shape [`glNamedProgramLocalParameterI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L33734):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameterI4ivEXT(input_program input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7509) · [LMX adapter: image.lm2:33723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33723) · [gl.xml:19573](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19573)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afe5d8a1a37cce45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParameterI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L33569)

  **Call shape [`glNamedProgramLocalParameterI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L33569):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameterI4uiEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:7511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7511) · [LMX adapter: image.lm2:33556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33556) · [gl.xml:19580](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19580)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_964313e146acefb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParameterI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L33750)

  **Call shape [`glNamedProgramLocalParameterI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L33750):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameterI4uivEXT(input_program input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7512) · [LMX adapter: image.lm2:33739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33739) · [gl.xml:19591](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19591)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68752215fceec87f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L33496)

  **Call shape [`glNamedProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L33496):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameters4fvEXT(input_program input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:7507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7507) · [LMX adapter: image.lm2:33483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33483) · [gl.xml:19598](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19598)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_742bfc8c5759747e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParametersI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L33514)

  **Call shape [`glNamedProgramLocalParametersI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L33514):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParametersI4ivEXT(input_program input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:7510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7510) · [LMX adapter: image.lm2:33501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33501) · [gl.xml:19606](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19606)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ceacad5ef20b2bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParametersI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L33532)

  **Call shape [`glNamedProgramLocalParametersI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L33532):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParametersI4uivEXT(input_program input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:7513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7513) · [LMX adapter: image.lm2:33519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33519) · [gl.xml:19614](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b7b39c42bbdf92d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramBufferParametersIivNV`](../../docs/core_catalog/bindings/image.lm2#L24105)

  **Call shape [`glProgramBufferParametersIivNV`](../../docs/core_catalog/bindings/image.lm2#L24105):**

  ```lm2
  image\gpu\sdl\glProgramBufferParametersIivNV(input_target input_bindingIndex input_wordIndex input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10807) · [LMX adapter: image.lm2:24093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24093) · [gl.xml:20675](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20675)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c82cd64d4530712b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramBufferParametersIuivNV`](../../docs/core_catalog/bindings/image.lm2#L24122)

  **Call shape [`glProgramBufferParametersIuivNV`](../../docs/core_catalog/bindings/image.lm2#L24122):**

  ```lm2
  image\gpu\sdl\glProgramBufferParametersIuivNV(input_target input_bindingIndex input_wordIndex input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10808) · [LMX adapter: image.lm2:24110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24110) · [gl.xml:20683](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20683)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1075d4478d1bc32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramBufferParametersfvNV`](../../docs/core_catalog/bindings/image.lm2#L24088)

  **Call shape [`glProgramBufferParametersfvNV`](../../docs/core_catalog/bindings/image.lm2#L24088):**

  ```lm2
  image\gpu\sdl\glProgramBufferParametersfvNV(input_target input_bindingIndex input_wordIndex input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10806) · [LMX adapter: image.lm2:24076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24076) · [gl.xml:20691](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20691)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dbbd225a8658d4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L23135)

  **Call shape [`glProgramEnvParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L23135):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameter4dARB(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:3581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3581) · [LMX adapter: image.lm2:23123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23123) · [gl.xml:20699](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20699)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2586fde004103b55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L24681)

  **Call shape [`glProgramEnvParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L24681):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameter4dvARB(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:3582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3582) · [LMX adapter: image.lm2:24672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24672) · [gl.xml:20709](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20709)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc905543dd991566).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L23368)

  **Call shape [`glProgramEnvParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L23368):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameter4fARB(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:3583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3583) · [LMX adapter: image.lm2:23356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23356) · [gl.xml:20715](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20715)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3744cefab27a959d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L24741)

  **Call shape [`glProgramEnvParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L24741):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameter4fvARB(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:3584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3584) · [LMX adapter: image.lm2:24732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24732) · [gl.xml:20725](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20725)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_640b9a8d300d0204).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L23405)

  **Call shape [`glProgramEnvParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L23405):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameterI4iNV(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:10495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10495) · [LMX adapter: image.lm2:23393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23393) · [gl.xml:20731](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20731)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7905353278d3b083).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L24788)

  **Call shape [`glProgramEnvParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L24788):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameterI4ivNV(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:10496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10496) · [LMX adapter: image.lm2:24779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24779) · [gl.xml:20741](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20741)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b72dcab04a2a32e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L24182)

  **Call shape [`glProgramEnvParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L24182):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameterI4uiNV(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:10498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10498) · [LMX adapter: image.lm2:24171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24171) · [gl.xml:20747](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20747)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8cb451ddf5a6ce20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L24841)

  **Call shape [`glProgramEnvParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L24841):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameterI4uivNV(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:10499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10499) · [LMX adapter: image.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24832) · [gl.xml:20757](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20757)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48a6d7755428e616).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L23606)

  **Call shape [`glProgramEnvParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L23606):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameters4fvEXT(input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:7835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7835) · [LMX adapter: image.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23595) · [gl.xml:20763](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20763)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_669b82c4de4704be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L23668)

  **Call shape [`glProgramEnvParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L23668):**

  ```lm2
  image\gpu\sdl\glProgramEnvParametersI4ivNV(input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10497) · [LMX adapter: image.lm2:23657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23657) · [gl.xml:20771](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20771)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3f6307fa5d7e00c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L23725)

  **Call shape [`glProgramEnvParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L23725):**

  ```lm2
  image\gpu\sdl\glProgramEnvParametersI4uivNV(input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10500) · [LMX adapter: image.lm2:23714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23714) · [gl.xml:20778](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f3ffa8ffedfd9d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L23145)

  **Call shape [`glProgramLocalParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L23145):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameter4dARB(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3585) · [LMX adapter: image.lm2:23123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23123) · [gl.xml:20785](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20785)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b59b7d115a89281c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L24688)

  **Call shape [`glProgramLocalParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L24688):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameter4dvARB(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:3586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3586) · [LMX adapter: image.lm2:24672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24672) · [gl.xml:20795](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20795)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f2e9c3e7b20f66c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L23378)

  **Call shape [`glProgramLocalParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L23378):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameter4fARB(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:3587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3587) · [LMX adapter: image.lm2:23356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23356) · [gl.xml:20801](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20801)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f55e9651d63d767).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L24748)

  **Call shape [`glProgramLocalParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L24748):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameter4fvARB(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:3588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3588) · [LMX adapter: image.lm2:24732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24732) · [gl.xml:20811](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20811)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1d90ca0a254fe08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L23415)

  **Call shape [`glProgramLocalParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L23415):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameterI4iNV(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:10489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10489) · [LMX adapter: image.lm2:23393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23393) · [gl.xml:20817](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20817)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e07f6c681bd31599).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L24795)

  **Call shape [`glProgramLocalParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L24795):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameterI4ivNV(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:10490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10490) · [LMX adapter: image.lm2:24779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24779) · [gl.xml:20827](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20827)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33411cd6da061005).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L24192)

  **Call shape [`glProgramLocalParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L24192):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameterI4uiNV(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:10492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10492) · [LMX adapter: image.lm2:24171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24171) · [gl.xml:20833](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20833)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b614625cf362ce5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L24848)

  **Call shape [`glProgramLocalParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L24848):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameterI4uivNV(input_target input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:10493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10493) · [LMX adapter: image.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24832) · [gl.xml:20843](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e9fa8718d6c70f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L23614)

  **Call shape [`glProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L23614):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameters4fvEXT(input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:7836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7836) · [LMX adapter: image.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23595) · [gl.xml:20849](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20849)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_592769f47d331058).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L23676)

  **Call shape [`glProgramLocalParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L23676):**

  ```lm2
  image\gpu\sdl\glProgramLocalParametersI4ivNV(input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10491) · [LMX adapter: image.lm2:23657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23657) · [gl.xml:20857](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20857)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49fda52289f51480).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L23733)

  **Call shape [`glProgramLocalParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L23733):**

  ```lm2
  image\gpu\sdl\glProgramLocalParametersI4uivNV(input_target input_index input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10494) · [LMX adapter: image.lm2:23714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23714) · [gl.xml:20864](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20864)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21b2cc53e0c65606).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramNamedParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L40275)

  **Call shape [`glProgramNamedParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L40275):**

  ```lm2
  image\gpu\sdl\glProgramNamedParameter4dNV(input_id input_len input_name input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:10340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10340) · [LMX adapter: image.lm2:40261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40261) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c987c84804eb62f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramNamedParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L40362)

  **Call shape [`glProgramNamedParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L40362):**

  ```lm2
  image\gpu\sdl\glProgramNamedParameter4dvNV(input_id input_len input_name input_v)
  ```

  Source: [SDL_opengl_glext.h:10341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10341) · [LMX adapter: image.lm2:40351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40351) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fea972996ab3e68a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramNamedParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L40294)

  **Call shape [`glProgramNamedParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L40294):**

  ```lm2
  image\gpu\sdl\glProgramNamedParameter4fNV(input_id input_len input_name input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:10338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10338) · [LMX adapter: image.lm2:40280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40280) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad06f994827f608e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramNamedParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L40378)

  **Call shape [`glProgramNamedParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L40378):**

  ```lm2
  image\gpu\sdl\glProgramNamedParameter4fvNV(input_id input_len input_name input_v)
  ```

  Source: [SDL_opengl_glext.h:10339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10339) · [LMX adapter: image.lm2:40367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40367) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f2f379f578dcea36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L23155)

  **Call shape [`glProgramParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L23155):**

  ```lm2
  image\gpu\sdl\glProgramParameter4dNV(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:12098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12098) · [LMX adapter: image.lm2:23123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23123) · [gl.xml:20909](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20909)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a09cbfa811abd79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L24701)

  **Call shape [`glProgramParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L24701):**

  ```lm2
  image\gpu\sdl\glProgramParameter4dvNV(input_target input_index input_v)
  ```

  <a id="worked-capi_742ba87155ecfb9d"></a>
  **LMX example · `glProgramParameter4dvNV`**

  Count calls to `glProgramParameter4dvNV` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glProgramParameter4dvNV(target index v)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:12099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12099) · [LMX adapter: image.lm2:24692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24692) · [gl.xml:20919](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20919)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_742ba87155ecfb9d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L23388)

  **Call shape [`glProgramParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L23388):**

  ```lm2
  image\gpu\sdl\glProgramParameter4fNV(input_target input_index input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:12100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12100) · [LMX adapter: image.lm2:23356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23356) · [gl.xml:20926](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20926)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7112013c246592a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L24761)

  **Call shape [`glProgramParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L24761):**

  ```lm2
  image\gpu\sdl\glProgramParameter4fvNV(input_target input_index input_v)
  ```

  Source: [SDL_opengl_glext.h:12101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12101) · [LMX adapter: image.lm2:24752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24752) · [gl.xml:20936](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20936)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a13aab6cb378bffc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameters4dvNV`](../../docs/core_catalog/bindings/image.lm2#L23590)

  **Call shape [`glProgramParameters4dvNV`](../../docs/core_catalog/bindings/image.lm2#L23590):**

  ```lm2
  image\gpu\sdl\glProgramParameters4dvNV(input_target input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12102) · [LMX adapter: image.lm2:23579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23579) · [gl.xml:20963](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20963)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df758fe60e85ba63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameters4fvNV`](../../docs/core_catalog/bindings/image.lm2#L23629)

  **Call shape [`glProgramParameters4fvNV`](../../docs/core_catalog/bindings/image.lm2#L23629):**

  ```lm2
  image\gpu\sdl\glProgramParameters4fvNV(input_target input_index input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:12103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12103) · [LMX adapter: image.lm2:23618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23618) · [gl.xml:20971](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20971)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25b99c504ee22cf6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramSubroutineParametersuivNV`](../../docs/core_catalog/bindings/image.lm2#L22464)

  **Call shape [`glProgramSubroutineParametersuivNV`](../../docs/core_catalog/bindings/image.lm2#L22464):**

  ```lm2
  image\gpu\sdl\glProgramSubroutineParametersuivNV(input_target input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10521) · [LMX adapter: image.lm2:22455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22455) · [gl.xml:20994](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20994)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8da2a9715ae8abe9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-shaders-components"></a>
### Value components and swizzles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `res`, `src`, `num` | Result register, source and component index to extract/insert. |

- [`image\gpu\glExtractComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L9092)

  **Call shape [`glExtractComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L9092):**

  ```lm2
  image\gpu\sdl\glExtractComponentEXT(input_res input_src input_num)
  ```

  Source: [SDL_opengl_glext.h:9296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9296) · [LMX adapter: image.lm2:9085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9085) · [gl.xml:12113](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12113)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_020f536b52fbcdc5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInsertComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L9099)

  **Call shape [`glInsertComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L9099):**

  ```lm2
  image\gpu\sdl\glInsertComponentEXT(input_res input_src input_num)
  ```

  <a id="worked-capi_5e47afd2f75c617d"></a>
  **LMX example · `glInsertComponentEXT`**

  Count calls to `glInsertComponentEXT` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glInsertComponentEXT(res src num)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:9295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9295) · [LMX adapter: image.lm2:9085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9085) · [gl.xml:16775](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16775)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e47afd2f75c617d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-shaders-variants"></a>
### Constants and variant inputs

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id` | Constant or variant-input identifier. |

- [`image\gpu\glDisableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L8466)

  **Call shape [`glDisableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L8466):**

  ```lm2
  image\gpu\sdl\glDisableVariantClientStateEXT(input_id)
  ```

  Source: [SDL_opengl_glext.h:9310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9310) · [LMX adapter: image.lm2:8431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8431) · [gl.xml:11103](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39a28209cf3a88f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L8471)

  **Call shape [`glEnableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L8471):**

  ```lm2
  image\gpu\sdl\glEnableVariantClientStateEXT(input_id)
  ```

  <a id="worked-capi_0a80a992c2882d10"></a>
  **LMX example · `glEnableVariantClientStateEXT`**

  Call `glEnableVariantClientStateEXT` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glEnableVariantClientStateEXT(id)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl_glext.h:9309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9309) · [LMX adapter: image.lm2:8431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8431) · [gl.xml:11800](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11800)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a80a992c2882d10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
