# Shaders, programs and uniforms — 1

Shaders, programs and uniforms — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2277) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\CreateGPUShader`](../../docs/core_catalog/bindings/image.lm2#L42131)

  Creates a shader to be used when creating a graphics pipeline.

  **Result:** a shader object on success, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateGPUShader`](../../docs/core_catalog/bindings/image.lm2#L42131):**

  ```lm2
  image\gpu\sdl\CreateGPUShader(input_device input_createinfo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:2705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2705) · [SDL_gpu.h:2778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82e0d8f475065ce9).

- [`image\gpu\ReleaseGPUShader`](../../docs/core_catalog/bindings/image.lm2#L42317)

  Frees the given shader as soon as it is safe to do so.

  **Call shape [`SDL_ReleaseGPUShader`](../../docs/core_catalog/bindings/image.lm2#L42317):**

  ```lm2
  image\gpu\sdl\ReleaseGPUShader(input_device input_shader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:3123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3123) · [SDL_gpu.h:3133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_301af869f9a85e04).

- [`image\gpu\glCompileShader`](../../docs/core_catalog/bindings/image.lm2#L7437)

  **Call shape [`glCompileShader`](../../docs/core_catalog/bindings/image.lm2#L7437):**

  ```lm2
  image\gpu\sdl\glCompileShader(input_shader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1047) · [glCompileShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompileShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23a55945ecc190ca).

- [`image\gpu\glCompileShaderARB`](../../docs/core_catalog/bindings/image.lm2#L5455)

  **Call shape [`glCompileShaderARB`](../../docs/core_catalog/bindings/image.lm2#L5455):**

  ```lm2
  image\gpu\sdl\glCompileShaderARB(input_shaderObj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4455)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89e343339944fcc0).

- [`image\gpu\glCompileShaderIncludeARB`](../../docs/core_catalog/bindings/image.lm2#L37179)

  **Call shape [`glCompileShaderIncludeARB`](../../docs/core_catalog/bindings/image.lm2#L37179):**

  ```lm2
  image\gpu\sdl\glCompileShaderIncludeARB(input_shader input_count input_path input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4543) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0fad375836df1f3d).

- [`image\gpu\glCreateProgram`](../../docs/core_catalog/bindings/image.lm2#L44125)

  **Call shape [`glCreateProgram`](../../docs/core_catalog/bindings/image.lm2#L44125):**

  ```lm2
  image\gpu\sdl\glCreateProgram()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:1048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1048)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8385dd0231d3565e).

- [`image\gpu\glCreateProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L44109)

  **Call shape [`glCreateProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L44109):**

  ```lm2
  image\gpu\sdl\glCreateProgramObjectARB()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:4456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4456)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_342d23090b1f155c).

- [`image\gpu\glCreateProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L27877)

  **Call shape [`glCreateProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L27877):**

  ```lm2
  image\gpu\sdl\glCreateProgramPipelines(input_n input_pipelines)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3109) · [glCreateProgramPipelines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateProgramPipelines.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d698ab304e635bab).

- [`image\gpu\glCreateShader`](../../docs/core_catalog/bindings/image.lm2#L4005)

  **Call shape [`glCreateShader`](../../docs/core_catalog/bindings/image.lm2#L4005):**

  ```lm2
  image\gpu\sdl\glCreateShader(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1049) · [glCreateShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14a0b40dfbe243d3).

- [`image\gpu\glCreateShaderObjectARB`](../../docs/core_catalog/bindings/image.lm2#L3730)

  **Call shape [`glCreateShaderObjectARB`](../../docs/core_catalog/bindings/image.lm2#L3730):**

  ```lm2
  image\gpu\sdl\glCreateShaderObjectARB(input_shaderType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4453) · [glCreateShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e4c6761bf5d2925).

- [`image\gpu\glCreateShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L22983)

  **Call shape [`glCreateShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L22983):**

  ```lm2
  image\gpu\sdl\glCreateShaderProgramEXT(input_type input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8435) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d1ee7dd9bc1d8e9).

- [`image\gpu\glCreateShaderProgramv`](../../docs/core_catalog/bindings/image.lm2#L20245)

  **Call shape [`glCreateShaderProgramv`](../../docs/core_catalog/bindings/image.lm2#L20245):**

  ```lm2
  image\gpu\sdl\glCreateShaderProgramv(input_type input_count input_strings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2240) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7c5cc802f6a9977).

- [`image\gpu\glCreateShaderProgramvEXT`](../../docs/core_catalog/bindings/image.lm2#L20231)

  **Call shape [`glCreateShaderProgramvEXT`](../../docs/core_catalog/bindings/image.lm2#L20231):**

  ```lm2
  image\gpu\sdl\glCreateShaderProgramvEXT(input_type input_count input_strings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1904)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5101409132a4d57d).

- [`image\gpu\glDeleteFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L6713)

  **Call shape [`glDeleteFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L6713):**

  ```lm2
  image\gpu\sdl\glDeleteFragmentShaderATI(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6506)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6083ef9abde863e).

- [`image\gpu\glDeleteNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L26431)

  **Call shape [`glDeleteNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L26431):**

  ```lm2
  image\gpu\sdl\glDeleteNamedStringARB(input_namelen input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4542)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1a853471fdf14eb).

- [`image\gpu\glDeleteObjectARB`](../../docs/core_catalog/bindings/image.lm2#L5427)

  **Call shape [`glDeleteObjectARB`](../../docs/core_catalog/bindings/image.lm2#L5427):**

  ```lm2
  image\gpu\sdl\glDeleteObjectARB(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4450)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01df2511001a5094).

- [`image\gpu\glDeleteProgram`](../../docs/core_catalog/bindings/image.lm2#L7195)

  **Call shape [`glDeleteProgram`](../../docs/core_catalog/bindings/image.lm2#L7195):**

  ```lm2
  image\gpu\sdl\glDeleteProgram(input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1050) · [glDeleteProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b269258d5ba902a).

- [`image\gpu\glDeleteProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L27227)

  **Call shape [`glDeleteProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L27227):**

  ```lm2
  image\gpu\sdl\glDeleteProgramPipelines(input_n input_pipelines)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2242) · [glDeleteProgramPipelines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteProgramPipelines.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d9ceb1be88f5276).

- [`image\gpu\glDeleteProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L27238)

  **Call shape [`glDeleteProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L27238):**

  ```lm2
  image\gpu\sdl\glDeleteProgramPipelinesEXT(input_n input_pipelines)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1905) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3647f5667bb2c95).

- [`image\gpu\glDeleteProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L27249)

  **Call shape [`glDeleteProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L27249):**

  ```lm2
  image\gpu\sdl\glDeleteProgramsARB(input_n input_programs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3579) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be3b2280e170ab29).

- [`image\gpu\glDeleteProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L27255)

  **Call shape [`glDeleteProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L27255):**

  ```lm2
  image\gpu\sdl\glDeleteProgramsNV(input_n input_programs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12084) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ee542a0e0abe32e).

- [`image\gpu\glDeleteShader`](../../docs/core_catalog/bindings/image.lm2#L7442)

  **Call shape [`glDeleteShader`](../../docs/core_catalog/bindings/image.lm2#L7442):**

  ```lm2
  image\gpu\sdl\glDeleteShader(input_shader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1051) · [glDeleteShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc86c3c0e8c2c2bf).

- [`image\gpu\glDeleteVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L6718)

  **Call shape [`glDeleteVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L6718):**

  ```lm2
  image\gpu\sdl\glDeleteVertexShaderEXT(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9289)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_10ce6871fcdc197c).

- [`image\gpu\glExtGetProgramBinarySourceQCOM`](../../docs/core_catalog/bindings/image.lm2#L32046)

  **Call shape [`glExtGetProgramBinarySourceQCOM`](../../docs/core_catalog/bindings/image.lm2#L32046):**

  ```lm2
  image\gpu\sdl\glExtGetProgramBinarySourceQCOM(input_program input_shadertype input_source input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3879) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c6f1c1bf8adef34).

- [`image\gpu\glExtIsProgramBinaryQCOM`](../../docs/core_catalog/bindings/image.lm2#L7219)

  **Call shape [`glExtIsProgramBinaryQCOM`](../../docs/core_catalog/bindings/image.lm2#L7219):**

  ```lm2
  image\gpu\sdl\glExtIsProgramBinaryQCOM(input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3878) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acf4bf2647ea0752).

- [`image\gpu\glGetProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L38006)

  **Call shape [`glGetProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L38006):**

  ```lm2
  image\gpu\sdl\glGetProgramBinary(input_program input_bufSize input_length input_binaryFormat input_binary)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2235) · [glGetProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramBinary.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77c21015bf462489).

- [`image\gpu\glGetProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L38023)

  **Call shape [`glGetProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L38023):**

  ```lm2
  image\gpu\sdl\glGetProgramBinaryOES(input_program input_bufSize input_length input_binaryFormat input_binary)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L408) · [glGetProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramBinary.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54721b875ed166cd).

- [`image\gpu\glGetProgramResourceIndex`](../../docs/core_catalog/bindings/image.lm2#L31572)

  **Call shape [`glGetProgramResourceIndex`](../../docs/core_catalog/bindings/image.lm2#L31572):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceIndex(input_program input_programInterface input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2786) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc21477c7e015351).

- [`image\gpu\glGetProgramResourceLocation`](../../docs/core_catalog/bindings/image.lm2#L31552)

  **Call shape [`glGetProgramResourceLocation`](../../docs/core_catalog/bindings/image.lm2#L31552):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceLocation(input_program input_programInterface input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2789) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9666c9e529ce8b7b).

- [`image\gpu\glGetProgramResourceLocationIndex`](../../docs/core_catalog/bindings/image.lm2#L31559)

  **Call shape [`glGetProgramResourceLocationIndex`](../../docs/core_catalog/bindings/image.lm2#L31559):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceLocationIndex(input_program input_programInterface input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2790) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e969a7900eb73df).

- [`image\gpu\glGetProgramResourceLocationIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L31585)

  **Call shape [`glGetProgramResourceLocationIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L31585):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceLocationIndexEXT(input_program input_programInterface input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1136) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_396b29119ad36e78).

- [`image\gpu\glGetProgramResourceName`](../../docs/core_catalog/bindings/image.lm2#L31292)

  **Call shape [`glGetProgramResourceName`](../../docs/core_catalog/bindings/image.lm2#L31292):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceName(input_program input_programInterface input_index input_bufSize input_length input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2787) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a9d9a7fc0a0d127).

- [`image\gpu\glGetProgramResourcefvNV`](../../docs/core_catalog/bindings/image.lm2#L31230)

  **Call shape [`glGetProgramResourcefvNV`](../../docs/core_catalog/bindings/image.lm2#L31230):**

  ```lm2
  image\gpu\sdl\glGetProgramResourcefvNV(input_program input_programInterface input_index input_propCount input_props input_count input_length input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11102) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d202df39c9b47cbb).

- [`image\gpu\glGetProgramResourceiv`](../../docs/core_catalog/bindings/image.lm2#L31254)

  **Call shape [`glGetProgramResourceiv`](../../docs/core_catalog/bindings/image.lm2#L31254):**

  ```lm2
  image\gpu\sdl\glGetProgramResourceiv(input_program input_programInterface input_index input_propCount input_props input_count input_length input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2788) · [glGetProgramResource.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramResource.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb339551ba168236).

- [`image\gpu\glGetShaderSource`](../../docs/core_catalog/bindings/image.lm2#L37973)

  **Call shape [`glGetShaderSource`](../../docs/core_catalog/bindings/image.lm2#L37973):**

  ```lm2
  image\gpu\sdl\glGetShaderSource(input_shader input_bufSize input_length input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1063) · [glGetShaderSource.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShaderSource.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0669c49e2221ba24).

- [`image\gpu\glGetShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L24565)

  **Call shape [`glGetShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L24565):**

  ```lm2
  image\gpu\sdl\glGetShaderSourceARB(input_obj input_maxLength input_length input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4488)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d92de9828b0e0d35).

- [`image\gpu\glGetTranslatedShaderSourceANGLE`](../../docs/core_catalog/bindings/image.lm2#L37988)

  **Call shape [`glGetTranslatedShaderSourceANGLE`](../../docs/core_catalog/bindings/image.lm2#L37988):**

  ```lm2
  image\gpu\sdl\glGetTranslatedShaderSourceANGLE(input_shader input_bufSize input_length input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L932) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_136f1d9a9003aea1).

- [`image\gpu\glMaxShaderCompilerThreadsARB`](../../docs/core_catalog/bindings/image.lm2#L6554)

  **Call shape [`glMaxShaderCompilerThreadsARB`](../../docs/core_catalog/bindings/image.lm2#L6554):**

  ```lm2
  image\gpu\sdl\glMaxShaderCompilerThreadsARB(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4159)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee1cf311061132df).

- [`image\gpu\glMaxShaderCompilerThreadsKHR`](../../docs/core_catalog/bindings/image.lm2#L6559)

  **Call shape [`glMaxShaderCompilerThreadsKHR`](../../docs/core_catalog/bindings/image.lm2#L6559):**

  ```lm2
  image\gpu\sdl\glMaxShaderCompilerThreadsKHR(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5284)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03e60d17ad2ff603).

- [`image\gpu\glProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L31910)

  **Call shape [`glProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L31910):**

  ```lm2
  image\gpu\sdl\glProgramBinary(input_program input_binaryFormat input_binary input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2236) · [glProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramBinary.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_416832616e26228d).

- [`image\gpu\glProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L31894)

  **Call shape [`glProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L31894):**

  ```lm2
  image\gpu\sdl\glProgramBinaryOES(input_program input_binaryFormat input_binary input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L409) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52b8e162153b8fa2).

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

- [`image\gpu\SetGPURenderStateFragmentUniforms`](../../docs/core_catalog/bindings/image.lm2#L42735)

  Set fragment shader uniform variables in a custom GPU render state.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetGPURenderStateFragmentUniforms`](../../docs/core_catalog/bindings/image.lm2#L42735):**

  ```lm2
  image\gpu\sdl\SetGPURenderStateFragmentUniforms(input_state input_slot_index input_data input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_render.h:2976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2976) · [SDL_render.h:2994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2994)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d783f9c6f9e77727).

- [`image\gpu\glActiveProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L7190)

  **Call shape [`glActiveProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L7190):**

  ```lm2
  image\gpu\sdl\glActiveProgramEXT(input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8434) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a904e6fecd285b80).

- [`image\gpu\glActiveShaderProgram`](../../docs/core_catalog/bindings/image.lm2#L7080)

  **Call shape [`glActiveShaderProgram`](../../docs/core_catalog/bindings/image.lm2#L7080):**

  ```lm2
  image\gpu\sdl\glActiveShaderProgram(input_pipeline input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2239) · [glActiveShaderProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glActiveShaderProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc6cf6b64e5532a9).

- [`image\gpu\glActiveShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L7091)

  **Call shape [`glActiveShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L7091):**

  ```lm2
  image\gpu\sdl\glActiveShaderProgramEXT(input_pipeline input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1902) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ad4da0658ed660f).

- [`image\gpu\glAlphaFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L22188)

  **Call shape [`glAlphaFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L22188):**

  ```lm2
  image\gpu\sdl\glAlphaFragmentOp1ATI(input_op input_dst input_dstMod input_arg1 input_arg1Rep input_arg1Mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6514)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e11743b5ecfb576a).

- [`image\gpu\glAlphaFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L22359)

  **Call shape [`glAlphaFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L22359):**

  ```lm2
  image\gpu\sdl\glAlphaFragmentOp2ATI(input_op input_dst input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6515)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11254c8ff8a982fe).

- [`image\gpu\glAlphaFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L22271)

  **Call shape [`glAlphaFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L22271):**

  ```lm2
  image\gpu\sdl\glAlphaFragmentOp3ATI(input_op input_dst input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod input_arg3 input_arg3Rep input_arg3Mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6516)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5116254a9e0ce235).

