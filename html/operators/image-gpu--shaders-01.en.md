# Shaders, programs and uniforms — 1

Shaders, programs and uniforms — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2707) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\CreateGPUShader`](../../docs/core_catalog/bindings/image.lm2#L46687)

  Creates a shader to be used when creating a graphics pipeline.

  **Result:** a shader object on success, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateGPUShader`](../../docs/core_catalog/bindings/image.lm2#L46687):**

  ```lm2
  image\gpu\sdl\CreateGPUShader(input_device input_createinfo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_gpu.c:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1190)

  Source: [SDL_gpu.h:2705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2705) · [SDL_gpu.h:2778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82e0d8f475065ce9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_CreateGPUShader](https://wiki.libsdl.org/SDL3/SDL_CreateGPUShader) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ReleaseGPUShader`](../../docs/core_catalog/bindings/image.lm2#L46444)

  Frees the given shader as soon as it is safe to do so.

  **Call shape [`SDL_ReleaseGPUShader`](../../docs/core_catalog/bindings/image.lm2#L46444):**

  ```lm2
  image\gpu\sdl\ReleaseGPUShader(input_device input_shader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_gpu.c:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1597)

  Source: [SDL_gpu.h:3123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3123) · [SDL_gpu.h:3133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_301af869f9a85e04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_ReleaseGPUShader](https://wiki.libsdl.org/SDL3/SDL_ReleaseGPUShader) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompileShader`](../../docs/core_catalog/bindings/image.lm2#L9406)

  **Call shape [`glCompileShader`](../../docs/core_catalog/bindings/image.lm2#L9406):**

  ```lm2
  image\gpu\sdl\glCompileShader(input_shader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1047) · [glCompileShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompileShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23a55945ecc190ca).

  **Further reading:** [DevDocs: glCompileShader](https://devdocs.io/opengl~4/glcompileshader.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompileShaderARB`](../../docs/core_catalog/bindings/image.lm2#L7140)

  **Call shape [`glCompileShaderARB`](../../docs/core_catalog/bindings/image.lm2#L7140):**

  ```lm2
  image\gpu\sdl\glCompileShaderARB(input_shaderObj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4455) · [gl.xml:9394](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9394)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89e343339944fcc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompileShaderIncludeARB`](../../docs/core_catalog/bindings/image.lm2#L41724)

  **Call shape [`glCompileShaderIncludeARB`](../../docs/core_catalog/bindings/image.lm2#L41724):**

  ```lm2
  image\gpu\sdl\glCompileShaderIncludeARB(input_shader input_count input_path input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4543) · [gl.xml:9399](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9399)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0fad375836df1f3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateProgram`](../../docs/core_catalog/bindings/image.lm2#L48571)

  **Call shape [`glCreateProgram`](../../docs/core_catalog/bindings/image.lm2#L48571):**

  ```lm2
  image\gpu\sdl\glCreateProgram()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:1048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1048)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8385dd0231d3565e).

  **Further reading:** [DevDocs: glCreateProgram](https://devdocs.io/opengl~4/glcreateprogram.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L48555)

  **Call shape [`glCreateProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L48555):**

  ```lm2
  image\gpu\sdl\glCreateProgramObjectARB()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:4456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4456)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_342d23090b1f155c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L30870)

  **Call shape [`glCreateProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L30870):**

  ```lm2
  image\gpu\sdl\glCreateProgramPipelines(input_n input_pipelines)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3109) · [glCreateProgramPipelines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateProgramPipelines.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d698ab304e635bab).

  **Further reading:** [DevDocs: glCreateProgramPipelines](https://devdocs.io/opengl~4/glcreateprogrampipelines.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateShader`](../../docs/core_catalog/bindings/image.lm2#L5576)

  **Call shape [`glCreateShader`](../../docs/core_catalog/bindings/image.lm2#L5576):**

  ```lm2
  image\gpu\sdl\glCreateShader(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1049) · [glCreateShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14a0b40dfbe243d3).

  **Further reading:** [DevDocs: glCreateShader](https://devdocs.io/opengl~4/glcreateshader.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateShaderObjectARB`](../../docs/core_catalog/bindings/image.lm2#L5270)

  **Call shape [`glCreateShaderObjectARB`](../../docs/core_catalog/bindings/image.lm2#L5270):**

  ```lm2
  image\gpu\sdl\glCreateShaderObjectARB(input_shaderType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4453) · [glCreateShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e4c6761bf5d2925).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L26682)

  **Call shape [`glCreateShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L26682):**

  ```lm2
  image\gpu\sdl\glCreateShaderProgramEXT(input_type input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8435) · [gl.xml:10505](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10505)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d1ee7dd9bc1d8e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateShaderProgramv`](../../docs/core_catalog/bindings/image.lm2#L23507)

  **Call shape [`glCreateShaderProgramv`](../../docs/core_catalog/bindings/image.lm2#L23507):**

  ```lm2
  image\gpu\sdl\glCreateShaderProgramv(input_type input_count input_strings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2240) · [gl.xml:10510](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10510)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7c5cc802f6a9977).

  **Further reading:** [DevDocs: glCreateShaderProgramv](https://devdocs.io/opengl~4/glcreateshaderprogram.xhtml#glCreateShaderProgramv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateShaderProgramvEXT`](../../docs/core_catalog/bindings/image.lm2#L23722)

  **Call shape [`glCreateShaderProgramvEXT`](../../docs/core_catalog/bindings/image.lm2#L23722):**

  ```lm2
  image\gpu\sdl\glCreateShaderProgramvEXT(input_type input_count input_strings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1904) · [EXT_separate_shader_objects.gles.txt:368](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/extensions/EXT/EXT_separate_shader_objects.gles.txt#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5101409132a4d57d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L8672)

  **Call shape [`glDeleteFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L8672):**

  ```lm2
  image\gpu\sdl\glDeleteFragmentShaderATI(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6506) · [gl.xml:10742](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10742)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6083ef9abde863e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L30023)

  **Call shape [`glDeleteNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L30023):**

  ```lm2
  image\gpu\sdl\glDeleteNamedStringARB(input_namelen input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4542) · [gl.xml:10775](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10775)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1a853471fdf14eb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7112)

  **Call shape [`glDeleteObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7112):**

  ```lm2
  image\gpu\sdl\glDeleteObjectARB(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4450) · [gl.xml:10786](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10786)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01df2511001a5094).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteProgram`](../../docs/core_catalog/bindings/image.lm2#L9161)

  **Call shape [`glDeleteProgram`](../../docs/core_catalog/bindings/image.lm2#L9161):**

  ```lm2
  image\gpu\sdl\glDeleteProgram(input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1050) · [glDeleteProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b269258d5ba902a).

  **Further reading:** [DevDocs: glDeleteProgram](https://devdocs.io/opengl~4/gldeleteprogram.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L31303)

  **Call shape [`glDeleteProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L31303):**

  ```lm2
  image\gpu\sdl\glDeleteProgramPipelines(input_n input_pipelines)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2242) · [glDeleteProgramPipelines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteProgramPipelines.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d9ceb1be88f5276).

  **Further reading:** [DevDocs: glDeleteProgramPipelines](https://devdocs.io/opengl~4/gldeleteprogrampipelines.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L31314)

  **Call shape [`glDeleteProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L31314):**

  ```lm2
  image\gpu\sdl\glDeleteProgramPipelinesEXT(input_n input_pipelines)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1905) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3647f5667bb2c95).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L31325)

  **Call shape [`glDeleteProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L31325):**

  ```lm2
  image\gpu\sdl\glDeleteProgramsARB(input_n input_programs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3579) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be3b2280e170ab29).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L31331)

  **Call shape [`glDeleteProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L31331):**

  ```lm2
  image\gpu\sdl\glDeleteProgramsNV(input_n input_programs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12084) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ee542a0e0abe32e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteShader`](../../docs/core_catalog/bindings/image.lm2#L9411)

  **Call shape [`glDeleteShader`](../../docs/core_catalog/bindings/image.lm2#L9411):**

  ```lm2
  image\gpu\sdl\glDeleteShader(input_shader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1051) · [glDeleteShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc86c3c0e8c2c2bf).

  **Further reading:** [DevDocs: glDeleteShader](https://devdocs.io/opengl~4/gldeleteshader.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L8677)

  **Call shape [`glDeleteVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L8677):**

  ```lm2
  image\gpu\sdl\glDeleteVertexShaderEXT(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9289) · [gl.xml:10947](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10947)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_10ce6871fcdc197c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetProgramBinarySourceQCOM`](../../docs/core_catalog/bindings/image.lm2#L35537)

  **Call shape [`glExtGetProgramBinarySourceQCOM`](../../docs/core_catalog/bindings/image.lm2#L35537):**

  ```lm2
  image\gpu\sdl\glExtGetProgramBinarySourceQCOM(input_program input_shadertype input_source input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3879) · [gl.xml:12050](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12050)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c6f1c1bf8adef34).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtIsProgramBinaryQCOM`](../../docs/core_catalog/bindings/image.lm2#L9186)

  **Call shape [`glExtIsProgramBinaryQCOM`](../../docs/core_catalog/bindings/image.lm2#L9186):**

  ```lm2
  image\gpu\sdl\glExtIsProgramBinaryQCOM(input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3878) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acf4bf2647ea0752).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L41634)

  **Call shape [`glGetProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L41634):**

  ```lm2
  image\gpu\sdl\glGetProgramBinary(input_program input_bufSize input_length input_binaryFormat input_binary)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2235) · [glGetProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramBinary.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77c21015bf462489).

  **Further reading:** [DevDocs: glGetProgramBinary](https://devdocs.io/opengl~4/glgetprogrambinary.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L41652)

  **Call shape [`glGetProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L41652):**

  ```lm2
  image\gpu\sdl\glGetProgramBinaryOES(input_program input_bufSize input_length input_binaryFormat input_binary)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L408) · [glGetProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramBinary.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54721b875ed166cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramResourceIndex`](../../docs/core_catalog/bindings/image.lm2#L36640)

  **Call shape [`glGetProgramResourceIndex`](../../docs/core_catalog/bindings/image.lm2#L36640):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceIndex(input_program input_programInterface input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2786) · [gl.xml:14968](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14968)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc21477c7e015351).

  **Further reading:** [DevDocs: glGetProgramResourceIndex](https://devdocs.io/opengl~4/glgetprogramresourceindex.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramResourceLocation`](../../docs/core_catalog/bindings/image.lm2#L36620)

  **Call shape [`glGetProgramResourceLocation`](../../docs/core_catalog/bindings/image.lm2#L36620):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceLocation(input_program input_programInterface input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2789) · [gl.xml:14974](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14974)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9666c9e529ce8b7b).

  **Further reading:** [DevDocs: glGetProgramResourceLocation](https://devdocs.io/opengl~4/glgetprogramresourcelocation.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramResourceLocationIndex`](../../docs/core_catalog/bindings/image.lm2#L36627)

  **Call shape [`glGetProgramResourceLocationIndex`](../../docs/core_catalog/bindings/image.lm2#L36627):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceLocationIndex(input_program input_programInterface input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2790) · [gl.xml:14980](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14980)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e969a7900eb73df).

  **Further reading:** [DevDocs: glGetProgramResourceLocationIndex](https://devdocs.io/opengl~4/glgetprogramresourcelocationindex.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramResourceLocationIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L36653)

  **Call shape [`glGetProgramResourceLocationIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L36653):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceLocationIndexEXT(input_program input_programInterface input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1136) · [gl.xml:14986](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14986)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_396b29119ad36e78).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramResourceName`](../../docs/core_catalog/bindings/image.lm2#L34974)

  **Call shape [`glGetProgramResourceName`](../../docs/core_catalog/bindings/image.lm2#L34974):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceName(input_program input_programInterface input_index input_bufSize input_length input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2787) · [gl.xml:14992](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14992)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a9d9a7fc0a0d127).

  **Further reading:** [DevDocs: glGetProgramResourceName](https://devdocs.io/opengl~4/glgetprogramresourcename.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramResourcefvNV`](../../docs/core_catalog/bindings/image.lm2#L35033)

  **Call shape [`glGetProgramResourcefvNV`](../../docs/core_catalog/bindings/image.lm2#L35033):**

  ```lm2
  image\gpu\sdl\glGetProgramResourcefvNV(input_program input_programInterface input_index input_propCount input_props input_count input_length input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11102) · [gl.xml:15001](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15001)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d202df39c9b47cbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramResourceiv`](../../docs/core_catalog/bindings/image.lm2#L35058)

  **Call shape [`glGetProgramResourceiv`](../../docs/core_catalog/bindings/image.lm2#L35058):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceiv(input_program input_programInterface input_index input_propCount input_props input_count input_length input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2788) · [gl.xml:15012](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15012)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb339551ba168236).

  **Further reading:** [DevDocs: glGetProgramResourceiv](https://devdocs.io/opengl~4/glgetprogramresource.xhtml#glGetProgramResourceiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetShaderSource`](../../docs/core_catalog/bindings/image.lm2#L41600)

  **Call shape [`glGetShaderSource`](../../docs/core_catalog/bindings/image.lm2#L41600):**

  ```lm2
  image\gpu\sdl\glGetShaderSource(input_shader input_bufSize input_length input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1063) · [glGetShaderSource.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShaderSource.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0669c49e2221ba24).

  **Further reading:** [DevDocs: glGetShaderSource](https://devdocs.io/opengl~4/glgetshadersource.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L27944)

  **Call shape [`glGetShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L27944):**

  ```lm2
  image\gpu\sdl\glGetShaderSourceARB(input_obj input_maxLength input_length input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4488) · [gl.xml:15321](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15321)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d92de9828b0e0d35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTranslatedShaderSourceANGLE`](../../docs/core_catalog/bindings/image.lm2#L41615)

  **Call shape [`glGetTranslatedShaderSourceANGLE`](../../docs/core_catalog/bindings/image.lm2#L41615):**

  ```lm2
  image\gpu\sdl\glGetTranslatedShaderSourceANGLE(input_shader input_bufSize input_length input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L932) · [gl.xml:15793](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15793)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_136f1d9a9003aea1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMaxShaderCompilerThreadsARB`](../../docs/core_catalog/bindings/image.lm2#L8513)

  **Call shape [`glMaxShaderCompilerThreadsARB`](../../docs/core_catalog/bindings/image.lm2#L8513):**

  ```lm2
  image\gpu\sdl\glMaxShaderCompilerThreadsARB(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4159) · [gl.xml:17969](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17969)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee1cf311061132df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMaxShaderCompilerThreadsKHR`](../../docs/core_catalog/bindings/image.lm2#L8518)

  **Call shape [`glMaxShaderCompilerThreadsKHR`](../../docs/core_catalog/bindings/image.lm2#L8518):**

  ```lm2
  image\gpu\sdl\glMaxShaderCompilerThreadsKHR(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5284) · [gl.xml:17965](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17965)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03e60d17ad2ff603).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L35479)

  **Call shape [`glProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L35479):**

  ```lm2
  image\gpu\sdl\glProgramBinary(input_program input_binaryFormat input_binary input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2236) · [glProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramBinary.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_416832616e26228d).

  **Further reading:** [DevDocs: glProgramBinary](https://devdocs.io/opengl~4/glprogrambinary.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L35463)

  **Call shape [`glProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L35463):**

  ```lm2
  image\gpu\sdl\glProgramBinaryOES(input_program input_binaryFormat input_binary input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L409) · [glProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramBinary.xml)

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

- [`image\gpu\SetGPURenderStateFragmentUniforms`](../../docs/core_catalog/bindings/image.lm2#L46963)

  Set fragment shader uniform variables in a custom GPU render state.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetGPURenderStateFragmentUniforms`](../../docs/core_catalog/bindings/image.lm2#L46963):**

  ```lm2
  image\gpu\sdl\SetGPURenderStateFragmentUniforms(input_state input_slot_index input_data input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_render.c:6149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-6149)

  Source: [SDL_render.h:2976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2976) · [SDL_render.h:2994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2994)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d783f9c6f9e77727).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_SetGPURenderStateFragmentUniforms](https://wiki.libsdl.org/SDL3/SDL_SetGPURenderStateFragmentUniforms) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glActiveProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L9156)

  **Call shape [`glActiveProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L9156):**

  ```lm2
  image\gpu\sdl\glActiveProgramEXT(input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8434) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a904e6fecd285b80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glActiveShaderProgram`](../../docs/core_catalog/bindings/image.lm2#L9046)

  **Call shape [`glActiveShaderProgram`](../../docs/core_catalog/bindings/image.lm2#L9046):**

  ```lm2
  image\gpu\sdl\glActiveShaderProgram(input_pipeline input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2239) · [glActiveShaderProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glActiveShaderProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc6cf6b64e5532a9).

  **Further reading:** [DevDocs: glActiveShaderProgram](https://devdocs.io/opengl~4/glactiveshaderprogram.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glActiveShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L9057)

  **Call shape [`glActiveShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L9057):**

  ```lm2
  image\gpu\sdl\glActiveShaderProgramEXT(input_pipeline input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1902) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ad4da0658ed660f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAlphaFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L25389)

  **Call shape [`glAlphaFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L25389):**

  ```lm2
  image\gpu\sdl\glAlphaFragmentOp1ATI(input_op input_dst input_dstMod input_arg1 input_arg1Rep input_arg1Mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6514) · [gl.xml:7262](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7262)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e11743b5ecfb576a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAlphaFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L25466)

  **Call shape [`glAlphaFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L25466):**

  ```lm2
  image\gpu\sdl\glAlphaFragmentOp2ATI(input_op input_dst input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6515) · [gl.xml:7271](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7271)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11254c8ff8a982fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAlphaFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L25526)

  **Call shape [`glAlphaFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L25526):**

  ```lm2
  image\gpu\sdl\glAlphaFragmentOp3ATI(input_op input_dst input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod input_arg3 input_arg3Rep input_arg3Mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6516) · [gl.xml:7283](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7283)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5116254a9e0ce235).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAttachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7103)

  **Call shape [`glAttachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7103):**

  ```lm2
  image\gpu\sdl\glAttachObjectARB(input_containerObj input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4457) · [gl.xml:7421](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7421)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7b593acfeaabeb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAttachShader`](../../docs/core_catalog/bindings/image.lm2#L9114)

  **Call shape [`glAttachShader`](../../docs/core_catalog/bindings/image.lm2#L9114):**

  ```lm2
  image\gpu\sdl\glAttachShader(input_program input_shader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1045) · [glAttachShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glAttachShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0da02e3401669f3d).

  **Further reading:** [DevDocs: glAttachShader](https://devdocs.io/opengl~4/glattachshader.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L48589)

  **Call shape [`glBeginFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L48589):**

  ```lm2
  image\gpu\sdl\glBeginFragmentShaderATI()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:6507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6507)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce6997b6a22a7b99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L48594)

  **Call shape [`glBeginVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L48594):**

  ```lm2
  image\gpu\sdl\glBeginVertexShaderEXT()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:9285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9285)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91677fbe23073eaa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L44338)

  **Call shape [`glBindFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L44338):**

  ```lm2
  image\gpu\sdl\glBindFragDataLocation(input_program input_color input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1541) · [gl.xml:7616](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7616)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_773e14d76797eb28).

  **Further reading:** [DevDocs: glBindFragDataLocation](https://devdocs.io/opengl~4/glbindfragdatalocation.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L44345)

  **Call shape [`glBindFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L44345):**

  ```lm2
  image\gpu\sdl\glBindFragDataLocationEXT(input_program input_color input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7906) · [gl.xml:7622](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8258b5c4e9019e34).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindFragDataLocationIndexed`](../../docs/core_catalog/bindings/image.lm2#L44221)

  **Call shape [`glBindFragDataLocationIndexed`](../../docs/core_catalog/bindings/image.lm2#L44221):**

  ```lm2
  image\gpu\sdl\glBindFragDataLocationIndexed(input_program input_colorNumber input_index input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1868) · [gl.xml:7629](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7629)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c25dc85605b69517).

  **Further reading:** [DevDocs: glBindFragDataLocationIndexed](https://devdocs.io/opengl~4/glbindfragdatalocationindexed.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindFragDataLocationIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L44236)

  **Call shape [`glBindFragDataLocationIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L44236):**

  ```lm2
  image\gpu\sdl\glBindFragDataLocationIndexedEXT(input_program input_colorNumber input_index input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1134) · [gl.xml:7636](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7636)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90dc996b8237ca9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L8662)

  **Call shape [`glBindFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L8662):**

  ```lm2
  image\gpu\sdl\glBindFragmentShaderATI(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6505) · [gl.xml:7644](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7644)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdb6f1190e5e5888).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L5609)

  **Call shape [`glBindParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L5609):**

  ```lm2
  image\gpu\sdl\glBindParameterEXT(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9315) · [gl.xml:7707](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7707)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d411dbb2adb1e57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindProgramARB`](../../docs/core_catalog/bindings/image.lm2#L24150)

  **Call shape [`glBindProgramARB`](../../docs/core_catalog/bindings/image.lm2#L24150):**

  ```lm2
  image\gpu\sdl\glBindProgramARB(input_target input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3578) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3960848456fbb665).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindProgramNV`](../../docs/core_catalog/bindings/image.lm2#L23999)

  **Call shape [`glBindProgramNV`](../../docs/core_catalog/bindings/image.lm2#L23999):**

  ```lm2
  image\gpu\sdl\glBindProgramNV(input_target input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12083) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9b1b21a7df164bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L9075)

  **Call shape [`glBindProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L9075):**

  ```lm2
  image\gpu\sdl\glBindProgramPipeline(input_pipeline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2241) · [glBindProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindProgramPipeline.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6825dc77e42cdc8).

  **Further reading:** [DevDocs: glBindProgramPipeline](https://devdocs.io/opengl~4/glbindprogrampipeline.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L9098)

  **Call shape [`glBindProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L9098):**

  ```lm2
  image\gpu\sdl\glBindProgramPipelineEXT(input_pipeline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1903) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3591388159cf0815).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L8667)

  **Call shape [`glBindVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L8667):**

  ```lm2
  image\gpu\sdl\glBindVertexShaderEXT(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9287) · [gl.xml:7838](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7838)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ad5913ce74d01a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L25440)

  **Call shape [`glColorFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L25440):**

  ```lm2
  image\gpu\sdl\glColorFragmentOp1ATI(input_op input_dst input_dstMask input_dstMod input_arg1 input_arg1Rep input_arg1Mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6511) · [gl.xml:9106](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9106)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8eb0a675a1a6569c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L25494)

  **Call shape [`glColorFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L25494):**

  ```lm2
  image\gpu\sdl\glColorFragmentOp2ATI(input_op input_dst input_dstMask input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6512) · [gl.xml:9116](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9116)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0d5057fb82b097ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L25560)

  **Call shape [`glColorFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L25560):**

  ```lm2
  image\gpu\sdl\glColorFragmentOp3ATI(input_op input_dst input_dstMask input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod input_arg3 input_arg3Rep input_arg3Mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6513) · [gl.xml:9129](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9129)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e0150dd567f46941).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDetachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7092)

  **Call shape [`glDetachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7092):**

  ```lm2
  image\gpu\sdl\glDetachObjectARB(input_containerObj input_attachedObj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4452) · [gl.xml:11055](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11055)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e97cb098bc8f588).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDetachShader`](../../docs/core_catalog/bindings/image.lm2#L9120)

  **Call shape [`glDetachShader`](../../docs/core_catalog/bindings/image.lm2#L9120):**

  ```lm2
  image\gpu\sdl\glDetachShader(input_program input_shader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1052) · [glDetachShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDetachShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e84cb4e9c56c60d).

  **Further reading:** [DevDocs: glDetachShader](https://devdocs.io/opengl~4/gldetachshader.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L48624)

  **Call shape [`glEndFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L48624):**

  ```lm2
  image\gpu\sdl\glEndFragmentShaderATI()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:6508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6508)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3f9bd13085a89c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L48649)

  **Call shape [`glEndVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L48649):**

  ```lm2
  image\gpu\sdl\glEndVertexShaderEXT()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:9286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9286)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ede8ccc82356e4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenVertexShadersEXT`](../../docs/core_catalog/bindings/image.lm2#L9233)

  **Call shape [`glGenVertexShadersEXT`](../../docs/core_catalog/bindings/image.lm2#L9233):**

  ```lm2
  image\gpu\sdl\glGenVertexShadersEXT(input_range)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9288) · [gl.xml:13011](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13011)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d46d1b7e0d57f90f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveSubroutineName`](../../docs/core_catalog/bindings/image.lm2#L34995)

  **Call shape [`glGetActiveSubroutineName`](../../docs/core_catalog/bindings/image.lm2#L34995):**

  ```lm2
  image\gpu\sdl\glGetActiveSubroutineName(input_program input_shadertype input_index input_bufSize input_length input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2084) · [glGetActiveSubroutineName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_63e10693aa4b4ae5).

  **Further reading:** [DevDocs: glGetActiveSubroutineName](https://devdocs.io/opengl~4/glgetactivesubroutinename.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveSubroutineUniformName`](../../docs/core_catalog/bindings/image.lm2#L35009)

  **Call shape [`glGetActiveSubroutineUniformName`](../../docs/core_catalog/bindings/image.lm2#L35009):**

  ```lm2
  image\gpu\sdl\glGetActiveSubroutineUniformName(input_program input_shadertype input_index input_bufSize input_length input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2083) · [glGetActiveSubroutineUniformName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineUniformName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14a8df0dcd5b0dcc).

  **Further reading:** [DevDocs: glGetActiveSubroutineUniformName](https://devdocs.io/opengl~4/glgetactivesubroutineuniformname.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveSubroutineUniformiv`](../../docs/core_catalog/bindings/image.lm2#L34823)

  **Call shape [`glGetActiveSubroutineUniformiv`](../../docs/core_catalog/bindings/image.lm2#L34823):**

  ```lm2
  image\gpu\sdl\glGetActiveSubroutineUniformiv(input_program input_shadertype input_index input_pname input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2082) · [glGetActiveSubroutineUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a27c3f5036ec678).

  **Further reading:** [DevDocs: glGetActiveSubroutineUniformiv](https://devdocs.io/opengl~4/glgetactivesubroutineuniform.xhtml#glGetActiveSubroutineUniformiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveUniform`](../../docs/core_catalog/bindings/image.lm2#L43760)

  **Call shape [`glGetActiveUniform`](../../docs/core_catalog/bindings/image.lm2#L43760):**

  ```lm2
  image\gpu\sdl\glGetActiveUniform(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1056) · [glGetActiveUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84cfdf313a24ea0a).

  **Further reading:** [DevDocs: glGetActiveUniform](https://devdocs.io/opengl~4/glgetactiveuniform.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveUniformARB`](../../docs/core_catalog/bindings/image.lm2#L28009)

  **Call shape [`glGetActiveUniformARB`](../../docs/core_catalog/bindings/image.lm2#L28009):**

  ```lm2
  image\gpu\sdl\glGetActiveUniformARB(input_programObj input_index input_maxLength input_length input_size input_type input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4485) · [gl.xml:13108](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13108)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_704226775f15e6f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveUniformBlockName`](../../docs/core_catalog/bindings/image.lm2#L43703)

  **Call shape [`glGetActiveUniformBlockName`](../../docs/core_catalog/bindings/image.lm2#L43703):**

  ```lm2
  image\gpu\sdl\glGetActiveUniformBlockName(input_program input_uniformBlockIndex input_bufSize input_length input_uniformBlockName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1675) · [glGetActiveUniformBlockName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformBlockName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2514615f1583564a).

  **Further reading:** [DevDocs: glGetActiveUniformBlockName](https://devdocs.io/opengl~4/glgetactiveuniformblockname.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveUniformBlockiv`](../../docs/core_catalog/bindings/image.lm2#L43020)

  **Call shape [`glGetActiveUniformBlockiv`](../../docs/core_catalog/bindings/image.lm2#L43020):**

  ```lm2
  image\gpu\sdl\glGetActiveUniformBlockiv(input_program input_uniformBlockIndex input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1674) · [glGetActiveUniformBlock.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformBlock.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_410eeab8b5fcea2a).

  **Further reading:** [DevDocs: glGetActiveUniformBlockiv](https://devdocs.io/opengl~4/glgetactiveuniformblock.xhtml#glGetActiveUniformBlockiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveUniformName`](../../docs/core_catalog/bindings/image.lm2#L43723)

  **Call shape [`glGetActiveUniformName`](../../docs/core_catalog/bindings/image.lm2#L43723):**

  ```lm2
  image\gpu\sdl\glGetActiveUniformName(input_program input_uniformIndex input_bufSize input_length input_uniformName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1672) · [glGetActiveUniformName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe330d668235d2b9).

  **Further reading:** [DevDocs: glGetActiveUniformName](https://devdocs.io/opengl~4/glgetactiveuniformname.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveUniformsiv`](../../docs/core_catalog/bindings/image.lm2#L42275)

  **Call shape [`glGetActiveUniformsiv`](../../docs/core_catalog/bindings/image.lm2#L42275):**

  ```lm2
  image\gpu\sdl\glGetActiveUniformsiv(input_program input_uniformCount input_uniformIndices input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1671) · [glGetActiveUniformsiv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformsiv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_263bbe8ea515a1df).

  **Further reading:** [DevDocs: glGetActiveUniformsiv](https://devdocs.io/opengl~4/glgetactiveuniformsiv.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetAttachedShaders`](../../docs/core_catalog/bindings/image.lm2#L41668)

  **Call shape [`glGetAttachedShaders`](../../docs/core_catalog/bindings/image.lm2#L41668):**

  ```lm2
  image\gpu\sdl\glGetAttachedShaders(input_program input_maxCount input_count input_shaders)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1057) · [glGetAttachedShaders.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetAttachedShaders.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f268875bcba58ba7).

  **Further reading:** [DevDocs: glGetAttachedShaders](https://devdocs.io/opengl~4/glgetattachedshaders.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLinkProgram`](../../docs/core_catalog/bindings/image.lm2#L9166)

  **Call shape [`glLinkProgram`](../../docs/core_catalog/bindings/image.lm2#L9166):**

  ```lm2
  image\gpu\sdl\glLinkProgram(input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1073) · [glLinkProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glLinkProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6445c3bf464b21ca).

  **Further reading:** [DevDocs: glLinkProgram](https://devdocs.io/opengl~4/gllinkprogram.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLinkProgramARB`](../../docs/core_catalog/bindings/image.lm2#L7121)

  **Call shape [`glLinkProgramARB`](../../docs/core_catalog/bindings/image.lm2#L7121):**

  ```lm2
  image\gpu\sdl\glLinkProgramARB(input_programObj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4458) · [gl.xml:17292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17292)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5eff4fdde1c9a0b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameteri`](../../docs/core_catalog/bindings/image.lm2#L33495)

  **Call shape [`glProgramParameteri`](../../docs/core_catalog/bindings/image.lm2#L33495):**

  ```lm2
  image\gpu\sdl\glProgramParameteri(input_program input_pname input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2237) · [glProgramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b4b00e5aa9ae3a1).

  **Further reading:** [DevDocs: glProgramParameteri](https://devdocs.io/opengl~4/glprogramparameter.xhtml#glProgramParameteri) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameteriARB`](../../docs/core_catalog/bindings/image.lm2#L33502)

  **Call shape [`glProgramParameteriARB`](../../docs/core_catalog/bindings/image.lm2#L33502):**

  ```lm2
  image\gpu\sdl\glProgramParameteriARB(input_program input_pname input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3651) · [glProgramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67cdb5a8258b8927).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L33509)

  **Call shape [`glProgramParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L33509):**

  ```lm2
  image\gpu\sdl\glProgramParameteriEXT(input_program input_pname input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7826) · [glProgramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03c1d54bba684d53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetAttachedObjectsARB`](../../docs/core_catalog/bindings/image.lm2#L27960)

  **Call shape [`glGetAttachedObjectsARB`](../../docs/core_catalog/bindings/image.lm2#L27960):**

  ```lm2
  image\gpu\sdl\glGetAttachedObjectsARB(input_containerObj input_maxCount input_count input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4483) · [gl.xml:13176](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13176)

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

- [`image\gpu\GetGPUShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L49033)

  Returns the supported shader formats for this GPU context.

  **Result:** a bitflag indicating which shader formats the driver is able to
  consume.

  **Call shape [`SDL_GetGPUShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L49033):**

  ```lm2
  image\gpu\sdl\GetGPUShaderFormats(input_device)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_gpu.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-787)

  Source: [SDL_gpu.h:2477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2477) · [SDL_gpu.h:2486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2486)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd3479b059b1ee64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_GetGPUShaderFormats](https://wiki.libsdl.org/SDL3/SDL_GetGPUShaderFormats) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L44572)

  **Call shape [`glGetFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L44572):**

  ```lm2
  image\gpu\sdl\glGetFragDataLocation(input_program input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1542) · [gl.xml:13710](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13710)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77b38a24829684fe).

  **Further reading:** [DevDocs: glGetFragDataLocation](https://devdocs.io/opengl~4/glgetfragdatalocation.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L44578)

  **Call shape [`glGetFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L44578):**

  ```lm2
  image\gpu\sdl\glGetFragDataLocationEXT(input_program input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7907) · [gl.xml:13715](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13715)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fdd728aecee358f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInvariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L35507)

  **Call shape [`glGetInvariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L35507):**

  ```lm2
  image\gpu\sdl\glGetInvariantBooleanvEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9321) · [gl.xml:13996](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_226a09223a3e8bb3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInvariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L35639)

  **Call shape [`glGetInvariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L35639):**

  ```lm2
  image\gpu\sdl\glGetInvariantFloatvEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9323) · [gl.xml:14002](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14002)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efeac21ce570e554).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInvariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L35916)

  **Call shape [`glGetInvariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L35916):**

  ```lm2
  image\gpu\sdl\glGetInvariantIntegervEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9322) · [gl.xml:14008](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14008)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48b39584ff379429).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetLocalConstantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L35514)

  **Call shape [`glGetLocalConstantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L35514):**

  ```lm2
  image\gpu\sdl\glGetLocalConstantBooleanvEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9324) · [gl.xml:14058](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14058)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d01ddac1cff0dd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetLocalConstantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L35646)

  **Call shape [`glGetLocalConstantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L35646):**

  ```lm2
  image\gpu\sdl\glGetLocalConstantFloatvEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9326) · [gl.xml:14064](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14064)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef1574dc7f71ac73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetLocalConstantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L35923)

  **Call shape [`glGetLocalConstantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L35923):**

  ```lm2
  image\gpu\sdl\glGetLocalConstantIntegervEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9325) · [gl.xml:14070](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14070)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93c2fbb5ef4249b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedProgramLocalParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L35218)

  **Call shape [`glGetNamedProgramLocalParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L35218):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramLocalParameterIivEXT(input_program input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7514) · [gl.xml:14418](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14418)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f9122ae73e3bbdb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedProgramLocalParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L35271)

  **Call shape [`glGetNamedProgramLocalParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L35271):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramLocalParameterIuivEXT(input_program input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7515) · [gl.xml:14425](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14425)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f19933dd6c9ff92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedProgramLocalParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L35186)

  **Call shape [`glGetNamedProgramLocalParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L35186):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramLocalParameterdvEXT(input_program input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7526) · [gl.xml:14432](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14432)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b685bb2f8dbdd0a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedProgramLocalParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L35202)

  **Call shape [`glGetNamedProgramLocalParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L35202):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramLocalParameterfvEXT(input_program input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7527) · [gl.xml:14439](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14439)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_668ce1a2e5424a93).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L33177)

  **Call shape [`glGetNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L33177):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramStringEXT(input_program input_target input_pname input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7529) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f18e0ea939c4fa8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedProgramivEXT`](../../docs/core_catalog/bindings/image.lm2#L33267)

  **Call shape [`glGetNamedProgramivEXT`](../../docs/core_catalog/bindings/image.lm2#L33267):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramivEXT(input_program input_target input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7528) · [gl.xml:14453](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14453)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce56a27f66f65c05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L30068)

  **Call shape [`glGetNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L30068):**

  ```lm2
  image\gpu\sdl\glGetNamedStringARB(input_namelen input_name input_bufSize input_stringlen input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4545) · [gl.xml:14472](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14472)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e23ca92bba4e3bfa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedStringivARB`](../../docs/core_catalog/bindings/image.lm2#L30050)

  **Call shape [`glGetNamedStringivARB`](../../docs/core_catalog/bindings/image.lm2#L30050):**

  ```lm2
  image\gpu\sdl\glGetNamedStringivARB(input_namelen input_name input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4546) · [gl.xml:14480](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14480)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95b178185e45d4f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramEnvParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L25840)

  **Call shape [`glGetProgramEnvParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L25840):**

  ```lm2
  image\gpu\sdl\glGetProgramEnvParameterIivNV(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10503) · [gl.xml:14847](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14847)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_beee7e30dd6cd4ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramEnvParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L25916)

  **Call shape [`glGetProgramEnvParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L25916):**

  ```lm2
  image\gpu\sdl\glGetProgramEnvParameterIuivNV(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10504) · [gl.xml:14853](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14853)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b587a461445a74f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramEnvParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L25685)

  **Call shape [`glGetProgramEnvParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L25685):**

  ```lm2
  image\gpu\sdl\glGetProgramEnvParameterdvARB(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3589) · [gl.xml:14859](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14859)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62470fa8503ed403).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramEnvParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L25784)

  **Call shape [`glGetProgramEnvParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L25784):**

  ```lm2
  image\gpu\sdl\glGetProgramEnvParameterfvARB(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3590) · [gl.xml:14865](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14865)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c58ca8a2543dc63c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramInfoLog`](../../docs/core_catalog/bindings/image.lm2#L41570)

  **Call shape [`glGetProgramInfoLog`](../../docs/core_catalog/bindings/image.lm2#L41570):**

  ```lm2
  image\gpu\sdl\glGetProgramInfoLog(input_program input_bufSize input_length input_infoLog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1060) · [glGetProgramInfoLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramInfoLog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b191c6fba8d88279).

  **Further reading:** [DevDocs: glGetProgramInfoLog](https://devdocs.io/opengl~4/glgetprograminfolog.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramInterfaceiv`](../../docs/core_catalog/bindings/image.lm2#L33233)

  **Call shape [`glGetProgramInterfaceiv`](../../docs/core_catalog/bindings/image.lm2#L33233):**

  ```lm2
  image\gpu\sdl\glGetProgramInterfaceiv(input_program input_programInterface input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2785) · [glGetProgramInterface.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramInterface.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f30a480afdef903).

  **Further reading:** [DevDocs: glGetProgramInterfaceiv](https://devdocs.io/opengl~4/glgetprograminterface.xhtml#glGetProgramInterfaceiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramLocalParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L25847)

  **Call shape [`glGetProgramLocalParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L25847):**

  ```lm2
  image\gpu\sdl\glGetProgramLocalParameterIivNV(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10501) · [gl.xml:14886](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14886)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd359298ce3981e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramLocalParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L25923)

  **Call shape [`glGetProgramLocalParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L25923):**

  ```lm2
  image\gpu\sdl\glGetProgramLocalParameterIuivNV(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10502) · [gl.xml:14892](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14892)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77b18fefed169ed2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramLocalParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L25692)

  **Call shape [`glGetProgramLocalParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L25692):**

  ```lm2
  image\gpu\sdl\glGetProgramLocalParameterdvARB(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3591) · [gl.xml:14898](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b898ca69c7f21aeb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramLocalParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L25791)

  **Call shape [`glGetProgramLocalParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L25791):**

  ```lm2
  image\gpu\sdl\glGetProgramLocalParameterfvARB(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3592) · [gl.xml:14904](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14904)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d5e2a98623e3a6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramNamedParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L42171)

  **Call shape [`glGetProgramNamedParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L42171):**

  ```lm2
  image\gpu\sdl\glGetProgramNamedParameterdvNV(input_id input_len input_name input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10343) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a543ad9e1fd6252).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramNamedParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L42187)

  **Call shape [`glGetProgramNamedParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L42187):**

  ```lm2
  image\gpu\sdl\glGetProgramNamedParameterfvNV(input_id input_len input_name input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10342) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e1a0523a4a2fd4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L24461)

  **Call shape [`glGetProgramParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L24461):**

  ```lm2
  image\gpu\sdl\glGetProgramParameterdvNV(input_target input_index input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12087) · [gl.xml:14926](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14926)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a5780114c8d5213).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L24485)

  **Call shape [`glGetProgramParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L24485):**

  ```lm2
  image\gpu\sdl\glGetProgramParameterfvNV(input_target input_index input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12088) · [gl.xml:14934](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14934)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11a71086024dc15a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramPipelineInfoLog`](../../docs/core_catalog/bindings/image.lm2#L41540)

  **Call shape [`glGetProgramPipelineInfoLog`](../../docs/core_catalog/bindings/image.lm2#L41540):**

  ```lm2
  image\gpu\sdl\glGetProgramPipelineInfoLog(input_pipeline input_bufSize input_length input_infoLog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2297) · [glGetProgramPipelineInfoLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramPipelineInfoLog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_946f580e6f43c619).

  **Further reading:** [DevDocs: glGetProgramPipelineInfoLog](https://devdocs.io/opengl~4/glgetprogrampipelineinfolog.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramPipelineInfoLogEXT`](../../docs/core_catalog/bindings/image.lm2#L41555)

  **Call shape [`glGetProgramPipelineInfoLogEXT`](../../docs/core_catalog/bindings/image.lm2#L41555):**

  ```lm2
  image\gpu\sdl\glGetProgramPipelineInfoLogEXT(input_pipeline input_bufSize input_length input_infoLog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1907) · [gl.xml:14949](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14949)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f130381b85fcbc69).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramPipelineiv`](../../docs/core_catalog/bindings/image.lm2#L36051)

  **Call shape [`glGetProgramPipelineiv`](../../docs/core_catalog/bindings/image.lm2#L36051):**

  ```lm2
  image\gpu\sdl\glGetProgramPipelineiv(input_pipeline input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2245) · [glGetProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramPipeline.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_773a79507df2e491).

  **Further reading:** [DevDocs: glGetProgramPipelineiv](https://devdocs.io/opengl~4/glgetprogrampipeline.xhtml#glGetProgramPipelineiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramPipelineivEXT`](../../docs/core_catalog/bindings/image.lm2#L36064)

  **Call shape [`glGetProgramPipelineivEXT`](../../docs/core_catalog/bindings/image.lm2#L36064):**

  ```lm2
  image\gpu\sdl\glGetProgramPipelineivEXT(input_pipeline input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1908) · [gl.xml:14962](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14962)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_988dbe27b9cbf915).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramStageiv`](../../docs/core_catalog/bindings/image.lm2#L33252)

  **Call shape [`glGetProgramStageiv`](../../docs/core_catalog/bindings/image.lm2#L33252):**

  ```lm2
  image\gpu\sdl\glGetProgramStageiv(input_program input_shadertype input_pname input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2087) · [glGetProgramStage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramStage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c5e7c5e2e81fafc).

  **Further reading:** [DevDocs: glGetProgramStageiv](https://devdocs.io/opengl~4/glgetprogramstage.xhtml#glGetProgramStageiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L17239)

  **Call shape [`glGetProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L17239):**

  ```lm2
  image\gpu\sdl\glGetProgramStringARB(input_target input_pname input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3594) · [gl.xml:15030](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15030)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f62eebd61a34512f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramStringNV`](../../docs/core_catalog/bindings/image.lm2#L36364)

  **Call shape [`glGetProgramStringNV`](../../docs/core_catalog/bindings/image.lm2#L36364):**

  ```lm2
  image\gpu\sdl\glGetProgramStringNV(input_id input_pname input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12090) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57aaac5ef7d6cceb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramSubroutineParameteruivNV`](../../docs/core_catalog/bindings/image.lm2#L25903)

  **Call shape [`glGetProgramSubroutineParameteruivNV`](../../docs/core_catalog/bindings/image.lm2#L25903):**

  ```lm2
  image\gpu\sdl\glGetProgramSubroutineParameteruivNV(input_target input_index input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10522) · [gl.xml:15043](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15043)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35ccad34b92c5a87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramiv`](../../docs/core_catalog/bindings/image.lm2#L36083)

  **Call shape [`glGetProgramiv`](../../docs/core_catalog/bindings/image.lm2#L36083):**

  ```lm2
  image\gpu\sdl\glGetProgramiv(input_program input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1059) · [glGetProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57e771111e381e16).

  **Further reading:** [DevDocs: glGetProgramiv](https://devdocs.io/opengl~4/glgetprogram.xhtml#glGetProgramiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramivARB`](../../docs/core_catalog/bindings/image.lm2#L17860)

  **Call shape [`glGetProgramivARB`](../../docs/core_catalog/bindings/image.lm2#L17860):**

  ```lm2
  image\gpu\sdl\glGetProgramivARB(input_target input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3593) · [gl.xml:15056](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15056)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bdfafbaf0d148ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetProgramivNV`](../../docs/core_catalog/bindings/image.lm2#L35857)

  **Call shape [`glGetProgramivNV`](../../docs/core_catalog/bindings/image.lm2#L35857):**

  ```lm2
  image\gpu\sdl\glGetProgramivNV(input_id input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12089) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2cd9aabd64d56922).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetShaderInfoLog`](../../docs/core_catalog/bindings/image.lm2#L41585)

  **Call shape [`glGetShaderInfoLog`](../../docs/core_catalog/bindings/image.lm2#L41585):**

  ```lm2
  image\gpu\sdl\glGetShaderInfoLog(input_shader input_bufSize input_length input_infoLog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1062) · [glGetShaderInfoLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShaderInfoLog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04405dc1edcaec2e).

  **Further reading:** [DevDocs: glGetShaderInfoLog](https://devdocs.io/opengl~4/glgetshaderinfolog.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetShaderPrecisionFormat`](../../docs/core_catalog/bindings/image.lm2#L18115)

  **Call shape [`glGetShaderPrecisionFormat`](../../docs/core_catalog/bindings/image.lm2#L18115):**

  ```lm2
  image\gpu\sdl\glGetShaderPrecisionFormat(input_shadertype input_precisiontype input_range input_precision)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2232) · [glGetShaderPrecisionFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShaderPrecisionFormat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4204761f7b319695).

  **Further reading:** [DevDocs: glGetShaderPrecisionFormat](https://devdocs.io/opengl~4/glgetshaderprecisionformat.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetShaderiv`](../../docs/core_catalog/bindings/image.lm2#L36182)

  **Call shape [`glGetShaderiv`](../../docs/core_catalog/bindings/image.lm2#L36182):**

  ```lm2
  image\gpu\sdl\glGetShaderiv(input_shader input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1061) · [glGetShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8297a8cc8d393213).

  **Further reading:** [DevDocs: glGetShaderiv](https://devdocs.io/opengl~4/glgetshader.xhtml#glGetShaderiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSubroutineIndex`](../../docs/core_catalog/bindings/image.lm2#L36683)

  **Call shape [`glGetSubroutineIndex`](../../docs/core_catalog/bindings/image.lm2#L36683):**

  ```lm2
  image\gpu\sdl\glGetSubroutineIndex(input_program input_shadertype input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2081) · [glGetSubroutineIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSubroutineIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_467235329b68c898).

  **Further reading:** [DevDocs: glGetSubroutineIndex](https://devdocs.io/opengl~4/glgetsubroutineindex.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSubroutineUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L36668)

  **Call shape [`glGetSubroutineUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L36668):**

  ```lm2
  image\gpu\sdl\glGetSubroutineUniformLocation(input_program input_shadertype input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2080) · [glGetSubroutineUniformLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSubroutineUniformLocation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24ef27094f7d03b2).

  **Further reading:** [DevDocs: glGetSubroutineUniformLocation](https://devdocs.io/opengl~4/glgetsubroutineuniformlocation.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformBlockIndex`](../../docs/core_catalog/bindings/image.lm2#L44625)

  **Call shape [`glGetUniformBlockIndex`](../../docs/core_catalog/bindings/image.lm2#L44625):**

  ```lm2
  image\gpu\sdl\glGetUniformBlockIndex(input_program input_uniformBlockName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1673) · [glGetUniformBlockIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniformBlockIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f6c905e574db42e8).

  **Further reading:** [DevDocs: glGetUniformBlockIndex](https://devdocs.io/opengl~4/glgetuniformblockindex.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformBufferSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L37523)

  **Call shape [`glGetUniformBufferSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L37523):**

  ```lm2
  image\gpu\sdl\glGetUniformBufferSizeEXT(input_program input_location)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6814) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0de22c7fc6106120).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformIndices`](../../docs/core_catalog/bindings/image.lm2#L41708)

  **Call shape [`glGetUniformIndices`](../../docs/core_catalog/bindings/image.lm2#L41708):**

  ```lm2
  image\gpu\sdl\glGetUniformIndices(input_program input_uniformCount input_uniformNames input_uniformIndices)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1670) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93dbd120558b551b).

  **Further reading:** [DevDocs: glGetUniformIndices](https://devdocs.io/opengl~4/glgetuniformindices.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L44585)

  **Call shape [`glGetUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L44585):**

  ```lm2
  image\gpu\sdl\glGetUniformLocation(input_program input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1064) · [glGetUniformLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniformLocation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d067f25ad65e1e0b).

  **Further reading:** [DevDocs: glGetUniformLocation](https://devdocs.io/opengl~4/glgetuniformlocation.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformLocationARB`](../../docs/core_catalog/bindings/image.lm2#L28041)

  **Call shape [`glGetUniformLocationARB`](../../docs/core_catalog/bindings/image.lm2#L28041):**

  ```lm2
  image\gpu\sdl\glGetUniformLocationARB(input_programObj input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4484) · [gl.xml:15824](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15824)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a0463ed1a36a772).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L37534)

  **Call shape [`glGetUniformOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L37534):**

  ```lm2
  image\gpu\sdl\glGetUniformOffsetEXT(input_program input_location)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6815) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4fee0c665fe04938).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformSubroutineuiv`](../../docs/core_catalog/bindings/image.lm2#L21807)

  **Call shape [`glGetUniformSubroutineuiv`](../../docs/core_catalog/bindings/image.lm2#L21807):**

  ```lm2
  image\gpu\sdl\glGetUniformSubroutineuiv(input_shadertype input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2086) · [glGetUniformSubroutine.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniformSubroutine.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5d95af3915140eae).

  **Further reading:** [DevDocs: glGetUniformSubroutineuiv](https://devdocs.io/opengl~4/glgetuniformsubroutine.xhtml#glGetUniformSubroutineuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformdv`](../../docs/core_catalog/bindings/image.lm2#L40588)

  **Call shape [`glGetUniformdv`](../../docs/core_catalog/bindings/image.lm2#L40588):**

  ```lm2
  image\gpu\sdl\glGetUniformdv(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2079) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b76c12e70b687dae).

  **Further reading:** [DevDocs: glGetUniformdv](https://devdocs.io/opengl~4/glgetuniform.xhtml#glGetUniformdv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformfv`](../../docs/core_catalog/bindings/image.lm2#L40602)

  **Call shape [`glGetUniformfv`](../../docs/core_catalog/bindings/image.lm2#L40602):**

  ```lm2
  image\gpu\sdl\glGetUniformfv(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1065) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9125b4592ae72e57).

  **Further reading:** [DevDocs: glGetUniformfv](https://devdocs.io/opengl~4/glgetuniform.xhtml#glGetUniformfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L27899)

  **Call shape [`glGetUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L27899):**

  ```lm2
  image\gpu\sdl\glGetUniformfvARB(input_programObj input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4486) · [gl.xml:15853](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15853)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cfba1ec5be066f8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L40630)

  **Call shape [`glGetUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L40630):**

  ```lm2
  image\gpu\sdl\glGetUniformi64vARB(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3746) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8a8ab1822b2b4c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformi64vNV`](../../docs/core_catalog/bindings/image.lm2#L40644)

  **Call shape [`glGetUniformi64vNV`](../../docs/core_catalog/bindings/image.lm2#L40644):**

  ```lm2
  image\gpu\sdl\glGetUniformi64vNV(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5881) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dda7f9e11a462929).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformiv`](../../docs/core_catalog/bindings/image.lm2#L40616)

  **Call shape [`glGetUniformiv`](../../docs/core_catalog/bindings/image.lm2#L40616):**

  ```lm2
  image\gpu\sdl\glGetUniformiv(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1066) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2b27218f62fe739).

  **Further reading:** [DevDocs: glGetUniformiv](https://devdocs.io/opengl~4/glgetuniform.xhtml#glGetUniformiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L27913)

  **Call shape [`glGetUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L27913):**

  ```lm2
  image\gpu\sdl\glGetUniformivARB(input_programObj input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4487) · [gl.xml:15878](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15878)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_15b62312cde93a38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L40679)

  **Call shape [`glGetUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L40679):**

  ```lm2
  image\gpu\sdl\glGetUniformui64vARB(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3747) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ce9c478a51191fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40693)

  **Call shape [`glGetUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40693):**

  ```lm2
  image\gpu\sdl\glGetUniformui64vNV(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5882) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff5f38608a3bce35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L40658)

  **Call shape [`glGetUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L40658):**

  ```lm2
  image\gpu\sdl\glGetUniformuiv(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1540) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce3c0efc2865bc49).

  **Further reading:** [DevDocs: glGetUniformuiv](https://devdocs.io/opengl~4/glgetuniform.xhtml#glGetUniformuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUniformuivEXT`](../../docs/core_catalog/bindings/image.lm2#L40665)

  **Call shape [`glGetUniformuivEXT`](../../docs/core_catalog/bindings/image.lm2#L40665):**

  ```lm2
  image\gpu\sdl\glGetUniformuivEXT(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7905) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_586ed043481670b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVariantArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L35626)

  **Call shape [`glGetVariantArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L35626):**

  ```lm2
  image\gpu\sdl\glGetVariantArrayObjectfvATI(input_id input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6644) · [gl.xml:15921](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15921)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c0edff0efbdd98b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVariantArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L35886)

  **Call shape [`glGetVariantArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L35886):**

  ```lm2
  image\gpu\sdl\glGetVariantArrayObjectivATI(input_id input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6645) · [gl.xml:15927](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15927)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01ff70fe4d94e938).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L35521)

  **Call shape [`glGetVariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L35521):**

  ```lm2
  image\gpu\sdl\glGetVariantBooleanvEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9317) · [gl.xml:15933](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15933)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a8b20ea0cb6c26b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L35653)

  **Call shape [`glGetVariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L35653):**

  ```lm2
  image\gpu\sdl\glGetVariantFloatvEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9319) · [gl.xml:15939](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15939)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24a80439e1d10a47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L35930)

  **Call shape [`glGetVariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L35930):**

  ```lm2
  image\gpu\sdl\glGetVariantIntegervEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9318) · [gl.xml:15945](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15945)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e89b4fe40ad6984).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVariantPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L37002)

  **Call shape [`glGetVariantPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L37002):**

  ```lm2
  image\gpu\sdl\glGetVariantPointervEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9320) · [gl.xml:15951](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15951)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_60794051731210a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformdv`](../../docs/core_catalog/bindings/image.lm2#L39533)

  **Call shape [`glGetnUniformdv`](../../docs/core_catalog/bindings/image.lm2#L39533):**

  ```lm2
  image\gpu\sdl\glGetnUniformdv(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3121) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53b9ff2a4b89acf5).

  **Further reading:** [DevDocs: glGetnUniformdv](https://devdocs.io/opengl~4/glgetuniform.xhtml#glGetnUniformdv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformdvARB`](../../docs/core_catalog/bindings/image.lm2#L39541)

  **Call shape [`glGetnUniformdvARB`](../../docs/core_catalog/bindings/image.lm2#L39541):**

  ```lm2
  image\gpu\sdl\glGetnUniformdvARB(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4266) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f91128b9989aa1a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformfv`](../../docs/core_catalog/bindings/image.lm2#L39557)

  **Call shape [`glGetnUniformfv`](../../docs/core_catalog/bindings/image.lm2#L39557):**

  ```lm2
  image\gpu\sdl\glGetnUniformfv(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3122) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_809dad2a0fe6a77d).

  **Further reading:** [DevDocs: glGetnUniformfv](https://devdocs.io/opengl~4/glgetuniform.xhtml#glGetnUniformfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L39565)

  **Call shape [`glGetnUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L39565):**

  ```lm2
  image\gpu\sdl\glGetnUniformfvARB(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4263) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a40b6072469cc887).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformfvEXT`](../../docs/core_catalog/bindings/image.lm2#L39580)

  **Call shape [`glGetnUniformfvEXT`](../../docs/core_catalog/bindings/image.lm2#L39580):**

  ```lm2
  image\gpu\sdl\glGetnUniformfvEXT(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1778) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ea54e4d00940614).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformfvKHR`](../../docs/core_catalog/bindings/image.lm2#L39588)

  **Call shape [`glGetnUniformfvKHR`](../../docs/core_catalog/bindings/image.lm2#L39588):**

  ```lm2
  image\gpu\sdl\glGetnUniformfvKHR(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L175) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6b76f16c80e0818).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L39651)

  **Call shape [`glGetnUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L39651):**

  ```lm2
  image\gpu\sdl\glGetnUniformi64vARB(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3748) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a68d2ee4e6f2cb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformiv`](../../docs/core_catalog/bindings/image.lm2#L39604)

  **Call shape [`glGetnUniformiv`](../../docs/core_catalog/bindings/image.lm2#L39604):**

  ```lm2
  image\gpu\sdl\glGetnUniformiv(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3123) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f05d2b92e2dcc7b).

  **Further reading:** [DevDocs: glGetnUniformiv](https://devdocs.io/opengl~4/glgetuniform.xhtml#glGetnUniformiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L39612)

  **Call shape [`glGetnUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L39612):**

  ```lm2
  image\gpu\sdl\glGetnUniformivARB(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4264) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41830985cf34d8d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformivEXT`](../../docs/core_catalog/bindings/image.lm2#L39627)

  **Call shape [`glGetnUniformivEXT`](../../docs/core_catalog/bindings/image.lm2#L39627):**

  ```lm2
  image\gpu\sdl\glGetnUniformivEXT(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1779) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c58875c17c7a20b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformivKHR`](../../docs/core_catalog/bindings/image.lm2#L39635)

  **Call shape [`glGetnUniformivKHR`](../../docs/core_catalog/bindings/image.lm2#L39635):**

  ```lm2
  image\gpu\sdl\glGetnUniformivKHR(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L176) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8affaf553839bf7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L39706)

  **Call shape [`glGetnUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L39706):**

  ```lm2
  image\gpu\sdl\glGetnUniformui64vARB(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3749) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7b0d1af469941ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L39667)

  **Call shape [`glGetnUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L39667):**

  ```lm2
  image\gpu\sdl\glGetnUniformuiv(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3124) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6de17fb7787c8914).

  **Further reading:** [DevDocs: glGetnUniformuiv](https://devdocs.io/opengl~4/glgetuniform.xhtml#glGetnUniformuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformuivARB`](../../docs/core_catalog/bindings/image.lm2#L39675)

  **Call shape [`glGetnUniformuivARB`](../../docs/core_catalog/bindings/image.lm2#L39675):**

  ```lm2
  image\gpu\sdl\glGetnUniformuivARB(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4265) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2c193529904a024).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnUniformuivKHR`](../../docs/core_catalog/bindings/image.lm2#L39690)

  **Call shape [`glGetnUniformuivKHR`](../../docs/core_catalog/bindings/image.lm2#L39690):**

  ```lm2
  image\gpu\sdl\glGetnUniformuivKHR(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L177) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61093158888a6f22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L30012)

  **Call shape [`glIsNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L30012):**

  ```lm2
  image\gpu\sdl\glIsNamedStringARB(input_namelen input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4544) · [gl.xml:16969](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16969)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8dd5521098fd4234).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsProgram`](../../docs/core_catalog/bindings/image.lm2#L9142)

  **Call shape [`glIsProgram`](../../docs/core_catalog/bindings/image.lm2#L9142):**

  ```lm2
  image\gpu\sdl\glIsProgram(input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1071) · [glIsProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb235b0160e97adb).

  **Further reading:** [DevDocs: glIsProgram](https://devdocs.io/opengl~4/glisprogram.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsProgramARB`](../../docs/core_catalog/bindings/image.lm2#L9147)

  **Call shape [`glIsProgramARB`](../../docs/core_catalog/bindings/image.lm2#L9147):**

  ```lm2
  image\gpu\sdl\glIsProgramARB(input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3595) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_932facf509930c4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsProgramNV`](../../docs/core_catalog/bindings/image.lm2#L8623)

  **Call shape [`glIsProgramNV`](../../docs/core_catalog/bindings/image.lm2#L8623):**

  ```lm2
  image\gpu\sdl\glIsProgramNV(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12096) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecc86de5ebbe7b70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L9066)

  **Call shape [`glIsProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L9066):**

  ```lm2
  image\gpu\sdl\glIsProgramPipeline(input_pipeline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2244) · [glIsProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsProgramPipeline.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce2e1b5d8035b79d).

  **Further reading:** [DevDocs: glIsProgramPipeline](https://devdocs.io/opengl~4/glisprogrampipeline.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L9089)

  **Call shape [`glIsProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L9089):**

  ```lm2
  image\gpu\sdl\glIsProgramPipelineEXT(input_pipeline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1909) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f649dd34d4c4816).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsShader`](../../docs/core_catalog/bindings/image.lm2#L9397)

  **Call shape [`glIsShader`](../../docs/core_catalog/bindings/image.lm2#L9397):**

  ```lm2
  image\gpu\sdl\glIsShader(input_shader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1072) · [glIsShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_783bb6dfb19841b8).

  **Further reading:** [DevDocs: glIsShader](https://devdocs.io/opengl~4/glisshader.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsVariantEnabledEXT`](../../docs/core_catalog/bindings/image.lm2#L32468)

  **Call shape [`glIsVariantEnabledEXT`](../../docs/core_catalog/bindings/image.lm2#L32468):**

  ```lm2
  image\gpu\sdl\glIsVariantEnabledEXT(input_id input_cap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9316) · [gl.xml:17105](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17105)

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

- [`image\gpu\PushGPUComputeUniformData`](../../docs/core_catalog/bindings/image.lm2#L45949)

  Pushes data to a uniform slot on the command buffer.

  **Call shape [`SDL_PushGPUComputeUniformData`](../../docs/core_catalog/bindings/image.lm2#L45949):**

  ```lm2
  image\gpu\sdl\PushGPUComputeUniformData(input_command_buffer input_slot_index input_data input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_gpu.c:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1752)

  Source: [SDL_gpu.h:3227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3227) · [SDL_gpu.h:3243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3243)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1e624b211df726f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_PushGPUComputeUniformData](https://wiki.libsdl.org/SDL3/SDL_PushGPUComputeUniformData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\PushGPUFragmentUniformData`](../../docs/core_catalog/bindings/image.lm2#L45958)

  Pushes data to a fragment uniform slot on the command buffer.

  **Call shape [`SDL_PushGPUFragmentUniformData`](../../docs/core_catalog/bindings/image.lm2#L45958):**

  ```lm2
  image\gpu\sdl\PushGPUFragmentUniformData(input_command_buffer input_slot_index input_data input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_gpu.c:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1722)

  Source: [SDL_gpu.h:3205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3205) · [SDL_gpu.h:3221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3221)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_652aa8cd0f11791e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_PushGPUFragmentUniformData](https://wiki.libsdl.org/SDL3/SDL_PushGPUFragmentUniformData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\PushGPUVertexUniformData`](../../docs/core_catalog/bindings/image.lm2#L45967)

  Pushes data to a vertex uniform slot on the command buffer.

  **Call shape [`SDL_PushGPUVertexUniformData`](../../docs/core_catalog/bindings/image.lm2#L45967):**

  ```lm2
  image\gpu\sdl\PushGPUVertexUniformData(input_command_buffer input_slot_index input_data input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_gpu.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1692)

  Source: [SDL_gpu.c:1690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/gpu/SDL_gpu.c#L1690) · [SDL_gpu.h:3180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3180)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5006904278b430d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_PushGPUVertexUniformData](https://wiki.libsdl.org/SDL3/SDL_PushGPUVertexUniformData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1d`](../../docs/core_catalog/bindings/image.lm2#L37670)

  **Call shape [`glProgramUniform1d`](../../docs/core_catalog/bindings/image.lm2#L37670):**

  ```lm2
  image\gpu\sdl\glProgramUniform1d(input_program input_location input_v0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2250) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_161129a95ed29ead).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1dEXT`](../../docs/core_catalog/bindings/image.lm2#L37683)

  **Call shape [`glProgramUniform1dEXT`](../../docs/core_catalog/bindings/image.lm2#L37683):**

  ```lm2
  image\gpu\sdl\glProgramUniform1dEXT(input_program input_location input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7578) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4621a6a73f18e9a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L39722)

  **Call shape [`glProgramUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L39722):**

  ```lm2
  image\gpu\sdl\glProgramUniform1dv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2251) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d428cfe378717ca9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L39730)

  **Call shape [`glProgramUniform1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L39730):**

  ```lm2
  image\gpu\sdl\glProgramUniform1dvEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7582) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9ad02fec35d48b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1f`](../../docs/core_catalog/bindings/image.lm2#L38186)

  **Call shape [`glProgramUniform1f`](../../docs/core_catalog/bindings/image.lm2#L38186):**

  ```lm2
  image\gpu\sdl\glProgramUniform1f(input_program input_location input_v0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2248) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aef45e8958c49529).

  **Further reading:** [DevDocs: glProgramUniform1f](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform1f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1fEXT`](../../docs/core_catalog/bindings/image.lm2#L38193)

  **Call shape [`glProgramUniform1fEXT`](../../docs/core_catalog/bindings/image.lm2#L38193):**

  ```lm2
  image\gpu\sdl\glProgramUniform1fEXT(input_program input_location input_v0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7464) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_559876ba1d6fdf56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L39796)

  **Call shape [`glProgramUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L39796):**

  ```lm2
  image\gpu\sdl\glProgramUniform1fv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2249) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3047b540f51c79b).

  **Further reading:** [DevDocs: glProgramUniform1fv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform1fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1fvEXT`](../../docs/core_catalog/bindings/image.lm2#L39806)

  **Call shape [`glProgramUniform1fvEXT`](../../docs/core_catalog/bindings/image.lm2#L39806):**

  ```lm2
  image\gpu\sdl\glProgramUniform1fvEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7472) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8b547fb0bcf805b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1i`](../../docs/core_catalog/bindings/image.lm2#L38308)

  **Call shape [`glProgramUniform1i`](../../docs/core_catalog/bindings/image.lm2#L38308):**

  ```lm2
  image\gpu\sdl\glProgramUniform1i(input_program input_location input_v0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2246) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_106735ecd7becac3).

  **Further reading:** [DevDocs: glProgramUniform1i](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform1i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L38329)

  **Call shape [`glProgramUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L38329):**

  ```lm2
  image\gpu\sdl\glProgramUniform1i64ARB(input_program input_location input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3750) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ef473e383a44c44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L38343)

  **Call shape [`glProgramUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L38343):**

  ```lm2
  image\gpu\sdl\glProgramUniform1i64NV(input_program input_location input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5883) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_545cc73ce17e7a85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L39970)

  **Call shape [`glProgramUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L39970):**

  ```lm2
  image\gpu\sdl\glProgramUniform1i64vARB(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3754) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b65d228e9d7c1639).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L40010)

  **Call shape [`glProgramUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L40010):**

  ```lm2
  image\gpu\sdl\glProgramUniform1i64vNV(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5887) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fef29b2b44d7ef76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1iEXT`](../../docs/core_catalog/bindings/image.lm2#L38315)

  **Call shape [`glProgramUniform1iEXT`](../../docs/core_catalog/bindings/image.lm2#L38315):**

  ```lm2
  image\gpu\sdl\glProgramUniform1iEXT(input_program input_location input_v0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7468) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_975bb624c6f52769).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L39884)

  **Call shape [`glProgramUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L39884):**

  ```lm2
  image\gpu\sdl\glProgramUniform1iv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2247) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40f0c23e472a9265).

  **Further reading:** [DevDocs: glProgramUniform1iv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform1iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L39894)

  **Call shape [`glProgramUniform1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L39894):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ivEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7476) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06c2f1b4f7b57de2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L40288)

  **Call shape [`glProgramUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L40288):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ui(input_program input_location input_v0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2252) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31ef886f0221a143).

  **Further reading:** [DevDocs: glProgramUniform1ui](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform1ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L40342)

  **Call shape [`glProgramUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L40342):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ui64ARB(input_program input_location input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3758) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9cbb7aaf4054da8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40369)

  **Call shape [`glProgramUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40369):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ui64NV(input_program input_location input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5891) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff0ff1fb2b9d18ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L40138)

  **Call shape [`glProgramUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L40138):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ui64vARB(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3762) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e51d3248d857410).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40216)

  **Call shape [`glProgramUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40216):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ui64vNV(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5895) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdeea000112f7ecf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L40295)

  **Call shape [`glProgramUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L40295):**

  ```lm2
  image\gpu\sdl\glProgramUniform1uiEXT(input_program input_location input_v0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7499) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_151a7be0cc47e88a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L40052)

  **Call shape [`glProgramUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L40052):**

  ```lm2
  image\gpu\sdl\glProgramUniform1uiv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2253) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_323247786c460be8).

  **Further reading:** [DevDocs: glProgramUniform1uiv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform1uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L40062)

  **Call shape [`glProgramUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L40062):**

  ```lm2
  image\gpu\sdl\glProgramUniform1uivEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7503) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_596ae983df6d45aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2d`](../../docs/core_catalog/bindings/image.lm2#L37699)

  **Call shape [`glProgramUniform2d`](../../docs/core_catalog/bindings/image.lm2#L37699):**

  ```lm2
  image\gpu\sdl\glProgramUniform2d(input_program input_location input_v0 input_v1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2258) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2dc01b0352a7862c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2dEXT`](../../docs/core_catalog/bindings/image.lm2#L37714)

  **Call shape [`glProgramUniform2dEXT`](../../docs/core_catalog/bindings/image.lm2#L37714):**

  ```lm2
  image\gpu\sdl\glProgramUniform2dEXT(input_program input_location input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7579) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5dae98e17797c4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L39738)

  **Call shape [`glProgramUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L39738):**

  ```lm2
  image\gpu\sdl\glProgramUniform2dv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2259) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bfdad5bab38d6e8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L39746)

  **Call shape [`glProgramUniform2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L39746):**

  ```lm2
  image\gpu\sdl\glProgramUniform2dvEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7583) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf1766d71ff87b6f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2f`](../../docs/core_catalog/bindings/image.lm2#L38209)

  **Call shape [`glProgramUniform2f`](../../docs/core_catalog/bindings/image.lm2#L38209):**

  ```lm2
  image\gpu\sdl\glProgramUniform2f(input_program input_location input_v0 input_v1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2256) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27b6ec742b9fce21).

  **Further reading:** [DevDocs: glProgramUniform2f](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform2f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2fEXT`](../../docs/core_catalog/bindings/image.lm2#L38217)

  **Call shape [`glProgramUniform2fEXT`](../../docs/core_catalog/bindings/image.lm2#L38217):**

  ```lm2
  image\gpu\sdl\glProgramUniform2fEXT(input_program input_location input_v0 input_v1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7465) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a09a78a84fcb02d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L39816)

  **Call shape [`glProgramUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L39816):**

  ```lm2
  image\gpu\sdl\glProgramUniform2fv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2257) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86513caf7368bc25).

  **Further reading:** [DevDocs: glProgramUniform2fv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L39826)

  **Call shape [`glProgramUniform2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L39826):**

  ```lm2
  image\gpu\sdl\glProgramUniform2fvEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7473) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7166c875e943d8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2i`](../../docs/core_catalog/bindings/image.lm2#L38490)

  **Call shape [`glProgramUniform2i`](../../docs/core_catalog/bindings/image.lm2#L38490):**

  ```lm2
  image\gpu\sdl\glProgramUniform2i(input_program input_location input_v0 input_v1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2254) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3bd0d4f1aa8dee9).

  **Further reading:** [DevDocs: glProgramUniform2i](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform2i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L38413)

  **Call shape [`glProgramUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L38413):**

  ```lm2
  image\gpu\sdl\glProgramUniform2i64ARB(input_program input_location input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3751) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe856768b0a2e24b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L38359)

  **Call shape [`glProgramUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L38359):**

  ```lm2
  image\gpu\sdl\glProgramUniform2i64NV(input_program input_location input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5884) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36e6e9a281238e0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L39978)

  **Call shape [`glProgramUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L39978):**

  ```lm2
  image\gpu\sdl\glProgramUniform2i64vARB(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3755) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b52f62622fc922d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L40018)

  **Call shape [`glProgramUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L40018):**

  ```lm2
  image\gpu\sdl\glProgramUniform2i64vNV(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5888) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d53cacd7976ecfb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2iEXT`](../../docs/core_catalog/bindings/image.lm2#L38498)

  **Call shape [`glProgramUniform2iEXT`](../../docs/core_catalog/bindings/image.lm2#L38498):**

  ```lm2
  image\gpu\sdl\glProgramUniform2iEXT(input_program input_location input_v0 input_v1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7469) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a7a0f0ea19e155c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L39904)

  **Call shape [`glProgramUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L39904):**

  ```lm2
  image\gpu\sdl\glProgramUniform2iv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2255) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25ec948967e59c69).

  **Further reading:** [DevDocs: glProgramUniform2iv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform2iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L39914)

  **Call shape [`glProgramUniform2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L39914):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ivEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7477) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b161fe0d22577ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L40509)

  **Call shape [`glProgramUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L40509):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ui(input_program input_location input_v0 input_v1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2260) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a2bb5387d08db7d).

  **Further reading:** [DevDocs: glProgramUniform2ui](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform2ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L40439)

  **Call shape [`glProgramUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L40439):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ui64ARB(input_program input_location input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3759) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f9635b6314d43c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40385)

  **Call shape [`glProgramUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40385):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ui64NV(input_program input_location input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5892) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9881cea41b339eba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L40146)

  **Call shape [`glProgramUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L40146):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ui64vARB(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3763) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2107950851c17807).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40224)

  **Call shape [`glProgramUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40224):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ui64vNV(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5896) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c7b586fb99ec7fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L40517)

  **Call shape [`glProgramUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L40517):**

  ```lm2
  image\gpu\sdl\glProgramUniform2uiEXT(input_program input_location input_v0 input_v1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7500) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4dd195b9ff3dfeb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L40072)

  **Call shape [`glProgramUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L40072):**

  ```lm2
  image\gpu\sdl\glProgramUniform2uiv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2261) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6baca001c4e143aa).

  **Further reading:** [DevDocs: glProgramUniform2uiv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform2uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L40082)

  **Call shape [`glProgramUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L40082):**

  ```lm2
  image\gpu\sdl\glProgramUniform2uivEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7504) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_caf36ec29046e702).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3d`](../../docs/core_catalog/bindings/image.lm2#L37732)

  **Call shape [`glProgramUniform3d`](../../docs/core_catalog/bindings/image.lm2#L37732):**

  ```lm2
  image\gpu\sdl\glProgramUniform3d(input_program input_location input_v0 input_v1 input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2266) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b4d8a20dcb7cf87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3dEXT`](../../docs/core_catalog/bindings/image.lm2#L37749)

  **Call shape [`glProgramUniform3dEXT`](../../docs/core_catalog/bindings/image.lm2#L37749):**

  ```lm2
  image\gpu\sdl\glProgramUniform3dEXT(input_program input_location input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7580) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed667466a92dc03b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L39754)

  **Call shape [`glProgramUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L39754):**

  ```lm2
  image\gpu\sdl\glProgramUniform3dv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2267) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32dc9d191acb7cc5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L39762)

  **Call shape [`glProgramUniform3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L39762):**

  ```lm2
  image\gpu\sdl\glProgramUniform3dvEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7584) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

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

- [`image\gpu\glAreProgramsResidentNV`](../../docs/core_catalog/bindings/image.lm2#L31431)

  **Call shape [`glAreProgramsResidentNV`](../../docs/core_catalog/bindings/image.lm2#L31431):**

  ```lm2
  image\gpu\sdl\glAreProgramsResidentNV(input_n input_programs input_residences)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12082) · [gl.xml:7336](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7336)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d91fe17d0a62a88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExecuteProgramNV`](../../docs/core_catalog/bindings/image.lm2#L25998)

  **Call shape [`glExecuteProgramNV`](../../docs/core_catalog/bindings/image.lm2#L25998):**

  ```lm2
  image\gpu\sdl\glExecuteProgramNV(input_target input_id input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12085) · [gl.xml:12026](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12026)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b79f01c345a5b859).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetProgramsQCOM`](../../docs/core_catalog/bindings/image.lm2#L45894)

  **Call shape [`glExtGetProgramsQCOM`](../../docs/core_catalog/bindings/image.lm2#L45894):**

  ```lm2
  image\gpu\sdl\glExtGetProgramsQCOM(input_programs input_maxPrograms input_numPrograms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3877) · [gl.xml:12057](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12057)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f963e823e97e76fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetShadersQCOM`](../../docs/core_catalog/bindings/image.lm2#L45920)

  **Call shape [`glExtGetShadersQCOM`](../../docs/core_catalog/bindings/image.lm2#L45920):**

  ```lm2
  image\gpu\sdl\glExtGetShadersQCOM(input_shaders input_maxShaders input_numShaders)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3876) · [gl.xml:12069](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12069)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a97bdb7d3bb0d2f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenFragmentShadersATI`](../../docs/core_catalog/bindings/image.lm2#L9228)

  **Call shape [`glGenFragmentShadersATI`](../../docs/core_catalog/bindings/image.lm2#L9228):**

  ```lm2
  image\gpu\sdl\glGenFragmentShadersATI(input_range)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6504) · [gl.xml:12843](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53368d25c890b4db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L30876)

  **Call shape [`glGenProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L30876):**

  ```lm2
  image\gpu\sdl\glGenProgramPipelines(input_n input_pipelines)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2243) · [glGenProgramPipelines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenProgramPipelines.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be64c3cd8df1fb8a).

  **Further reading:** [DevDocs: glGenProgramPipelines](https://devdocs.io/opengl~4/glgenprogrampipelines.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L30887)

  **Call shape [`glGenProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L30887):**

  ```lm2
  image\gpu\sdl\glGenProgramPipelinesEXT(input_n input_pipelines)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1906) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e430ba7d99bdf04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L30898)

  **Call shape [`glGenProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L30898):**

  ```lm2
  image\gpu\sdl\glGenProgramsARB(input_n input_programs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3580) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bad287c93cfb715d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L30904)

  **Call shape [`glGenProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L30904):**

  ```lm2
  image\gpu\sdl\glGenProgramsNV(input_n input_programs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12086) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7873378d67653e52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadProgramNV`](../../docs/core_catalog/bindings/image.lm2#L24889)

  **Call shape [`glLoadProgramNV`](../../docs/core_catalog/bindings/image.lm2#L24889):**

  ```lm2
  image\gpu\sdl\glLoadProgramNV(input_target input_id input_len input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12097) · [gl.xml:17375](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17375)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d89ad7f4149e41d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L33054)

  **Call shape [`glNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L33054):**

  ```lm2
  image\gpu\sdl\glNamedProgramStringEXT(input_program input_target input_format input_len input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7521) · [gl.xml:19622](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1cb7ac8d223c84b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L21844)

  **Call shape [`glNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L21844):**

  ```lm2
  image\gpu\sdl\glNamedStringARB(input_type input_namelen input_name input_stringlen input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4541) · [gl.xml:19678](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19678)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a22a00d5c5b1add1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramPathFragmentInputGenNV`](../../docs/core_catalog/bindings/image.lm2#L37982)

  **Call shape [`glProgramPathFragmentInputGenNV`](../../docs/core_catalog/bindings/image.lm2#L37982):**

  ```lm2
  image\gpu\sdl\glProgramPathFragmentInputGenNV(input_program input_location input_genMode input_components input_coeffs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11101) · [gl.xml:20979](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20979)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_621e145ebfc1f4ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L16515)

  **Call shape [`glProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L16515):**

  ```lm2
  image\gpu\sdl\glProgramStringARB(input_target input_format input_len input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3577) · [gl.xml:20987](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20987)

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

- [`image\gpu\glNamedProgramLocalParameter4dEXT`](../../docs/core_catalog/bindings/image.lm2#L34727)

  **Call shape [`glNamedProgramLocalParameter4dEXT`](../../docs/core_catalog/bindings/image.lm2#L34727):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameter4dEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7522) · [gl.xml:19526](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19526)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82cf280ab781ab92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParameter4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35287)

  **Call shape [`glNamedProgramLocalParameter4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35287):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameter4dvEXT(input_program input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7523) · [gl.xml:19537](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19537)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80b9e2e883591859).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParameter4fEXT`](../../docs/core_catalog/bindings/image.lm2#L34845)

  **Call shape [`glNamedProgramLocalParameter4fEXT`](../../docs/core_catalog/bindings/image.lm2#L34845):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameter4fEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7524) · [gl.xml:19544](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19544)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c86219a99c0ab255).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParameter4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35303)

  **Call shape [`glNamedProgramLocalParameter4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35303):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameter4fvEXT(input_program input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7525) · [gl.xml:19555](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19555)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7d779f1c79e27a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParameterI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L34936)

  **Call shape [`glNamedProgramLocalParameterI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L34936):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameterI4iEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7508) · [gl.xml:19562](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ddbfab5a941bf28b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParameterI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L35319)

  **Call shape [`glNamedProgramLocalParameterI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L35319):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameterI4ivEXT(input_program input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7509) · [gl.xml:19573](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19573)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afe5d8a1a37cce45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParameterI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L35154)

  **Call shape [`glNamedProgramLocalParameterI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L35154):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameterI4uiEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7511) · [gl.xml:19580](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19580)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_964313e146acefb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParameterI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L35335)

  **Call shape [`glNamedProgramLocalParameterI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L35335):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameterI4uivEXT(input_program input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7512) · [gl.xml:19591](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19591)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68752215fceec87f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35076)

  **Call shape [`glNamedProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35076):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameters4fvEXT(input_program input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7507) · [gl.xml:19598](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19598)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_742bfc8c5759747e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParametersI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L35094)

  **Call shape [`glNamedProgramLocalParametersI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L35094):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParametersI4ivEXT(input_program input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7510) · [gl.xml:19606](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19606)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ceacad5ef20b2bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedProgramLocalParametersI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L35112)

  **Call shape [`glNamedProgramLocalParametersI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L35112):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParametersI4uivEXT(input_program input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7513) · [gl.xml:19614](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b7b39c42bbdf92d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramBufferParametersIivNV`](../../docs/core_catalog/bindings/image.lm2#L25317)

  **Call shape [`glProgramBufferParametersIivNV`](../../docs/core_catalog/bindings/image.lm2#L25317):**

  ```lm2
  image\gpu\sdl\glProgramBufferParametersIivNV(input_target input_bindingIndex input_wordIndex input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10807) · [gl.xml:20675](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20675)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c82cd64d4530712b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramBufferParametersIuivNV`](../../docs/core_catalog/bindings/image.lm2#L25335)

  **Call shape [`glProgramBufferParametersIuivNV`](../../docs/core_catalog/bindings/image.lm2#L25335):**

  ```lm2
  image\gpu\sdl\glProgramBufferParametersIuivNV(input_target input_bindingIndex input_wordIndex input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10808) · [gl.xml:20683](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20683)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1075d4478d1bc32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramBufferParametersfvNV`](../../docs/core_catalog/bindings/image.lm2#L25299)

  **Call shape [`glProgramBufferParametersfvNV`](../../docs/core_catalog/bindings/image.lm2#L25299):**

  ```lm2
  image\gpu\sdl\glProgramBufferParametersfvNV(input_target input_bindingIndex input_wordIndex input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10806) · [gl.xml:20691](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20691)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dbbd225a8658d4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L24324)

  **Call shape [`glProgramEnvParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L24324):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameter4dARB(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3581) · [gl.xml:20699](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20699)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2586fde004103b55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L25951)

  **Call shape [`glProgramEnvParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L25951):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameter4dvARB(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3582) · [gl.xml:20709](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20709)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc905543dd991566).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L24562)

  **Call shape [`glProgramEnvParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L24562):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameter4fARB(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3583) · [gl.xml:20715](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20715)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3744cefab27a959d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L26011)

  **Call shape [`glProgramEnvParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L26011):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameter4fvARB(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3584) · [gl.xml:20725](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20725)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_640b9a8d300d0204).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L24602)

  **Call shape [`glProgramEnvParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L24602):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameterI4iNV(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10495) · [gl.xml:20731](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20731)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7905353278d3b083).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L26058)

  **Call shape [`glProgramEnvParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L26058):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameterI4ivNV(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10496) · [gl.xml:20741](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20741)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b72dcab04a2a32e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L25408)

  **Call shape [`glProgramEnvParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L25408):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameterI4uiNV(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10498) · [gl.xml:20747](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20747)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8cb451ddf5a6ce20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L26110)

  **Call shape [`glProgramEnvParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L26110):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameterI4uivNV(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10499) · [gl.xml:20757](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20757)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48a6d7755428e616).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L24803)

  **Call shape [`glProgramEnvParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L24803):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameters4fvEXT(input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7835) · [gl.xml:20763](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20763)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_669b82c4de4704be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L24865)

  **Call shape [`glProgramEnvParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L24865):**

  ```lm2
  image\gpu\sdl\glProgramEnvParametersI4ivNV(input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10497) · [gl.xml:20771](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20771)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3f6307fa5d7e00c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramEnvParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L24922)

  **Call shape [`glProgramEnvParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L24922):**

  ```lm2
  image\gpu\sdl\glProgramEnvParametersI4uivNV(input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10500) · [gl.xml:20778](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f3ffa8ffedfd9d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L24334)

  **Call shape [`glProgramLocalParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L24334):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameter4dARB(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3585) · [gl.xml:20785](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20785)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b59b7d115a89281c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L25958)

  **Call shape [`glProgramLocalParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L25958):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameter4dvARB(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3586) · [gl.xml:20795](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20795)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f2e9c3e7b20f66c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L24572)

  **Call shape [`glProgramLocalParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L24572):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameter4fARB(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3587) · [gl.xml:20801](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20801)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f55e9651d63d767).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L26018)

  **Call shape [`glProgramLocalParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L26018):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameter4fvARB(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3588) · [gl.xml:20811](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20811)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1d90ca0a254fe08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L24612)

  **Call shape [`glProgramLocalParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L24612):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameterI4iNV(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10489) · [gl.xml:20817](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20817)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e07f6c681bd31599).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L26065)

  **Call shape [`glProgramLocalParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L26065):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameterI4ivNV(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10490) · [gl.xml:20827](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20827)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33411cd6da061005).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L25418)

  **Call shape [`glProgramLocalParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L25418):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameterI4uiNV(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10492) · [gl.xml:20833](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20833)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b614625cf362ce5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L26117)

  **Call shape [`glProgramLocalParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L26117):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameterI4uivNV(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10493) · [gl.xml:20843](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e9fa8718d6c70f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L24811)

  **Call shape [`glProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L24811):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameters4fvEXT(input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7836) · [gl.xml:20849](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20849)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_592769f47d331058).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L24873)

  **Call shape [`glProgramLocalParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L24873):**

  ```lm2
  image\gpu\sdl\glProgramLocalParametersI4ivNV(input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10491) · [gl.xml:20857](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20857)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49fda52289f51480).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramLocalParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L24930)

  **Call shape [`glProgramLocalParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L24930):**

  ```lm2
  image\gpu\sdl\glProgramLocalParametersI4uivNV(input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10494) · [gl.xml:20864](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20864)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21b2cc53e0c65606).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramNamedParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L42113)

  **Call shape [`glProgramNamedParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L42113):**

  ```lm2
  image\gpu\sdl\glProgramNamedParameter4dNV(input_id input_len input_name input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10340) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c987c84804eb62f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramNamedParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L42203)

  **Call shape [`glProgramNamedParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L42203):**

  ```lm2
  image\gpu\sdl\glProgramNamedParameter4dvNV(input_id input_len input_name input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10341) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fea972996ab3e68a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramNamedParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L42135)

  **Call shape [`glProgramNamedParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L42135):**

  ```lm2
  image\gpu\sdl\glProgramNamedParameter4fNV(input_id input_len input_name input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10338) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad06f994827f608e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramNamedParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L42219)

  **Call shape [`glProgramNamedParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L42219):**

  ```lm2
  image\gpu\sdl\glProgramNamedParameter4fvNV(input_id input_len input_name input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10339) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f2f379f578dcea36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L24344)

  **Call shape [`glProgramParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L24344):**

  ```lm2
  image\gpu\sdl\glProgramParameter4dNV(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12098) · [gl.xml:20909](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20909)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a09cbfa811abd79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L25971)

  **Call shape [`glProgramParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L25971):**

  ```lm2
  image\gpu\sdl\glProgramParameter4dvNV(input_target input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12099) · [gl.xml:20919](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20919)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_742ba87155ecfb9d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L24582)

  **Call shape [`glProgramParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L24582):**

  ```lm2
  image\gpu\sdl\glProgramParameter4fNV(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12100) · [gl.xml:20926](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20926)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7112013c246592a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L26031)

  **Call shape [`glProgramParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L26031):**

  ```lm2
  image\gpu\sdl\glProgramParameter4fvNV(input_target input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12101) · [gl.xml:20936](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20936)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a13aab6cb378bffc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameters4dvNV`](../../docs/core_catalog/bindings/image.lm2#L24787)

  **Call shape [`glProgramParameters4dvNV`](../../docs/core_catalog/bindings/image.lm2#L24787):**

  ```lm2
  image\gpu\sdl\glProgramParameters4dvNV(input_target input_index input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12102) · [gl.xml:20963](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20963)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df758fe60e85ba63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramParameters4fvNV`](../../docs/core_catalog/bindings/image.lm2#L24826)

  **Call shape [`glProgramParameters4fvNV`](../../docs/core_catalog/bindings/image.lm2#L24826):**

  ```lm2
  image\gpu\sdl\glProgramParameters4fvNV(input_target input_index input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12103) · [gl.xml:20971](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20971)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25b99c504ee22cf6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramSubroutineParametersuivNV`](../../docs/core_catalog/bindings/image.lm2#L23651)

  **Call shape [`glProgramSubroutineParametersuivNV`](../../docs/core_catalog/bindings/image.lm2#L23651):**

  ```lm2
  image\gpu\sdl\glProgramSubroutineParametersuivNV(input_target input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10521) · [gl.xml:20994](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20994)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8da2a9715ae8abe9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-shaders-components"></a>
### Value components and swizzles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `res`, `src`, `num` | Result register, source and component index to extract/insert. |

- [`image\gpu\glExtractComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L9352)

  **Call shape [`glExtractComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L9352):**

  ```lm2
  image\gpu\sdl\glExtractComponentEXT(input_res input_src input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9296) · [gl.xml:12113](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12113)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_020f536b52fbcdc5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInsertComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L9359)

  **Call shape [`glInsertComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L9359):**

  ```lm2
  image\gpu\sdl\glInsertComponentEXT(input_res input_src input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9295) · [gl.xml:16775](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16775)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e47afd2f75c617d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-shaders-variants"></a>
### Constants and variant inputs

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id` | Constant or variant-input identifier. |

- [`image\gpu\glDisableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L8682)

  **Call shape [`glDisableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L8682):**

  ```lm2
  image\gpu\sdl\glDisableVariantClientStateEXT(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9310) · [gl.xml:11103](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39a28209cf3a88f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L8687)

  **Call shape [`glEnableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L8687):**

  ```lm2
  image\gpu\sdl\glEnableVariantClientStateEXT(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9309) · [gl.xml:11800](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11800)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a80a992c2882d10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