- [`image\gpu\glAttachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L5418)

  **Call shape [`glAttachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L5418):**

  ```lm2
  image\gpu\sdl\glAttachObjectARB(input_containerObj input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4457)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7b593acfeaabeb6).

- [`image\gpu\glAttachShader`](../../docs/core_catalog/bindings/image.lm2#L7148)

  **Call shape [`glAttachShader`](../../docs/core_catalog/bindings/image.lm2#L7148):**

  ```lm2
  image\gpu\sdl\glAttachShader(input_program input_shader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1045) · [glAttachShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glAttachShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0da02e3401669f3d).

- [`image\gpu\glBeginFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L44143)

  **Call shape [`glBeginFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L44143):**

  ```lm2
  image\gpu\sdl\glBeginFragmentShaderATI()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:6507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6507)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce6997b6a22a7b99).

- [`image\gpu\glBeginVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L44148)

  **Call shape [`glBeginVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L44148):**

  ```lm2
  image\gpu\sdl\glBeginVertexShaderEXT()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:9285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9285)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91677fbe23073eaa).

- [`image\gpu\glBindFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L39910)

  **Call shape [`glBindFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L39910):**

  ```lm2
  image\gpu\sdl\glBindFragDataLocation(input_program input_color input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1541) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_773e14d76797eb28).

- [`image\gpu\glBindFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L39917)

  **Call shape [`glBindFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L39917):**

  ```lm2
  image\gpu\sdl\glBindFragDataLocationEXT(input_program input_color input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7906) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8258b5c4e9019e34).

- [`image\gpu\glBindFragDataLocationIndexed`](../../docs/core_catalog/bindings/image.lm2#L39835)

  **Call shape [`glBindFragDataLocationIndexed`](../../docs/core_catalog/bindings/image.lm2#L39835):**

  ```lm2
  image\gpu\sdl\glBindFragDataLocationIndexed(input_program input_colorNumber input_index input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1868) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c25dc85605b69517).

- [`image\gpu\glBindFragDataLocationIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L39850)

  **Call shape [`glBindFragDataLocationIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L39850):**

  ```lm2
  image\gpu\sdl\glBindFragDataLocationIndexedEXT(input_program input_colorNumber input_index input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1134) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90dc996b8237ca9a).

- [`image\gpu\glBindFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L6703)

  **Call shape [`glBindFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L6703):**

  ```lm2
  image\gpu\sdl\glBindFragmentShaderATI(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6505)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdb6f1190e5e5888).

- [`image\gpu\glBindParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L4038)

  **Call shape [`glBindParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L4038):**

  ```lm2
  image\gpu\sdl\glBindParameterEXT(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9315)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d411dbb2adb1e57).

- [`image\gpu\glBindProgramARB`](../../docs/core_catalog/bindings/image.lm2#L20987)

  **Call shape [`glBindProgramARB`](../../docs/core_catalog/bindings/image.lm2#L20987):**

  ```lm2
  image\gpu\sdl\glBindProgramARB(input_target input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3578) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3960848456fbb665).

- [`image\gpu\glBindProgramNV`](../../docs/core_catalog/bindings/image.lm2#L20837)

  **Call shape [`glBindProgramNV`](../../docs/core_catalog/bindings/image.lm2#L20837):**

  ```lm2
  image\gpu\sdl\glBindProgramNV(input_target input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12083) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9b1b21a7df164bc).

- [`image\gpu\glBindProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L7109)

  **Call shape [`glBindProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L7109):**

  ```lm2
  image\gpu\sdl\glBindProgramPipeline(input_pipeline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2241) · [glBindProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindProgramPipeline.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6825dc77e42cdc8).

- [`image\gpu\glBindProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L7132)

  **Call shape [`glBindProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L7132):**

  ```lm2
  image\gpu\sdl\glBindProgramPipelineEXT(input_pipeline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1903) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3591388159cf0815).

- [`image\gpu\glBindVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L6708)

  **Call shape [`glBindVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L6708):**

  ```lm2
  image\gpu\sdl\glBindVertexShaderEXT(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9287)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ad5913ce74d01a5).

- [`image\gpu\glColorFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L22239)

  **Call shape [`glColorFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L22239):**

  ```lm2
  image\gpu\sdl\glColorFragmentOp1ATI(input_op input_dst input_dstMask input_dstMod input_arg1 input_arg1Rep input_arg1Mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6511)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8eb0a675a1a6569c).

- [`image\gpu\glColorFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L22299)

  **Call shape [`glColorFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L22299):**

  ```lm2
  image\gpu\sdl\glColorFragmentOp2ATI(input_op input_dst input_dstMask input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6512)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0d5057fb82b097ec).

- [`image\gpu\glColorFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L22333)

  **Call shape [`glColorFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L22333):**

  ```lm2
  image\gpu\sdl\glColorFragmentOp3ATI(input_op input_dst input_dstMask input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod input_arg3 input_arg3Rep input_arg3Mod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6513)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e0150dd567f46941).

- [`image\gpu\glDetachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L5407)

  **Call shape [`glDetachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L5407):**

  ```lm2
  image\gpu\sdl\glDetachObjectARB(input_containerObj input_attachedObj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4452)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e97cb098bc8f588).

- [`image\gpu\glDetachShader`](../../docs/core_catalog/bindings/image.lm2#L7154)

  **Call shape [`glDetachShader`](../../docs/core_catalog/bindings/image.lm2#L7154):**

  ```lm2
  image\gpu\sdl\glDetachShader(input_program input_shader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1052) · [glDetachShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDetachShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e84cb4e9c56c60d).

- [`image\gpu\glEndFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L44178)

  **Call shape [`glEndFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L44178):**

  ```lm2
  image\gpu\sdl\glEndFragmentShaderATI()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:6508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6508)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3f9bd13085a89c7).

- [`image\gpu\glEndVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L44203)

  **Call shape [`glEndVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L44203):**

  ```lm2
  image\gpu\sdl\glEndVertexShaderEXT()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:9286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9286)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ede8ccc82356e4a).

- [`image\gpu\glGenVertexShadersEXT`](../../docs/core_catalog/bindings/image.lm2#L7265)

  **Call shape [`glGenVertexShadersEXT`](../../docs/core_catalog/bindings/image.lm2#L7265):**

  ```lm2
  image\gpu\sdl\glGenVertexShadersEXT(input_range)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9288)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d46d1b7e0d57f90f).

- [`image\gpu\glGetActiveSubroutineName`](../../docs/core_catalog/bindings/image.lm2#L31311)

  **Call shape [`glGetActiveSubroutineName`](../../docs/core_catalog/bindings/image.lm2#L31311):**

  ```lm2
  image\gpu\sdl\glGetActiveSubroutineName(input_program input_shadertype input_index input_bufSize input_length input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2084) · [glGetActiveSubroutineName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_63e10693aa4b4ae5).

- [`image\gpu\glGetActiveSubroutineUniformName`](../../docs/core_catalog/bindings/image.lm2#L31321)

  **Call shape [`glGetActiveSubroutineUniformName`](../../docs/core_catalog/bindings/image.lm2#L31321):**

  ```lm2
  image\gpu\sdl\glGetActiveSubroutineUniformName(input_program input_shadertype input_index input_bufSize input_length input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2083) · [glGetActiveSubroutineUniformName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineUniformName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14a8df0dcd5b0dcc).

- [`image\gpu\glGetActiveSubroutineUniformiv`](../../docs/core_catalog/bindings/image.lm2#L31039)

  **Call shape [`glGetActiveSubroutineUniformiv`](../../docs/core_catalog/bindings/image.lm2#L31039):**

  ```lm2
  image\gpu\sdl\glGetActiveSubroutineUniformiv(input_program input_shadertype input_index input_pname input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2082) · [glGetActiveSubroutineUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a27c3f5036ec678).

- [`image\gpu\glGetActiveUniform`](../../docs/core_catalog/bindings/image.lm2#L39514)

  **Call shape [`glGetActiveUniform`](../../docs/core_catalog/bindings/image.lm2#L39514):**

  ```lm2
  image\gpu\sdl\glGetActiveUniform(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1056) · [glGetActiveUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84cfdf313a24ea0a).

- [`image\gpu\glGetActiveUniformARB`](../../docs/core_catalog/bindings/image.lm2#L24614)

  **Call shape [`glGetActiveUniformARB`](../../docs/core_catalog/bindings/image.lm2#L24614):**

  ```lm2
  image\gpu\sdl\glGetActiveUniformARB(input_programObj input_index input_maxLength input_length input_size input_type input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4485)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_704226775f15e6f8).

- [`image\gpu\glGetActiveUniformBlockName`](../../docs/core_catalog/bindings/image.lm2#L39464)

  **Call shape [`glGetActiveUniformBlockName`](../../docs/core_catalog/bindings/image.lm2#L39464):**

  ```lm2
  image\gpu\sdl\glGetActiveUniformBlockName(input_program input_uniformBlockIndex input_bufSize input_length input_uniformBlockName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1675) · [glGetActiveUniformBlockName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformBlockName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2514615f1583564a).

- [`image\gpu\glGetActiveUniformBlockiv`](../../docs/core_catalog/bindings/image.lm2#L38765)

  **Call shape [`glGetActiveUniformBlockiv`](../../docs/core_catalog/bindings/image.lm2#L38765):**

  ```lm2
  image\gpu\sdl\glGetActiveUniformBlockiv(input_program input_uniformBlockIndex input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1674) · [glGetActiveUniformBlock.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformBlock.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_410eeab8b5fcea2a).

- [`image\gpu\glGetActiveUniformName`](../../docs/core_catalog/bindings/image.lm2#L39481)

  **Call shape [`glGetActiveUniformName`](../../docs/core_catalog/bindings/image.lm2#L39481):**

  ```lm2
  image\gpu\sdl\glGetActiveUniformName(input_program input_uniformIndex input_bufSize input_length input_uniformName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1672) · [glGetActiveUniformName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformName.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe330d668235d2b9).

- [`image\gpu\glGetActiveUniformsiv`](../../docs/core_catalog/bindings/image.lm2#L37703)

  **Call shape [`glGetActiveUniformsiv`](../../docs/core_catalog/bindings/image.lm2#L37703):**

  ```lm2
  image\gpu\sdl\glGetActiveUniformsiv(input_program input_uniformCount input_uniformIndices input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1671) · [glGetActiveUniformsiv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformsiv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_263bbe8ea515a1df).

- [`image\gpu\glGetAttachedShaders`](../../docs/core_catalog/bindings/image.lm2#L38039)

  **Call shape [`glGetAttachedShaders`](../../docs/core_catalog/bindings/image.lm2#L38039):**

  ```lm2
  image\gpu\sdl\glGetAttachedShaders(input_program input_maxCount input_count input_shaders)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1057) · [glGetAttachedShaders.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetAttachedShaders.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f268875bcba58ba7).

- [`image\gpu\glLinkProgram`](../../docs/core_catalog/bindings/image.lm2#L7200)

  **Call shape [`glLinkProgram`](../../docs/core_catalog/bindings/image.lm2#L7200):**

  ```lm2
  image\gpu\sdl\glLinkProgram(input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1073) · [glLinkProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glLinkProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6445c3bf464b21ca).

- [`image\gpu\glLinkProgramARB`](../../docs/core_catalog/bindings/image.lm2#L5436)

  **Call shape [`glLinkProgramARB`](../../docs/core_catalog/bindings/image.lm2#L5436):**

  ```lm2
  image\gpu\sdl\glLinkProgramARB(input_programObj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4458)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5eff4fdde1c9a0b5).

- [`image\gpu\glProgramParameteri`](../../docs/core_catalog/bindings/image.lm2#L29723)

  **Call shape [`glProgramParameteri`](../../docs/core_catalog/bindings/image.lm2#L29723):**

  ```lm2
  image\gpu\sdl\glProgramParameteri(input_program input_pname input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2237) · [glProgramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b4b00e5aa9ae3a1).

- [`image\gpu\glProgramParameteriARB`](../../docs/core_catalog/bindings/image.lm2#L29730)

  **Call shape [`glProgramParameteriARB`](../../docs/core_catalog/bindings/image.lm2#L29730):**

  ```lm2
  image\gpu\sdl\glProgramParameteriARB(input_program input_pname input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3651) · [glProgramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67cdb5a8258b8927).

- [`image\gpu\glProgramParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L29737)

  **Call shape [`glProgramParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L29737):**

  ```lm2
  image\gpu\sdl\glProgramParameteriEXT(input_program input_pname input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7826) · [glProgramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03c1d54bba684d53).

- [`image\gpu\glGetAttachedObjectsARB`](../../docs/core_catalog/bindings/image.lm2#L24581)

  **Call shape [`glGetAttachedObjectsARB`](../../docs/core_catalog/bindings/image.lm2#L24581):**

  ```lm2
  image\gpu\sdl\glGetAttachedObjectsARB(input_containerObj input_maxCount input_count input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4483)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aad335ffbb646d69).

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

- [`image\gpu\GetGPUShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L44576)

  Returns the supported shader formats for this GPU context.

  **Result:** a bitflag indicating which shader formats the driver is able to
  consume.

  **Call shape [`SDL_GetGPUShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L44576):**

  ```lm2
  image\gpu\sdl\GetGPUShaderFormats(input_device)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:2477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2477) · [SDL_gpu.h:2486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L2486)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd3479b059b1ee64).

- [`image\gpu\glGetFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L40118)

  **Call shape [`glGetFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L40118):**

  ```lm2
  image\gpu\sdl\glGetFragDataLocation(input_program input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1542) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77b38a24829684fe).

- [`image\gpu\glGetFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L40124)

  **Call shape [`glGetFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L40124):**

  ```lm2
  image\gpu\sdl\glGetFragDataLocationEXT(input_program input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7907) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fdd728aecee358f4).

- [`image\gpu\glGetInvariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L32016)

  **Call shape [`glGetInvariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L32016):**

  ```lm2
  image\gpu\sdl\glGetInvariantBooleanvEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9321)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_226a09223a3e8bb3).

- [`image\gpu\glGetInvariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L32128)

  **Call shape [`glGetInvariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L32128):**

  ```lm2
  image\gpu\sdl\glGetInvariantFloatvEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9323)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efeac21ce570e554).

- [`image\gpu\glGetInvariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L32369)

  **Call shape [`glGetInvariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L32369):**

  ```lm2
  image\gpu\sdl\glGetInvariantIntegervEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9322)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48b39584ff379429).

- [`image\gpu\glGetLocalConstantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L32023)

  **Call shape [`glGetLocalConstantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L32023):**

  ```lm2
  image\gpu\sdl\glGetLocalConstantBooleanvEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9324)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d01ddac1cff0dd6).

- [`image\gpu\glGetLocalConstantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L32135)

  **Call shape [`glGetLocalConstantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L32135):**

  ```lm2
  image\gpu\sdl\glGetLocalConstantFloatvEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9326)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef1574dc7f71ac73).

- [`image\gpu\glGetLocalConstantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L32376)

  **Call shape [`glGetLocalConstantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L32376):**

  ```lm2
  image\gpu\sdl\glGetLocalConstantIntegervEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9325)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93c2fbb5ef4249b9).

- [`image\gpu\glGetNamedProgramLocalParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L31491)

  **Call shape [`glGetNamedProgramLocalParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L31491):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramLocalParameterIivEXT(input_program input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7514) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f9122ae73e3bbdb).

- [`image\gpu\glGetNamedProgramLocalParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L31538)

  **Call shape [`glGetNamedProgramLocalParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L31538):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramLocalParameterIuivEXT(input_program input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7515) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f19933dd6c9ff92).

- [`image\gpu\glGetNamedProgramLocalParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L31459)

  **Call shape [`glGetNamedProgramLocalParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L31459):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramLocalParameterdvEXT(input_program input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7526) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b685bb2f8dbdd0a).

- [`image\gpu\glGetNamedProgramLocalParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L31475)

  **Call shape [`glGetNamedProgramLocalParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L31475):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramLocalParameterfvEXT(input_program input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7527) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_668ce1a2e5424a93).

- [`image\gpu\glGetNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L29473)

  **Call shape [`glGetNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L29473):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramStringEXT(input_program input_target input_pname input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7529) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f18e0ea939c4fa8c).

- [`image\gpu\glGetNamedProgramivEXT`](../../docs/core_catalog/bindings/image.lm2#L29558)

  **Call shape [`glGetNamedProgramivEXT`](../../docs/core_catalog/bindings/image.lm2#L29558):**

  ```lm2
  image\gpu\sdl\glGetNamedProgramivEXT(input_program input_target input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7528) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce56a27f66f65c05).

- [`image\gpu\glGetNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L26460)

  **Call shape [`glGetNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L26460):**

  ```lm2
  image\gpu\sdl\glGetNamedStringARB(input_namelen input_name input_bufSize input_stringlen input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4545)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e23ca92bba4e3bfa).

- [`image\gpu\glGetNamedStringivARB`](../../docs/core_catalog/bindings/image.lm2#L26476)

  **Call shape [`glGetNamedStringivARB`](../../docs/core_catalog/bindings/image.lm2#L26476):**

  ```lm2
  image\gpu\sdl\glGetNamedStringivARB(input_namelen input_name input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4546)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95b178185e45d4f4).

- [`image\gpu\glGetProgramEnvParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L22807)

  **Call shape [`glGetProgramEnvParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L22807):**

  ```lm2
  image\gpu\sdl\glGetProgramEnvParameterIivNV(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10503) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_beee7e30dd6cd4ef).

- [`image\gpu\glGetProgramEnvParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L22882)

  **Call shape [`glGetProgramEnvParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L22882):**

  ```lm2
  image\gpu\sdl\glGetProgramEnvParameterIuivNV(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10504) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b587a461445a74f).

- [`image\gpu\glGetProgramEnvParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L22659)

  **Call shape [`glGetProgramEnvParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L22659):**

  ```lm2
  image\gpu\sdl\glGetProgramEnvParameterdvARB(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3589) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62470fa8503ed403).

- [`image\gpu\glGetProgramEnvParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L22753)

  **Call shape [`glGetProgramEnvParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L22753):**

  ```lm2
  image\gpu\sdl\glGetProgramEnvParameterfvARB(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3590) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c58ca8a2543dc63c).

- [`image\gpu\glGetProgramInfoLog`](../../docs/core_catalog/bindings/image.lm2#L37943)

  **Call shape [`glGetProgramInfoLog`](../../docs/core_catalog/bindings/image.lm2#L37943):**

  ```lm2
  image\gpu\sdl\glGetProgramInfoLog(input_program input_bufSize input_length input_infoLog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1060) · [glGetProgramInfoLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramInfoLog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b191c6fba8d88279).

- [`image\gpu\glGetProgramInterfaceiv`](../../docs/core_catalog/bindings/image.lm2#L29528)

  **Call shape [`glGetProgramInterfaceiv`](../../docs/core_catalog/bindings/image.lm2#L29528):**

  ```lm2
  image\gpu\sdl\glGetProgramInterfaceiv(input_program input_programInterface input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2785) · [glGetProgramInterface.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramInterface.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f30a480afdef903).

- [`image\gpu\glGetProgramLocalParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L22814)

  **Call shape [`glGetProgramLocalParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L22814):**

  ```lm2
  image\gpu\sdl\glGetProgramLocalParameterIivNV(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10501) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd359298ce3981e1).

- [`image\gpu\glGetProgramLocalParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L22889)

  **Call shape [`glGetProgramLocalParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L22889):**

  ```lm2
  image\gpu\sdl\glGetProgramLocalParameterIuivNV(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10502) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77b18fefed169ed2).

- [`image\gpu\glGetProgramLocalParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L22666)

  **Call shape [`glGetProgramLocalParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L22666):**

  ```lm2
  image\gpu\sdl\glGetProgramLocalParameterdvARB(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3591) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b898ca69c7f21aeb).

- [`image\gpu\glGetProgramLocalParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L22760)

  **Call shape [`glGetProgramLocalParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L22760):**

  ```lm2
  image\gpu\sdl\glGetProgramLocalParameterfvARB(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3592) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d5e2a98623e3a6c).

- [`image\gpu\glGetProgramNamedParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L37597)

  **Call shape [`glGetProgramNamedParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L37597):**

  ```lm2
  image\gpu\sdl\glGetProgramNamedParameterdvNV(input_id input_len input_name input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10343) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a543ad9e1fd6252).

- [`image\gpu\glGetProgramNamedParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L37559)

  **Call shape [`glGetProgramNamedParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L37559):**

  ```lm2
  image\gpu\sdl\glGetProgramNamedParameterfvNV(input_id input_len input_name input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10342) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e1a0523a4a2fd4e).

- [`image\gpu\glGetProgramParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L21292)

  **Call shape [`glGetProgramParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L21292):**

  ```lm2
  image\gpu\sdl\glGetProgramParameterdvNV(input_target input_index input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12087)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a5780114c8d5213).

- [`image\gpu\glGetProgramParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L21316)

  **Call shape [`glGetProgramParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L21316):**

  ```lm2
  image\gpu\sdl\glGetProgramParameterfvNV(input_target input_index input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12088)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11a71086024dc15a).

- [`image\gpu\glGetProgramPipelineInfoLog`](../../docs/core_catalog/bindings/image.lm2#L37913)

  **Call shape [`glGetProgramPipelineInfoLog`](../../docs/core_catalog/bindings/image.lm2#L37913):**

  ```lm2
  image\gpu\sdl\glGetProgramPipelineInfoLog(input_pipeline input_bufSize input_length input_infoLog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2297) · [glGetProgramPipelineInfoLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramPipelineInfoLog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_946f580e6f43c619).

- [`image\gpu\glGetProgramPipelineInfoLogEXT`](../../docs/core_catalog/bindings/image.lm2#L37928)

  **Call shape [`glGetProgramPipelineInfoLogEXT`](../../docs/core_catalog/bindings/image.lm2#L37928):**

  ```lm2
  image\gpu\sdl\glGetProgramPipelineInfoLogEXT(input_pipeline input_bufSize input_length input_infoLog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1907) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f130381b85fcbc69).

- [`image\gpu\glGetProgramPipelineiv`](../../docs/core_catalog/bindings/image.lm2#L32483)

  **Call shape [`glGetProgramPipelineiv`](../../docs/core_catalog/bindings/image.lm2#L32483):**

  ```lm2
  image\gpu\sdl\glGetProgramPipelineiv(input_pipeline input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2245) · [glGetProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramPipeline.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_773a79507df2e491).

- [`image\gpu\glGetProgramPipelineivEXT`](../../docs/core_catalog/bindings/image.lm2#L32496)

  **Call shape [`glGetProgramPipelineivEXT`](../../docs/core_catalog/bindings/image.lm2#L32496):**

  ```lm2
  image\gpu\sdl\glGetProgramPipelineivEXT(input_pipeline input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1908) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_988dbe27b9cbf915).

- [`image\gpu\glGetProgramStageiv`](../../docs/core_catalog/bindings/image.lm2#L29543)

  **Call shape [`glGetProgramStageiv`](../../docs/core_catalog/bindings/image.lm2#L29543):**

  ```lm2
  image\gpu\sdl\glGetProgramStageiv(input_program input_shadertype input_pname input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2087) · [glGetProgramStage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramStage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c5e7c5e2e81fafc).

- [`image\gpu\glGetProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L15458)

  **Call shape [`glGetProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L15458):**

  ```lm2
  image\gpu\sdl\glGetProgramStringARB(input_target input_pname input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3594) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f62eebd61a34512f).

- [`image\gpu\glGetProgramStringNV`](../../docs/core_catalog/bindings/image.lm2#L32749)

  **Call shape [`glGetProgramStringNV`](../../docs/core_catalog/bindings/image.lm2#L32749):**

  ```lm2
  image\gpu\sdl\glGetProgramStringNV(input_id input_pname input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12090) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57aaac5ef7d6cceb).

- [`image\gpu\glGetProgramSubroutineParameteruivNV`](../../docs/core_catalog/bindings/image.lm2#L22869)

  **Call shape [`glGetProgramSubroutineParameteruivNV`](../../docs/core_catalog/bindings/image.lm2#L22869):**

  ```lm2
  image\gpu\sdl\glGetProgramSubroutineParameteruivNV(input_target input_index input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10522)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35ccad34b92c5a87).

- [`image\gpu\glGetProgramiv`](../../docs/core_catalog/bindings/image.lm2#L32509)

  **Call shape [`glGetProgramiv`](../../docs/core_catalog/bindings/image.lm2#L32509):**

  ```lm2
  image\gpu\sdl\glGetProgramiv(input_program input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1059) · [glGetProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57e771111e381e16).

- [`image\gpu\glGetProgramivARB`](../../docs/core_catalog/bindings/image.lm2#L16015)

  **Call shape [`glGetProgramivARB`](../../docs/core_catalog/bindings/image.lm2#L16015):**

  ```lm2
  image\gpu\sdl\glGetProgramivARB(input_target input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3593) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bdfafbaf0d148ba).

- [`image\gpu\glGetProgramivNV`](../../docs/core_catalog/bindings/image.lm2#L32322)

  **Call shape [`glGetProgramivNV`](../../docs/core_catalog/bindings/image.lm2#L32322):**

  ```lm2
  image\gpu\sdl\glGetProgramivNV(input_id input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12089) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2cd9aabd64d56922).

- [`image\gpu\glGetShaderInfoLog`](../../docs/core_catalog/bindings/image.lm2#L37958)

  **Call shape [`glGetShaderInfoLog`](../../docs/core_catalog/bindings/image.lm2#L37958):**

  ```lm2
  image\gpu\sdl\glGetShaderInfoLog(input_shader input_bufSize input_length input_infoLog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1062) · [glGetShaderInfoLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShaderInfoLog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04405dc1edcaec2e).

- [`image\gpu\glGetShaderPrecisionFormat`](../../docs/core_catalog/bindings/image.lm2#L16194)

  **Call shape [`glGetShaderPrecisionFormat`](../../docs/core_catalog/bindings/image.lm2#L16194):**

  ```lm2
  image\gpu\sdl\glGetShaderPrecisionFormat(input_shadertype input_precisiontype input_range input_precision)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2232) · [glGetShaderPrecisionFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShaderPrecisionFormat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4204761f7b319695).

- [`image\gpu\glGetShaderiv`](../../docs/core_catalog/bindings/image.lm2#L32595)

  **Call shape [`glGetShaderiv`](../../docs/core_catalog/bindings/image.lm2#L32595):**

  ```lm2
  image\gpu\sdl\glGetShaderiv(input_shader input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1061) · [glGetShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8297a8cc8d393213).

- [`image\gpu\glGetSubroutineIndex`](../../docs/core_catalog/bindings/image.lm2#L31611)

  **Call shape [`glGetSubroutineIndex`](../../docs/core_catalog/bindings/image.lm2#L31611):**

  ```lm2
  image\gpu\sdl\glGetSubroutineIndex(input_program input_shadertype input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2081) · [glGetSubroutineIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSubroutineIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_467235329b68c898).

- [`image\gpu\glGetSubroutineUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L31598)

  **Call shape [`glGetSubroutineUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L31598):**

  ```lm2
  image\gpu\sdl\glGetSubroutineUniformLocation(input_program input_shadertype input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2080) · [glGetSubroutineUniformLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSubroutineUniformLocation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24ef27094f7d03b2).

- [`image\gpu\glGetUniformBlockIndex`](../../docs/core_catalog/bindings/image.lm2#L40169)

  **Call shape [`glGetUniformBlockIndex`](../../docs/core_catalog/bindings/image.lm2#L40169):**

  ```lm2
  image\gpu\sdl\glGetUniformBlockIndex(input_program input_uniformBlockName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1673) · [glGetUniformBlockIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniformBlockIndex.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f6c905e574db42e8).

- [`image\gpu\glGetUniformBufferSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L33490)

  **Call shape [`glGetUniformBufferSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L33490):**

  ```lm2
  image\gpu\sdl\glGetUniformBufferSizeEXT(input_program input_location)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6814) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0de22c7fc6106120).

- [`image\gpu\glGetUniformIndices`](../../docs/core_catalog/bindings/image.lm2#L37163)

  **Call shape [`glGetUniformIndices`](../../docs/core_catalog/bindings/image.lm2#L37163):**

  ```lm2
  image\gpu\sdl\glGetUniformIndices(input_program input_uniformCount input_uniformNames input_uniformIndices)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1670) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_93dbd120558b551b).

- [`image\gpu\glGetUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L40130)

  **Call shape [`glGetUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L40130):**

  ```lm2
  image\gpu\sdl\glGetUniformLocation(input_program input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1064) · [glGetUniformLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniformLocation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d067f25ad65e1e0b).

- [`image\gpu\glGetUniformLocationARB`](../../docs/core_catalog/bindings/image.lm2#L24646)

  **Call shape [`glGetUniformLocationARB`](../../docs/core_catalog/bindings/image.lm2#L24646):**

  ```lm2
  image\gpu\sdl\glGetUniformLocationARB(input_programObj input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a0463ed1a36a772).

- [`image\gpu\glGetUniformOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L33501)

  **Call shape [`glGetUniformOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L33501):**

  ```lm2
  image\gpu\sdl\glGetUniformOffsetEXT(input_program input_location)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6815) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4fee0c665fe04938).

- [`image\gpu\glGetUniformSubroutineuiv`](../../docs/core_catalog/bindings/image.lm2#L18909)

  **Call shape [`glGetUniformSubroutineuiv`](../../docs/core_catalog/bindings/image.lm2#L18909):**

  ```lm2
  image\gpu\sdl\glGetUniformSubroutineuiv(input_shadertype input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2086) · [glGetUniformSubroutine.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniformSubroutine.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5d95af3915140eae).

- [`image\gpu\glGetUniformdv`](../../docs/core_catalog/bindings/image.lm2#L36318)

  **Call shape [`glGetUniformdv`](../../docs/core_catalog/bindings/image.lm2#L36318):**

  ```lm2
  image\gpu\sdl\glGetUniformdv(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2079) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b76c12e70b687dae).

- [`image\gpu\glGetUniformfv`](../../docs/core_catalog/bindings/image.lm2#L36332)

  **Call shape [`glGetUniformfv`](../../docs/core_catalog/bindings/image.lm2#L36332):**

  ```lm2
  image\gpu\sdl\glGetUniformfv(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1065) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9125b4592ae72e57).

- [`image\gpu\glGetUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L24504)

  **Call shape [`glGetUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L24504):**

  ```lm2
  image\gpu\sdl\glGetUniformfvARB(input_programObj input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4486)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cfba1ec5be066f8a).

- [`image\gpu\glGetUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L36360)

  **Call shape [`glGetUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L36360):**

  ```lm2
  image\gpu\sdl\glGetUniformi64vARB(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3746) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8a8ab1822b2b4c6).

- [`image\gpu\glGetUniformi64vNV`](../../docs/core_catalog/bindings/image.lm2#L36374)

  **Call shape [`glGetUniformi64vNV`](../../docs/core_catalog/bindings/image.lm2#L36374):**

  ```lm2
  image\gpu\sdl\glGetUniformi64vNV(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5881) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dda7f9e11a462929).

- [`image\gpu\glGetUniformiv`](../../docs/core_catalog/bindings/image.lm2#L36346)

  **Call shape [`glGetUniformiv`](../../docs/core_catalog/bindings/image.lm2#L36346):**

  ```lm2
  image\gpu\sdl\glGetUniformiv(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1066) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2b27218f62fe739).

- [`image\gpu\glGetUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L24518)

  **Call shape [`glGetUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L24518):**

  ```lm2
  image\gpu\sdl\glGetUniformivARB(input_programObj input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4487)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_15b62312cde93a38).

- [`image\gpu\glGetUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L36409)

  **Call shape [`glGetUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L36409):**

  ```lm2
  image\gpu\sdl\glGetUniformui64vARB(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3747) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ce9c478a51191fe).

- [`image\gpu\glGetUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L36423)

  **Call shape [`glGetUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L36423):**

  ```lm2
  image\gpu\sdl\glGetUniformui64vNV(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5882) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff5f38608a3bce35).

- [`image\gpu\glGetUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L36388)

  **Call shape [`glGetUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L36388):**

  ```lm2
  image\gpu\sdl\glGetUniformuiv(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1540) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce3c0efc2865bc49).

- [`image\gpu\glGetUniformuivEXT`](../../docs/core_catalog/bindings/image.lm2#L36395)

  **Call shape [`glGetUniformuivEXT`](../../docs/core_catalog/bindings/image.lm2#L36395):**

  ```lm2
  image\gpu\sdl\glGetUniformuivEXT(input_program input_location input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7905) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_586ed043481670b6).

- [`image\gpu\glGetVariantArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L32115)

  **Call shape [`glGetVariantArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L32115):**

  ```lm2
  image\gpu\sdl\glGetVariantArrayObjectfvATI(input_id input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6644)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c0edff0efbdd98b).

- [`image\gpu\glGetVariantArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L32343)

  **Call shape [`glGetVariantArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L32343):**

  ```lm2
  image\gpu\sdl\glGetVariantArrayObjectivATI(input_id input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6645)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01ff70fe4d94e938).

- [`image\gpu\glGetVariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L32030)

  **Call shape [`glGetVariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L32030):**

  ```lm2
  image\gpu\sdl\glGetVariantBooleanvEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9317)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a8b20ea0cb6c26b).

- [`image\gpu\glGetVariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L32142)

  **Call shape [`glGetVariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L32142):**

  ```lm2
  image\gpu\sdl\glGetVariantFloatvEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9319)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24a80439e1d10a47).

- [`image\gpu\glGetVariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L32383)

  **Call shape [`glGetVariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L32383):**

  ```lm2
  image\gpu\sdl\glGetVariantIntegervEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9318)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e89b4fe40ad6984).

- [`image\gpu\glGetVariantPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L32984)

  **Call shape [`glGetVariantPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L32984):**

  ```lm2
  image\gpu\sdl\glGetVariantPointervEXT(input_id input_value input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9320)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_60794051731210a7).

- [`image\gpu\glGetnUniformdv`](../../docs/core_catalog/bindings/image.lm2#L35805)

  **Call shape [`glGetnUniformdv`](../../docs/core_catalog/bindings/image.lm2#L35805):**

  ```lm2
  image\gpu\sdl\glGetnUniformdv(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3121) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53b9ff2a4b89acf5).

- [`image\gpu\glGetnUniformdvARB`](../../docs/core_catalog/bindings/image.lm2#L35813)

  **Call shape [`glGetnUniformdvARB`](../../docs/core_catalog/bindings/image.lm2#L35813):**

  ```lm2
  image\gpu\sdl\glGetnUniformdvARB(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4266) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f91128b9989aa1a8).

- [`image\gpu\glGetnUniformfv`](../../docs/core_catalog/bindings/image.lm2#L35829)

  **Call shape [`glGetnUniformfv`](../../docs/core_catalog/bindings/image.lm2#L35829):**

  ```lm2
  image\gpu\sdl\glGetnUniformfv(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3122) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_809dad2a0fe6a77d).

- [`image\gpu\glGetnUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L35837)

  **Call shape [`glGetnUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L35837):**

  ```lm2
  image\gpu\sdl\glGetnUniformfvARB(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4263) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a40b6072469cc887).

- [`image\gpu\glGetnUniformfvEXT`](../../docs/core_catalog/bindings/image.lm2#L35852)

  **Call shape [`glGetnUniformfvEXT`](../../docs/core_catalog/bindings/image.lm2#L35852):**

  ```lm2
  image\gpu\sdl\glGetnUniformfvEXT(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1778) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ea54e4d00940614).

- [`image\gpu\glGetnUniformfvKHR`](../../docs/core_catalog/bindings/image.lm2#L35860)

  **Call shape [`glGetnUniformfvKHR`](../../docs/core_catalog/bindings/image.lm2#L35860):**

  ```lm2
  image\gpu\sdl\glGetnUniformfvKHR(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L175) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6b76f16c80e0818).

- [`image\gpu\glGetnUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L35923)

  **Call shape [`glGetnUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L35923):**

  ```lm2
  image\gpu\sdl\glGetnUniformi64vARB(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3748) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a68d2ee4e6f2cb4).

- [`image\gpu\glGetnUniformiv`](../../docs/core_catalog/bindings/image.lm2#L35876)

  **Call shape [`glGetnUniformiv`](../../docs/core_catalog/bindings/image.lm2#L35876):**

  ```lm2
  image\gpu\sdl\glGetnUniformiv(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3123) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f05d2b92e2dcc7b).

- [`image\gpu\glGetnUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L35884)

  **Call shape [`glGetnUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L35884):**

  ```lm2
  image\gpu\sdl\glGetnUniformivARB(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4264) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41830985cf34d8d0).

- [`image\gpu\glGetnUniformivEXT`](../../docs/core_catalog/bindings/image.lm2#L35899)

  **Call shape [`glGetnUniformivEXT`](../../docs/core_catalog/bindings/image.lm2#L35899):**

  ```lm2
  image\gpu\sdl\glGetnUniformivEXT(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1779) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c58875c17c7a20b2).

- [`image\gpu\glGetnUniformivKHR`](../../docs/core_catalog/bindings/image.lm2#L35907)

  **Call shape [`glGetnUniformivKHR`](../../docs/core_catalog/bindings/image.lm2#L35907):**

  ```lm2
  image\gpu\sdl\glGetnUniformivKHR(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L176) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8affaf553839bf7c).

- [`image\gpu\glGetnUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L35978)

  **Call shape [`glGetnUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L35978):**

  ```lm2
  image\gpu\sdl\glGetnUniformui64vARB(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3749) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7b0d1af469941ac).

- [`image\gpu\glGetnUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L35939)

  **Call shape [`glGetnUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L35939):**

  ```lm2
  image\gpu\sdl\glGetnUniformuiv(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3124) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6de17fb7787c8914).

- [`image\gpu\glGetnUniformuivARB`](../../docs/core_catalog/bindings/image.lm2#L35947)

  **Call shape [`glGetnUniformuivARB`](../../docs/core_catalog/bindings/image.lm2#L35947):**

  ```lm2
  image\gpu\sdl\glGetnUniformuivARB(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4265) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2c193529904a024).

- [`image\gpu\glGetnUniformuivKHR`](../../docs/core_catalog/bindings/image.lm2#L35962)

  **Call shape [`glGetnUniformuivKHR`](../../docs/core_catalog/bindings/image.lm2#L35962):**

  ```lm2
  image\gpu\sdl\glGetnUniformuivKHR(input_program input_location input_bufSize input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L177) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61093158888a6f22).

- [`image\gpu\glIsNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L26420)

  **Call shape [`glIsNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L26420):**

  ```lm2
  image\gpu\sdl\glIsNamedStringARB(input_namelen input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4544)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8dd5521098fd4234).

- [`image\gpu\glIsProgram`](../../docs/core_catalog/bindings/image.lm2#L7176)

  **Call shape [`glIsProgram`](../../docs/core_catalog/bindings/image.lm2#L7176):**

  ```lm2
  image\gpu\sdl\glIsProgram(input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1071) · [glIsProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb235b0160e97adb).

- [`image\gpu\glIsProgramARB`](../../docs/core_catalog/bindings/image.lm2#L7181)

  **Call shape [`glIsProgramARB`](../../docs/core_catalog/bindings/image.lm2#L7181):**

  ```lm2
  image\gpu\sdl\glIsProgramARB(input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3595) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_932facf509930c4c).

- [`image\gpu\glIsProgramNV`](../../docs/core_catalog/bindings/image.lm2#L6664)

  **Call shape [`glIsProgramNV`](../../docs/core_catalog/bindings/image.lm2#L6664):**

  ```lm2
  image\gpu\sdl\glIsProgramNV(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12096) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecc86de5ebbe7b70).

- [`image\gpu\glIsProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L7100)

  **Call shape [`glIsProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L7100):**

  ```lm2
  image\gpu\sdl\glIsProgramPipeline(input_pipeline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2244) · [glIsProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsProgramPipeline.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce2e1b5d8035b79d).

- [`image\gpu\glIsProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L7123)

  **Call shape [`glIsProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L7123):**

  ```lm2
  image\gpu\sdl\glIsProgramPipelineEXT(input_pipeline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1909) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f649dd34d4c4816).

- [`image\gpu\glIsShader`](../../docs/core_catalog/bindings/image.lm2#L7428)

  **Call shape [`glIsShader`](../../docs/core_catalog/bindings/image.lm2#L7428):**

  ```lm2
  image\gpu\sdl\glIsShader(input_shader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1072) · [glIsShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsShader.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_783bb6dfb19841b8).

- [`image\gpu\glIsVariantEnabledEXT`](../../docs/core_catalog/bindings/image.lm2#L28795)

  **Call shape [`glIsVariantEnabledEXT`](../../docs/core_catalog/bindings/image.lm2#L28795):**

  ```lm2
  image\gpu\sdl\glIsVariantEnabledEXT(input_id input_cap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9316)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f0e2918a6c6cbf9).

<a id="family-shaders-uniform"></a>
### Scalar and vector uniforms

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `count`, `value` | Value array and scalar/vector record count: one Uniform3*v record contains three components. In UniformSubroutinesuiv, count is the number of subroutine indices. |
| `program`, `location` | Program and uniform location. Variants without program modify the current program. |
| `v0`, `v1`, `v2`, `x`, `y`, `z` | Individual scalar/vector components. |
| `command_buffer`, `slot_index`, `data`, `length` | Command buffer, uniform-block slot and supplied data block. length bounds copied data in bytes. |

- [`image\gpu\PushGPUComputeUniformData`](../../docs/core_catalog/bindings/image.lm2#L41721)

  Pushes data to a uniform slot on the command buffer.

  **Call shape [`SDL_PushGPUComputeUniformData`](../../docs/core_catalog/bindings/image.lm2#L41721):**

  ```lm2
  image\gpu\sdl\PushGPUComputeUniformData(input_command_buffer input_slot_index input_data input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:3227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3227) · [SDL_gpu.h:3243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3243)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1e624b211df726f).

- [`image\gpu\PushGPUFragmentUniformData`](../../docs/core_catalog/bindings/image.lm2#L41730)

  Pushes data to a fragment uniform slot on the command buffer.

  **Call shape [`SDL_PushGPUFragmentUniformData`](../../docs/core_catalog/bindings/image.lm2#L41730):**

  ```lm2
  image\gpu\sdl\PushGPUFragmentUniformData(input_command_buffer input_slot_index input_data input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:3205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3205) · [SDL_gpu.h:3221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3221)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_652aa8cd0f11791e).

- [`image\gpu\PushGPUVertexUniformData`](../../docs/core_catalog/bindings/image.lm2#L41739)

  Pushes data to a vertex uniform slot on the command buffer.

  **Call shape [`SDL_PushGPUVertexUniformData`](../../docs/core_catalog/bindings/image.lm2#L41739):**

  ```lm2
  image\gpu\sdl\PushGPUVertexUniformData(input_command_buffer input_slot_index input_data input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.c:1690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/gpu/SDL_gpu.c#L1690) · [SDL_gpu.h:3180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3180)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5006904278b430d1).

- [`image\gpu\glProgramUniform1d`](../../docs/core_catalog/bindings/image.lm2#L33637)

  **Call shape [`glProgramUniform1d`](../../docs/core_catalog/bindings/image.lm2#L33637):**

  ```lm2
  image\gpu\sdl\glProgramUniform1d(input_program input_location input_v0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2250) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_161129a95ed29ead).

- [`image\gpu\glProgramUniform1dEXT`](../../docs/core_catalog/bindings/image.lm2#L33650)

  **Call shape [`glProgramUniform1dEXT`](../../docs/core_catalog/bindings/image.lm2#L33650):**

  ```lm2
  image\gpu\sdl\glProgramUniform1dEXT(input_program input_location input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7578) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4621a6a73f18e9a3).

- [`image\gpu\glProgramUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L35383)

  **Call shape [`glProgramUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L35383):**

  ```lm2
  image\gpu\sdl\glProgramUniform1dv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2251) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d428cfe378717ca9).

- [`image\gpu\glProgramUniform1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35391)

  **Call shape [`glProgramUniform1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35391):**

  ```lm2
  image\gpu\sdl\glProgramUniform1dvEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7582) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9ad02fec35d48b7).

- [`image\gpu\glProgramUniform1f`](../../docs/core_catalog/bindings/image.lm2#L34072)

  **Call shape [`glProgramUniform1f`](../../docs/core_catalog/bindings/image.lm2#L34072):**

  ```lm2
  image\gpu\sdl\glProgramUniform1f(input_program input_location input_v0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2248) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aef45e8958c49529).

- [`image\gpu\glProgramUniform1fEXT`](../../docs/core_catalog/bindings/image.lm2#L34079)

  **Call shape [`glProgramUniform1fEXT`](../../docs/core_catalog/bindings/image.lm2#L34079):**

  ```lm2
  image\gpu\sdl\glProgramUniform1fEXT(input_program input_location input_v0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7464) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_559876ba1d6fdf56).

- [`image\gpu\glProgramUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L35455)

  **Call shape [`glProgramUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L35455):**

  ```lm2
  image\gpu\sdl\glProgramUniform1fv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2249) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3047b540f51c79b).

- [`image\gpu\glProgramUniform1fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35463)

  **Call shape [`glProgramUniform1fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35463):**

  ```lm2
  image\gpu\sdl\glProgramUniform1fvEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7472) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8b547fb0bcf805b).

- [`image\gpu\glProgramUniform1i`](../../docs/core_catalog/bindings/image.lm2#L34194)

  **Call shape [`glProgramUniform1i`](../../docs/core_catalog/bindings/image.lm2#L34194):**

  ```lm2
  image\gpu\sdl\glProgramUniform1i(input_program input_location input_v0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2246) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_106735ecd7becac3).

- [`image\gpu\glProgramUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L34215)

  **Call shape [`glProgramUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L34215):**

  ```lm2
  image\gpu\sdl\glProgramUniform1i64ARB(input_program input_location input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3750) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ef473e383a44c44).

- [`image\gpu\glProgramUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L34229)

  **Call shape [`glProgramUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L34229):**

  ```lm2
  image\gpu\sdl\glProgramUniform1i64NV(input_program input_location input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5883) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_545cc73ce17e7a85).

- [`image\gpu\glProgramUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L35527)

  **Call shape [`glProgramUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L35527):**

  ```lm2
  image\gpu\sdl\glProgramUniform1i64vARB(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3754) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b65d228e9d7c1639).

- [`image\gpu\glProgramUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L35343)

  **Call shape [`glProgramUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L35343):**

  ```lm2
  image\gpu\sdl\glProgramUniform1i64vNV(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5887) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fef29b2b44d7ef76).

- [`image\gpu\glProgramUniform1iEXT`](../../docs/core_catalog/bindings/image.lm2#L34201)

  **Call shape [`glProgramUniform1iEXT`](../../docs/core_catalog/bindings/image.lm2#L34201):**

  ```lm2
  image\gpu\sdl\glProgramUniform1iEXT(input_program input_location input_v0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7468) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_975bb624c6f52769).

- [`image\gpu\glProgramUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L35567)

  **Call shape [`glProgramUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L35567):**

  ```lm2
  image\gpu\sdl\glProgramUniform1iv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2247) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40f0c23e472a9265).

- [`image\gpu\glProgramUniform1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L35575)

  **Call shape [`glProgramUniform1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L35575):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ivEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7476) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06c2f1b4f7b57de2).

- [`image\gpu\glProgramUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L36018)

  **Call shape [`glProgramUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L36018):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ui(input_program input_location input_v0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2252) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31ef886f0221a143).

- [`image\gpu\glProgramUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L36072)

  **Call shape [`glProgramUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L36072):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ui64ARB(input_program input_location input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3758) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9cbb7aaf4054da8).

- [`image\gpu\glProgramUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L36099)

  **Call shape [`glProgramUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L36099):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ui64NV(input_program input_location input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5891) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff0ff1fb2b9d18ae).

- [`image\gpu\glProgramUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L35639)

  **Call shape [`glProgramUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L35639):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ui64vARB(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3762) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e51d3248d857410).

- [`image\gpu\glProgramUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L35295)

  **Call shape [`glProgramUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L35295):**

  ```lm2
  image\gpu\sdl\glProgramUniform1ui64vNV(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5895) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdeea000112f7ecf).

- [`image\gpu\glProgramUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L36025)

  **Call shape [`glProgramUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L36025):**

  ```lm2
  image\gpu\sdl\glProgramUniform1uiEXT(input_program input_location input_v0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7499) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_151a7be0cc47e88a).

- [`image\gpu\glProgramUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L35717)

  **Call shape [`glProgramUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L35717):**

  ```lm2
  image\gpu\sdl\glProgramUniform1uiv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2253) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_323247786c460be8).

- [`image\gpu\glProgramUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L35725)

  **Call shape [`glProgramUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L35725):**

  ```lm2
  image\gpu\sdl\glProgramUniform1uivEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7503) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_596ae983df6d45aa).

- [`image\gpu\glProgramUniform2d`](../../docs/core_catalog/bindings/image.lm2#L33666)

  **Call shape [`glProgramUniform2d`](../../docs/core_catalog/bindings/image.lm2#L33666):**

  ```lm2
  image\gpu\sdl\glProgramUniform2d(input_program input_location input_v0 input_v1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2258) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2dc01b0352a7862c).

- [`image\gpu\glProgramUniform2dEXT`](../../docs/core_catalog/bindings/image.lm2#L33681)

  **Call shape [`glProgramUniform2dEXT`](../../docs/core_catalog/bindings/image.lm2#L33681):**

  ```lm2
  image\gpu\sdl\glProgramUniform2dEXT(input_program input_location input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7579) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5dae98e17797c4a).

- [`image\gpu\glProgramUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L35399)

  **Call shape [`glProgramUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L35399):**

  ```lm2
  image\gpu\sdl\glProgramUniform2dv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2259) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bfdad5bab38d6e8b).

- [`image\gpu\glProgramUniform2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35407)

  **Call shape [`glProgramUniform2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35407):**

  ```lm2
  image\gpu\sdl\glProgramUniform2dvEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7583) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf1766d71ff87b6f).

- [`image\gpu\glProgramUniform2f`](../../docs/core_catalog/bindings/image.lm2#L34095)

  **Call shape [`glProgramUniform2f`](../../docs/core_catalog/bindings/image.lm2#L34095):**

  ```lm2
  image\gpu\sdl\glProgramUniform2f(input_program input_location input_v0 input_v1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2256) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27b6ec742b9fce21).

- [`image\gpu\glProgramUniform2fEXT`](../../docs/core_catalog/bindings/image.lm2#L34103)

  **Call shape [`glProgramUniform2fEXT`](../../docs/core_catalog/bindings/image.lm2#L34103):**

  ```lm2
  image\gpu\sdl\glProgramUniform2fEXT(input_program input_location input_v0 input_v1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7465) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a09a78a84fcb02d8).

- [`image\gpu\glProgramUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L35471)

  **Call shape [`glProgramUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L35471):**

  ```lm2
  image\gpu\sdl\glProgramUniform2fv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2257) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86513caf7368bc25).

- [`image\gpu\glProgramUniform2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35479)

  **Call shape [`glProgramUniform2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35479):**

  ```lm2
  image\gpu\sdl\glProgramUniform2fvEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7473) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7166c875e943d8b).

- [`image\gpu\glProgramUniform2i`](../../docs/core_catalog/bindings/image.lm2#L34376)

  **Call shape [`glProgramUniform2i`](../../docs/core_catalog/bindings/image.lm2#L34376):**

  ```lm2
  image\gpu\sdl\glProgramUniform2i(input_program input_location input_v0 input_v1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2254) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3bd0d4f1aa8dee9).

- [`image\gpu\glProgramUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L34299)

  **Call shape [`glProgramUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L34299):**

  ```lm2
  image\gpu\sdl\glProgramUniform2i64ARB(input_program input_location input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3751) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe856768b0a2e24b).

- [`image\gpu\glProgramUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L34245)

  **Call shape [`glProgramUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L34245):**

  ```lm2
  image\gpu\sdl\glProgramUniform2i64NV(input_program input_location input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5884) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36e6e9a281238e0c).

- [`image\gpu\glProgramUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L35535)

  **Call shape [`glProgramUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L35535):**

  ```lm2
  image\gpu\sdl\glProgramUniform2i64vARB(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3755) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b52f62622fc922d).

- [`image\gpu\glProgramUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L35351)

  **Call shape [`glProgramUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L35351):**

  ```lm2
  image\gpu\sdl\glProgramUniform2i64vNV(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5888) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d53cacd7976ecfb6).

- [`image\gpu\glProgramUniform2iEXT`](../../docs/core_catalog/bindings/image.lm2#L34384)

  **Call shape [`glProgramUniform2iEXT`](../../docs/core_catalog/bindings/image.lm2#L34384):**

  ```lm2
  image\gpu\sdl\glProgramUniform2iEXT(input_program input_location input_v0 input_v1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7469) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a7a0f0ea19e155c).

- [`image\gpu\glProgramUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L35583)

  **Call shape [`glProgramUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L35583):**

  ```lm2
  image\gpu\sdl\glProgramUniform2iv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2255) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25ec948967e59c69).

- [`image\gpu\glProgramUniform2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L35591)

  **Call shape [`glProgramUniform2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L35591):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ivEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7477) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b161fe0d22577ee).

- [`image\gpu\glProgramUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L36239)

  **Call shape [`glProgramUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L36239):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ui(input_program input_location input_v0 input_v1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2260) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a2bb5387d08db7d).

- [`image\gpu\glProgramUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L36169)

  **Call shape [`glProgramUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L36169):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ui64ARB(input_program input_location input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3759) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f9635b6314d43c7).

- [`image\gpu\glProgramUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L36115)

  **Call shape [`glProgramUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L36115):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ui64NV(input_program input_location input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5892) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9881cea41b339eba).

- [`image\gpu\glProgramUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L35647)

  **Call shape [`glProgramUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L35647):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ui64vARB(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3763) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2107950851c17807).

- [`image\gpu\glProgramUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L35303)

  **Call shape [`glProgramUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L35303):**

  ```lm2
  image\gpu\sdl\glProgramUniform2ui64vNV(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5896) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c7b586fb99ec7fa).

- [`image\gpu\glProgramUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L36247)

  **Call shape [`glProgramUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L36247):**

  ```lm2
  image\gpu\sdl\glProgramUniform2uiEXT(input_program input_location input_v0 input_v1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7500) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4dd195b9ff3dfeb).

- [`image\gpu\glProgramUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L35733)

  **Call shape [`glProgramUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L35733):**

  ```lm2
  image\gpu\sdl\glProgramUniform2uiv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2261) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6baca001c4e143aa).

- [`image\gpu\glProgramUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L35741)

  **Call shape [`glProgramUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L35741):**

  ```lm2
  image\gpu\sdl\glProgramUniform2uivEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7504) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_caf36ec29046e702).

- [`image\gpu\glProgramUniform3d`](../../docs/core_catalog/bindings/image.lm2#L33699)

  **Call shape [`glProgramUniform3d`](../../docs/core_catalog/bindings/image.lm2#L33699):**

  ```lm2
  image\gpu\sdl\glProgramUniform3d(input_program input_location input_v0 input_v1 input_v2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2266) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b4d8a20dcb7cf87).

- [`image\gpu\glProgramUniform3dEXT`](../../docs/core_catalog/bindings/image.lm2#L33716)

  **Call shape [`glProgramUniform3dEXT`](../../docs/core_catalog/bindings/image.lm2#L33716):**

  ```lm2
  image\gpu\sdl\glProgramUniform3dEXT(input_program input_location input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7580) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed667466a92dc03b).

- [`image\gpu\glProgramUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L35415)

  **Call shape [`glProgramUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L35415):**

  ```lm2
  image\gpu\sdl\glProgramUniform3dv(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2267) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32dc9d191acb7cc5).

- [`image\gpu\glProgramUniform3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35423)

  **Call shape [`glProgramUniform3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35423):**

  ```lm2
  image\gpu\sdl\glProgramUniform3dvEXT(input_program input_location input_count input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7584) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_876d9665d0026492).

<a id="family-shaders-program-storage"></a>
### Program loading and residency

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `shaders`, `program`, `programs`, `pipelines` | Shader, linked program or pipeline. Attach/Detach takes a program and shader; Use selects the program for subsequent commands. |
| `target`, `format`, `string`, `len`, `stringlen` | Program category/format and source text or bytes with length. |
| `n`, `numPrograms`, `maxPrograms`, `numShaders`, `maxShaders`, `residences` | Object count/list capacity and output GPU-residency flags. |
| `id`, `name`, `namelen`, `location`, `type`, `params`, `range`, `coeffs`, `components`, `genMode` | Parameter ID/name, result location and program value-generation parameters. |

- [`image\gpu\glAreProgramsResidentNV`](../../docs/core_catalog/bindings/image.lm2#L27497)

  **Call shape [`glAreProgramsResidentNV`](../../docs/core_catalog/bindings/image.lm2#L27497):**

  ```lm2
  image\gpu\sdl\glAreProgramsResidentNV(input_n input_programs input_residences)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12082) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d91fe17d0a62a88).

- [`image\gpu\glExecuteProgramNV`](../../docs/core_catalog/bindings/image.lm2#L22472)

  **Call shape [`glExecuteProgramNV`](../../docs/core_catalog/bindings/image.lm2#L22472):**

  ```lm2
  image\gpu\sdl\glExecuteProgramNV(input_target input_id input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12085)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b79f01c345a5b859).

- [`image\gpu\glExtGetProgramsQCOM`](../../docs/core_catalog/bindings/image.lm2#L41666)

  **Call shape [`glExtGetProgramsQCOM`](../../docs/core_catalog/bindings/image.lm2#L41666):**

  ```lm2
  image\gpu\sdl\glExtGetProgramsQCOM(input_programs input_maxPrograms input_numPrograms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3877) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f963e823e97e76fd).

- [`image\gpu\glExtGetShadersQCOM`](../../docs/core_catalog/bindings/image.lm2#L41692)

  **Call shape [`glExtGetShadersQCOM`](../../docs/core_catalog/bindings/image.lm2#L41692):**

  ```lm2
  image\gpu\sdl\glExtGetShadersQCOM(input_shaders input_maxShaders input_numShaders)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3876) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a97bdb7d3bb0d2f8).

- [`image\gpu\glGenFragmentShadersATI`](../../docs/core_catalog/bindings/image.lm2#L7260)

  **Call shape [`glGenFragmentShadersATI`](../../docs/core_catalog/bindings/image.lm2#L7260):**

  ```lm2
  image\gpu\sdl\glGenFragmentShadersATI(input_range)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6504)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53368d25c890b4db).

- [`image\gpu\glGenProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L27883)

  **Call shape [`glGenProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L27883):**

  ```lm2
  image\gpu\sdl\glGenProgramPipelines(input_n input_pipelines)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2243) · [glGenProgramPipelines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenProgramPipelines.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be64c3cd8df1fb8a).

- [`image\gpu\glGenProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L27894)

  **Call shape [`glGenProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L27894):**

  ```lm2
  image\gpu\sdl\glGenProgramPipelinesEXT(input_n input_pipelines)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1906) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e430ba7d99bdf04).

- [`image\gpu\glGenProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L27905)

  **Call shape [`glGenProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L27905):**

  ```lm2
  image\gpu\sdl\glGenProgramsARB(input_n input_programs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3580) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bad287c93cfb715d).

- [`image\gpu\glGenProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L27911)

  **Call shape [`glGenProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L27911):**

  ```lm2
  image\gpu\sdl\glGenProgramsNV(input_n input_programs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12086) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7873378d67653e52).

- [`image\gpu\glLoadProgramNV`](../../docs/core_catalog/bindings/image.lm2#L21681)

  **Call shape [`glLoadProgramNV`](../../docs/core_catalog/bindings/image.lm2#L21681):**

  ```lm2
  image\gpu\sdl\glLoadProgramNV(input_target input_id input_len input_program)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12097)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d89ad7f4149e41d).

- [`image\gpu\glNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L29295)

  **Call shape [`glNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L29295):**

  ```lm2
  image\gpu\sdl\glNamedProgramStringEXT(input_program input_target input_format input_len input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7521) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1cb7ac8d223c84b).

- [`image\gpu\glNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L18779)

  **Call shape [`glNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L18779):**

  ```lm2
  image\gpu\sdl\glNamedStringARB(input_type input_namelen input_name input_stringlen input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4541)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a22a00d5c5b1add1).

- [`image\gpu\glProgramPathFragmentInputGenNV`](../../docs/core_catalog/bindings/image.lm2#L33916)

  **Call shape [`glProgramPathFragmentInputGenNV`](../../docs/core_catalog/bindings/image.lm2#L33916):**

  ```lm2
  image\gpu\sdl\glProgramPathFragmentInputGenNV(input_program input_location input_genMode input_components input_coeffs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11101) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_621e145ebfc1f4ca).

- [`image\gpu\glProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L14335)

  **Call shape [`glProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L14335):**

  ```lm2
  image\gpu\sdl\glProgramStringARB(input_target input_format input_len input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3577) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91d1fd240531dc5a).

<a id="family-shaders-program-params"></a>
### Extension-program parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `program`, `target`, `id`, `index`, `bindingIndex`, `wordIndex` | Program, parameter category/index, binding index or parameter-word index. |
| `x`, `y`, `z`, `w`, `v`, `params`, `count` | Value components or parameter array and record count. |
| `name`, `len` | Parameter name and name length. |

- [`image\gpu\glNamedProgramLocalParameter4dEXT`](../../docs/core_catalog/bindings/image.lm2#L30946)

  **Call shape [`glNamedProgramLocalParameter4dEXT`](../../docs/core_catalog/bindings/image.lm2#L30946):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameter4dEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7522) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82cf280ab781ab92).

- [`image\gpu\glNamedProgramLocalParameter4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L31379)

  **Call shape [`glNamedProgramLocalParameter4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L31379):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameter4dvEXT(input_program input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7523) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80b9e2e883591859).

- [`image\gpu\glNamedProgramLocalParameter4fEXT`](../../docs/core_catalog/bindings/image.lm2#L31061)

  **Call shape [`glNamedProgramLocalParameter4fEXT`](../../docs/core_catalog/bindings/image.lm2#L31061):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameter4fEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7524) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c86219a99c0ab255).

- [`image\gpu\glNamedProgramLocalParameter4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L31395)

  **Call shape [`glNamedProgramLocalParameter4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L31395):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameter4fvEXT(input_program input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7525) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7d779f1c79e27a6).

- [`image\gpu\glNamedProgramLocalParameterI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L31152)

  **Call shape [`glNamedProgramLocalParameterI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L31152):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameterI4iEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7508) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ddbfab5a941bf28b).

- [`image\gpu\glNamedProgramLocalParameterI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L31411)

  **Call shape [`glNamedProgramLocalParameterI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L31411):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameterI4ivEXT(input_program input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7509) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afe5d8a1a37cce45).

- [`image\gpu\glNamedProgramLocalParameterI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L31363)

  **Call shape [`glNamedProgramLocalParameterI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L31363):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameterI4uiEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7511) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_964313e146acefb7).

- [`image\gpu\glNamedProgramLocalParameterI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L31427)

  **Call shape [`glNamedProgramLocalParameterI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L31427):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameterI4uivEXT(input_program input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7512) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68752215fceec87f).

- [`image\gpu\glNamedProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L31188)

  **Call shape [`glNamedProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L31188):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParameters4fvEXT(input_program input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7507) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_742bfc8c5759747e).

- [`image\gpu\glNamedProgramLocalParametersI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L31272)

  **Call shape [`glNamedProgramLocalParametersI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L31272):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParametersI4ivEXT(input_program input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7510) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ceacad5ef20b2bb).

- [`image\gpu\glNamedProgramLocalParametersI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L31206)

  **Call shape [`glNamedProgramLocalParametersI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L31206):**

  ```lm2
  image\gpu\sdl\glNamedProgramLocalParametersI4uivEXT(input_program input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7513) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b7b39c42bbdf92d).

- [`image\gpu\glProgramBufferParametersIivNV`](../../docs/core_catalog/bindings/image.lm2#L22098)

  **Call shape [`glProgramBufferParametersIivNV`](../../docs/core_catalog/bindings/image.lm2#L22098):**

  ```lm2
  image\gpu\sdl\glProgramBufferParametersIivNV(input_target input_bindingIndex input_wordIndex input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10807) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c82cd64d4530712b).

- [`image\gpu\glProgramBufferParametersIuivNV`](../../docs/core_catalog/bindings/image.lm2#L22116)

  **Call shape [`glProgramBufferParametersIuivNV`](../../docs/core_catalog/bindings/image.lm2#L22116):**

  ```lm2
  image\gpu\sdl\glProgramBufferParametersIuivNV(input_target input_bindingIndex input_wordIndex input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10808) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1075d4478d1bc32).

- [`image\gpu\glProgramBufferParametersfvNV`](../../docs/core_catalog/bindings/image.lm2#L22134)

  **Call shape [`glProgramBufferParametersfvNV`](../../docs/core_catalog/bindings/image.lm2#L22134):**

  ```lm2
  image\gpu\sdl\glProgramBufferParametersfvNV(input_target input_bindingIndex input_wordIndex input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10806) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dbbd225a8658d4b).

- [`image\gpu\glProgramEnvParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L21155)

  **Call shape [`glProgramEnvParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L21155):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameter4dARB(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3581) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2586fde004103b55).

- [`image\gpu\glProgramEnvParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L22425)

  **Call shape [`glProgramEnvParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L22425):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameter4dvARB(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3582) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc905543dd991566).

- [`image\gpu\glProgramEnvParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L21390)

  **Call shape [`glProgramEnvParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L21390):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameter4fARB(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3583) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3744cefab27a959d).

- [`image\gpu\glProgramEnvParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L22485)

  **Call shape [`glProgramEnvParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L22485):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameter4fvARB(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3584) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_640b9a8d300d0204).

- [`image\gpu\glProgramEnvParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L21430)

  **Call shape [`glProgramEnvParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L21430):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameterI4iNV(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10495) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7905353278d3b083).

- [`image\gpu\glProgramEnvParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L22532)

  **Call shape [`glProgramEnvParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L22532):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameterI4ivNV(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10496) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b72dcab04a2a32e).

- [`image\gpu\glProgramEnvParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L22207)

  **Call shape [`glProgramEnvParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L22207):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameterI4uiNV(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10498) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8cb451ddf5a6ce20).

- [`image\gpu\glProgramEnvParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L22584)

  **Call shape [`glProgramEnvParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L22584):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameterI4uivNV(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10499) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48a6d7755428e616).

- [`image\gpu\glProgramEnvParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L21595)

  **Call shape [`glProgramEnvParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L21595):**

  ```lm2
  image\gpu\sdl\glProgramEnvParameters4fvEXT(input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7835) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_669b82c4de4704be).

- [`image\gpu\glProgramEnvParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L21657)

  **Call shape [`glProgramEnvParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L21657):**

  ```lm2
  image\gpu\sdl\glProgramEnvParametersI4ivNV(input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10497) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3f6307fa5d7e00c).

- [`image\gpu\glProgramEnvParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L21712)

  **Call shape [`glProgramEnvParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L21712):**

  ```lm2
  image\gpu\sdl\glProgramEnvParametersI4uivNV(input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10500) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f3ffa8ffedfd9d7).

- [`image\gpu\glProgramLocalParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L21165)

  **Call shape [`glProgramLocalParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L21165):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameter4dARB(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3585) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b59b7d115a89281c).

- [`image\gpu\glProgramLocalParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L22432)

  **Call shape [`glProgramLocalParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L22432):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameter4dvARB(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3586) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f2e9c3e7b20f66c).

- [`image\gpu\glProgramLocalParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L21400)

  **Call shape [`glProgramLocalParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L21400):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameter4fARB(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3587) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f55e9651d63d767).

- [`image\gpu\glProgramLocalParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L22492)

  **Call shape [`glProgramLocalParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L22492):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameter4fvARB(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3588) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1d90ca0a254fe08).

- [`image\gpu\glProgramLocalParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L21440)

  **Call shape [`glProgramLocalParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L21440):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameterI4iNV(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10489) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e07f6c681bd31599).

- [`image\gpu\glProgramLocalParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L22539)

  **Call shape [`glProgramLocalParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L22539):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameterI4ivNV(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10490) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33411cd6da061005).

- [`image\gpu\glProgramLocalParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L22217)

  **Call shape [`glProgramLocalParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L22217):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameterI4uiNV(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10492) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b614625cf362ce5).

- [`image\gpu\glProgramLocalParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L22591)

  **Call shape [`glProgramLocalParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L22591):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameterI4uivNV(input_target input_index input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10493) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e9fa8718d6c70f1).

- [`image\gpu\glProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L21603)

  **Call shape [`glProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L21603):**

  ```lm2
  image\gpu\sdl\glProgramLocalParameters4fvEXT(input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7836) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_592769f47d331058).

- [`image\gpu\glProgramLocalParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L21665)

  **Call shape [`glProgramLocalParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L21665):**

  ```lm2
  image\gpu\sdl\glProgramLocalParametersI4ivNV(input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10491) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49fda52289f51480).

- [`image\gpu\glProgramLocalParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L21720)

  **Call shape [`glProgramLocalParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L21720):**

  ```lm2
  image\gpu\sdl\glProgramLocalParametersI4uivNV(input_target input_index input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10494) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21b2cc53e0c65606).

- [`image\gpu\glProgramNamedParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L37669)

  **Call shape [`glProgramNamedParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L37669):**

  ```lm2
  image\gpu\sdl\glProgramNamedParameter4dNV(input_id input_len input_name input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10340) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c987c84804eb62f).

- [`image\gpu\glProgramNamedParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L37543)

  **Call shape [`glProgramNamedParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L37543):**

  ```lm2
  image\gpu\sdl\glProgramNamedParameter4dvNV(input_id input_len input_name input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10341) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fea972996ab3e68a).

- [`image\gpu\glProgramNamedParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L37581)

  **Call shape [`glProgramNamedParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L37581):**

  ```lm2
  image\gpu\sdl\glProgramNamedParameter4fNV(input_id input_len input_name input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10338) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad06f994827f608e).

- [`image\gpu\glProgramNamedParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L37613)

  **Call shape [`glProgramNamedParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L37613):**

  ```lm2
  image\gpu\sdl\glProgramNamedParameter4fvNV(input_id input_len input_name input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10339) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f2f379f578dcea36).

- [`image\gpu\glProgramParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L21175)

  **Call shape [`glProgramParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L21175):**

  ```lm2
  image\gpu\sdl\glProgramParameter4dNV(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12098)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a09cbfa811abd79).

- [`image\gpu\glProgramParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L22445)

  **Call shape [`glProgramParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L22445):**

  ```lm2
  image\gpu\sdl\glProgramParameter4dvNV(input_target input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12099)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_742ba87155ecfb9d).

- [`image\gpu\glProgramParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L21410)

  **Call shape [`glProgramParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L21410):**

  ```lm2
  image\gpu\sdl\glProgramParameter4fNV(input_target input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12100)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7112013c246592a).

- [`image\gpu\glProgramParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L22505)

  **Call shape [`glProgramParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L22505):**

  ```lm2
  image\gpu\sdl\glProgramParameter4fvNV(input_target input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a13aab6cb378bffc).

- [`image\gpu\glProgramParameters4dvNV`](../../docs/core_catalog/bindings/image.lm2#L21579)

  **Call shape [`glProgramParameters4dvNV`](../../docs/core_catalog/bindings/image.lm2#L21579):**

  ```lm2
  image\gpu\sdl\glProgramParameters4dvNV(input_target input_index input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12102)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df758fe60e85ba63).

- [`image\gpu\glProgramParameters4fvNV`](../../docs/core_catalog/bindings/image.lm2#L21618)

  **Call shape [`glProgramParameters4fvNV`](../../docs/core_catalog/bindings/image.lm2#L21618):**

  ```lm2
  image\gpu\sdl\glProgramParameters4fvNV(input_target input_index input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25b99c504ee22cf6).

- [`image\gpu\glProgramSubroutineParametersuivNV`](../../docs/core_catalog/bindings/image.lm2#L20382)

  **Call shape [`glProgramSubroutineParametersuivNV`](../../docs/core_catalog/bindings/image.lm2#L20382):**

  ```lm2
  image\gpu\sdl\glProgramSubroutineParametersuivNV(input_target input_count input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10521)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8da2a9715ae8abe9).

<a id="family-shaders-components"></a>
### Value components and swizzles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `res`, `src`, `num` | Result register, source and component index to extract/insert. |

- [`image\gpu\glExtractComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L7383)

  **Call shape [`glExtractComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L7383):**

  ```lm2
  image\gpu\sdl\glExtractComponentEXT(input_res input_src input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9296)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_020f536b52fbcdc5).

- [`image\gpu\glInsertComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L7390)

  **Call shape [`glInsertComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L7390):**

  ```lm2
  image\gpu\sdl\glInsertComponentEXT(input_res input_src input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9295)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e47afd2f75c617d).

<a id="family-shaders-variants"></a>
### Constants and variant inputs

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id` | Constant or variant-input identifier. |

- [`image\gpu\glDisableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L6723)

  **Call shape [`glDisableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L6723):**

  ```lm2
  image\gpu\sdl\glDisableVariantClientStateEXT(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9310)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39a28209cf3a88f4).

- [`image\gpu\glEnableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L6728)

  **Call shape [`glEnableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L6728):**

  ```lm2
  image\gpu\sdl\glEnableVariantClientStateEXT(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9309)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a80a992c2882d10).

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
