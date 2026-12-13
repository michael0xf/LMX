# Shaders, programs and uniforms — 2

Shaders, programs and uniforms — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54962) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2661) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-shaders"></a>
## Shaders, programs and uniforms

A shader describes one processing stage; a program combines stages. Uniforms carry small shared parameters such as scalars, vectors and matrices. Prepare the program, locate its parameters, then assign their values.

Prepare frame parameters in an ordinary LMX structure. This example contains opacity and a 4-by-4 identity matrix; uniform transfer follows the shader’s layout.

```lmx
FrameParameters:
    float: opacity := 0.75
    [4][4]float: transform := [[1.0 0.0 0.0 0.0] [0.0 1.0 0.0 0.0] [0.0 0.0 1.0 0.0] [0.0 0.0 0.0 1.0]]
```

<a id="family-shaders-lifetime"></a>
### Creation and compilation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `shader`, `shaderObj`, `shaders`, `shd` | Shader, linked program or pipeline. Attach/Detach takes a program and shader; Use selects the program for subsequent commands. |
| `desc` | Shader stage and object description: source/bytecode, entry point and resources. |
| `string`, `count`, `length`, `binary`, `binaryFormat` | Source-string array and lengths, or binary code with length/format. ShaderSource count counts strings; ShaderBinary count counts shader objects. |

- [`image\gpu\glReleaseShaderCompiler`](../../docs/core_catalog/bindings/image.lm2#L46622)

  **Call shape [`glReleaseShaderCompiler`](../../docs/core_catalog/bindings/image.lm2#L46622):**

  ```lm2
  image\gpu\sdl\glReleaseShaderCompiler()
  ```

  Source: [SDL_opengl_glext.h:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2230) · [LMX adapter: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46482)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a7e5c217428b3ed).

  **Further reading:** [DevDocs: glReleaseShaderCompiler](https://devdocs.io/opengl~4/glreleaseshadercompiler.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShaderBinary`](../../docs/core_catalog/bindings/image.lm2#L30039)

  **Call shape [`glShaderBinary`](../../docs/core_catalog/bindings/image.lm2#L30039):**

  ```lm2
  image\gpu\sdl\glShaderBinary(input_count input_shaders input_binaryFormat input_binary input_length)
  ```

  Source: [SDL_opengl_glext.h:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2231) · [LMX adapter: image.lm2:30025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30025) · [glShaderBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glShaderBinary.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b5d0ae857aa282c).

  **Further reading:** [DevDocs: glShaderBinary](https://devdocs.io/opengl~4/glshaderbinary.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShaderSource`](../../docs/core_catalog/bindings/image.lm2#L39906)

  **Call shape [`glShaderSource`](../../docs/core_catalog/bindings/image.lm2#L39906):**

  ```lm2
  image\gpu\sdl\glShaderSource(input_shader input_count input_string input_length)
  ```

  Source: [SDL_opengl_glext.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1074) · [LMX adapter: image.lm2:39895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39895) · [gl.xml:23468](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23468)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d35f8340d43c7f7).

  **Further reading:** [DevDocs: glShaderSource](https://devdocs.io/opengl~4/glshadersource.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L26698)

  **Call shape [`glShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L26698):**

  ```lm2
  image\gpu\sdl\glShaderSourceARB(input_shaderObj input_count input_string input_length)
  ```

  Source: [SDL_opengl_glext.h:4454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4454) · [LMX adapter: image.lm2:26687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26687) · [gl.xml:23475](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23475)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e40bf5493f95cb3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sg_alloc_shader`](../../docs/core_catalog/bindings/image.lm2#L57041)

  **Call shape [`sg_alloc_shader`](../../docs/core_catalog/bindings/image.lm2#L57041):**

  ```lm2
  image\gpu\sokol\sg_alloc_shader()
  ```

  **Implementation in header:** [sokol_gfx.h:28936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28936) · [LMX adapter: image.lm2:57036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57036)

  Source: [sokol_gfx.h:6394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6394) · [LMX adapter: image.lm2:57036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57036)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7782fbd68a4798e7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6394 (sokol: sg_alloc_shader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6394) · [LMX adapter: image.lm2:57036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57036)

- [`image\gpu\sg_dealloc_shader`](../../docs/core_catalog/bindings/image.lm2#L59483)

  **Call shape [`sg_dealloc_shader`](../../docs/core_catalog/bindings/image.lm2#L59483):**

  ```lm2
  image\gpu\sokol\sg_dealloc_shader(input_shd)
  ```

  **Implementation in header:** [sokol_gfx.h:28996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28996) · [LMX adapter: image.lm2:59479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

  Source: [sokol_gfx.h:6400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6400) · [LMX adapter: image.lm2:59479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_cb5d62c61610ace1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6400 (sokol: sg_dealloc_shader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6400) · [LMX adapter: image.lm2:59479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

- [`image\gpu\sg_destroy_shader`](../../docs/core_catalog/bindings/image.lm2#L59488)

  **Call shape [`sg_destroy_shader`](../../docs/core_catalog/bindings/image.lm2#L59488):**

  ```lm2
  image\gpu\sokol\sg_destroy_shader(input_shd)
  ```

  **Implementation in header:** [sokol_gfx.h:29473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29473) · [LMX adapter: image.lm2:59479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

  Source: [sokol_gfx.h:6306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6306) · [LMX adapter: image.lm2:59479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8dde7e5d47f86f55).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6306 (sokol: sg_destroy_shader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6306) · [LMX adapter: image.lm2:59479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

- [`image\gpu\sg_fail_shader`](../../docs/core_catalog/bindings/image.lm2#L59493)

  **Call shape [`sg_fail_shader`](../../docs/core_catalog/bindings/image.lm2#L59493):**

  ```lm2
  image\gpu\sokol\sg_fail_shader(input_shd)
  ```

  **Implementation in header:** [sokol_gfx.h:29254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29254) · [LMX adapter: image.lm2:59479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

  Source: [sokol_gfx.h:6418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6418) · [LMX adapter: image.lm2:59479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_28c9d4493e8c0fb7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6418 (sokol: sg_fail_shader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6418) · [LMX adapter: image.lm2:59479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

- [`image\gpu\sg_init_shader`](../../docs/core_catalog/bindings/image.lm2#L56367)

  **Call shape [`sg_init_shader`](../../docs/core_catalog/bindings/image.lm2#L56367):**

  ```lm2
  image\gpu\sokol\sg_init_shader(input_shd input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29083) · [LMX adapter: image.lm2:56361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56361)

  Source: [sokol_gfx.h:6406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6406) · [LMX adapter: image.lm2:56361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56361)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_37749d756578ae63).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6406 (sokol: sg_init_shader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6406) · [LMX adapter: image.lm2:56361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56361)

- [`image\gpu\sg_make_shader`](../../docs/core_catalog/bindings/image.lm2#L57638)

  **Call shape [`sg_make_shader`](../../docs/core_catalog/bindings/image.lm2#L57638):**

  ```lm2
  image\gpu\sokol\sg_make_shader(input_desc)
  ```

  <a id="worked-capi_85ba67e1db2b469a"></a>
  **LMX example · `sg_make_shader`**

  Collect the inputs of `sg_make_shader` in one method description.

  ```lm2
  ReadSgMakeShader:
      const: @image\gpu\sokol\sg_shader_desc: desc
      return: image\gpu\sokol\sg_shader
      run:
          return: image\gpu\sokol\sg_make_shader(desc)
  ```

  Calling `run` yields a `sg_shader` value that another method of the same input type can receive.

  **Implementation in header:** [sokol_gfx.h:29380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29380) · [LMX adapter: image.lm2:57633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57633)

  Source: [sokol_gfx.h:6300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6300) · [LMX adapter: image.lm2:57633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57633)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_85ba67e1db2b469a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6300 (sokol: sg_make_shader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6300) · [LMX adapter: image.lm2:57633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57633)

- [`image\gpu\sg_uninit_shader`](../../docs/core_catalog/bindings/image.lm2#L59498)

  **Call shape [`sg_uninit_shader`](../../docs/core_catalog/bindings/image.lm2#L59498):**

  ```lm2
  image\gpu\sokol\sg_uninit_shader(input_shd)
  ```

  **Implementation in header:** [sokol_gfx.h:29173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29173) · [LMX adapter: image.lm2:59479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

  Source: [sokol_gfx.h:6412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6412) · [LMX adapter: image.lm2:59479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e33ca8d1e706e454).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6412 (sokol: sg_uninit_shader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6412) · [LMX adapter: image.lm2:59479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59479)

<a id="family-shaders-link"></a>
### Linking stages and selecting a program

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `program`, `programObj`, `pipeline` | Shader, linked program or pipeline. Attach/Detach takes a program and shader; Use selects the program for subsequent commands. |
| `stages`, `type` | Pipeline stage mask or attached stage/resource type. |
| `uniformBlockIndex`, `uniformBlockBinding`, `storageBlockIndex`, `storageBlockBinding` | Parameter-block index/name and buffer binding point. Uniform and storage blocks use separate bindings. |
| `op`, `arg1`, `arg2`, `arg3` | Shader-assembly extension operation and operand identifiers; Rep selects a component, Mod modifies an operand. |
| `res` | Destination register and write mask/modifier, color-constant index or resource slot. |

- [`image\gpu\glShaderOp1EXT`](../../docs/core_catalog/bindings/image.lm2#L23781)

  **Call shape [`glShaderOp1EXT`](../../docs/core_catalog/bindings/image.lm2#L23781):**

  ```lm2
  image\gpu\sdl\glShaderOp1EXT(input_op input_res input_arg1)
  ```

  Source: [SDL_opengl_glext.h:9290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9290) · [LMX adapter: image.lm2:23773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23773) · [gl.xml:23447](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23447)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46fed150fa6b3e2c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShaderOp2EXT`](../../docs/core_catalog/bindings/image.lm2#L24136)

  **Call shape [`glShaderOp2EXT`](../../docs/core_catalog/bindings/image.lm2#L24136):**

  ```lm2
  image\gpu\sdl\glShaderOp2EXT(input_op input_res input_arg1 input_arg2)
  ```

  Source: [SDL_opengl_glext.h:9291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9291) · [LMX adapter: image.lm2:24127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24127) · [gl.xml:23453](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23453)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_51e27a8a6bfbccdd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShaderOp3EXT`](../../docs/core_catalog/bindings/image.lm2#L24151)

  **Call shape [`glShaderOp3EXT`](../../docs/core_catalog/bindings/image.lm2#L24151):**

  ```lm2
  image\gpu\sdl\glShaderOp3EXT(input_op input_res input_arg1 input_arg2 input_arg3)
  ```

  Source: [SDL_opengl_glext.h:9292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9292) · [LMX adapter: image.lm2:24141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24141) · [gl.xml:23460](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23460)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de2ab49a01d0ef90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glShaderStorageBlockBinding`](../../docs/core_catalog/bindings/image.lm2#L8892)

  **Call shape [`glShaderStorageBlockBinding`](../../docs/core_catalog/bindings/image.lm2#L8892):**

  ```lm2
  image\gpu\sdl\glShaderStorageBlockBinding(input_program input_storageBlockIndex input_storageBlockBinding)
  ```

  Source: [SDL_opengl_glext.h:2791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2791) · [LMX adapter: image.lm2:8885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8885) · [glShaderStorageBlockBinding.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glShaderStorageBlockBinding.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98f027aef250ff03).

  **Further reading:** [DevDocs: glShaderStorageBlockBinding](https://devdocs.io/opengl~4/glshaderstorageblockbinding.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformBlockBinding`](../../docs/core_catalog/bindings/image.lm2#L8957)

  **Call shape [`glUniformBlockBinding`](../../docs/core_catalog/bindings/image.lm2#L8957):**

  ```lm2
  image\gpu\sdl\glUniformBlockBinding(input_program input_uniformBlockIndex input_uniformBlockBinding)
  ```

  Source: [SDL_opengl_glext.h:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1676) · [LMX adapter: image.lm2:8949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8949) · [glUniformBlockBinding.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniformBlockBinding.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2330d1af67b280ed).

  **Further reading:** [DevDocs: glUniformBlockBinding](https://devdocs.io/opengl~4/gluniformblockbinding.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUseProgram`](../../docs/core_catalog/bindings/image.lm2#L8931)

  **Call shape [`glUseProgram`](../../docs/core_catalog/bindings/image.lm2#L8931):**

  ```lm2
  image\gpu\sdl\glUseProgram(input_program)
  ```

  Source: [SDL_opengl_glext.h:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1075) · [LMX adapter: image.lm2:8910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8910) · [glUseProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUseProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_64846c70ade8bb67).

  **Further reading:** [DevDocs: glUseProgram](https://devdocs.io/opengl~4/gluseprogram.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUseProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L6974)

  **Call shape [`glUseProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L6974):**

  ```lm2
  image\gpu\sdl\glUseProgramObjectARB(input_programObj)
  ```

  Source: [SDL_opengl_glext.h:4459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4459) · [LMX adapter: image.lm2:6964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6964) · [gl.xml:26665](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26665)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a24599f0281b031).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUseProgramStages`](../../docs/core_catalog/bindings/image.lm2#L30465)

  **Call shape [`glUseProgramStages`](../../docs/core_catalog/bindings/image.lm2#L30465):**

  ```lm2
  image\gpu\sdl\glUseProgramStages(input_pipeline input_stages input_program)
  ```

  Source: [SDL_opengl_glext.h:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2238) · [LMX adapter: image.lm2:30456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30456) · [glUseProgramStages.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUseProgramStages.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2de73d4c0614ef89).

  **Further reading:** [DevDocs: glUseProgramStages](https://devdocs.io/opengl~4/gluseprogramstages.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUseProgramStagesEXT`](../../docs/core_catalog/bindings/image.lm2#L30478)

  **Call shape [`glUseProgramStagesEXT`](../../docs/core_catalog/bindings/image.lm2#L30478):**

  ```lm2
  image\gpu\sdl\glUseProgramStagesEXT(input_pipeline input_stages input_program)
  ```

  Source: [SDL_opengles2_gl2ext.h:1930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1930) · [LMX adapter: image.lm2:30469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30469) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_edb4097e6287df72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUseShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L23095)

  **Call shape [`glUseShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L23095):**

  ```lm2
  image\gpu\sdl\glUseShaderProgramEXT(input_type input_program)
  ```

  Source: [SDL_opengl_glext.h:8433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8433) · [LMX adapter: image.lm2:23088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23088) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69238087e58ca790).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glValidateProgram`](../../docs/core_catalog/bindings/image.lm2#L8936)

  **Call shape [`glValidateProgram`](../../docs/core_catalog/bindings/image.lm2#L8936):**

  ```lm2
  image\gpu\sdl\glValidateProgram(input_program)
  ```

  <a id="worked-capi_27615fe3ed2792e6"></a>
  **LMX example · `glValidateProgram`**

  Count calls to `glValidateProgram` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glValidateProgram(program)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1095) · [LMX adapter: image.lm2:8910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8910) · [glValidateProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glValidateProgram.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27615fe3ed2792e6).

  **Further reading:** [DevDocs: glValidateProgram](https://devdocs.io/opengl~4/glvalidateprogram.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glValidateProgramARB`](../../docs/core_catalog/bindings/image.lm2#L6979)

  **Call shape [`glValidateProgramARB`](../../docs/core_catalog/bindings/image.lm2#L6979):**

  ```lm2
  image\gpu\sdl\glValidateProgramARB(input_programObj)
  ```

  Source: [SDL_opengl_glext.h:4460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4460) · [LMX adapter: image.lm2:6964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6964) · [gl.xml:26752](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26752)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b6818379f44cd78).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glValidateProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L8842)

  **Call shape [`glValidateProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L8842):**

  ```lm2
  image\gpu\sdl\glValidateProgramPipeline(input_pipeline)
  ```

  Source: [SDL_opengl_glext.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2296) · [LMX adapter: image.lm2:8832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8832) · [glValidateProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glValidateProgramPipeline.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ffee6a45b8d20c3).

  **Further reading:** [DevDocs: glValidateProgramPipeline](https://devdocs.io/opengl~4/glvalidateprogrampipeline.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glValidateProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L8865)

  **Call shape [`glValidateProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L8865):**

  ```lm2
  image\gpu\sdl\glValidateProgramPipelineEXT(input_pipeline)
  ```

  Source: [SDL_opengles2_gl2ext.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1931) · [LMX adapter: image.lm2:8855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8855) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_705c842f45e7afff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-shaders-matrix"></a>
### Uniform matrices

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `transpose` | In OpenGL, false reads column-major components; true transposes row-major input. OpenGL ES requires false. |
| `program`, `location` | Program and location of a matrix or matrix-array start. |
| `count`, `value` | Matrix count and contiguous components. In MatrixCxR, C is the column count and R the row count. |

- [`image\gpu\glProgramUniformMatrix2dv`](../../docs/core_catalog/bindings/image.lm2#L37338)

  **Call shape [`glProgramUniformMatrix2dv`](../../docs/core_catalog/bindings/image.lm2#L37338):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2dv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2281) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9141a6745e31abe2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37347)

  **Call shape [`glProgramUniformMatrix2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37347):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7586) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dfec1c9dc32df5c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix2fv`](../../docs/core_catalog/bindings/image.lm2#L37512)

  **Call shape [`glProgramUniformMatrix2fv`](../../docs/core_catalog/bindings/image.lm2#L37512):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2fv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2278) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fa68c3409d2680a).

  **Further reading:** [DevDocs: glProgramUniformMatrix2fv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniformMatrix2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37524)

  **Call shape [`glProgramUniformMatrix2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37524):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7480) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_402b6872a11b66f2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix2x3dv`](../../docs/core_catalog/bindings/image.lm2#L37356)

  **Call shape [`glProgramUniformMatrix2x3dv`](../../docs/core_catalog/bindings/image.lm2#L37356):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2x3dv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2290) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a6f60f7e33b3089).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix2x3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37365)

  **Call shape [`glProgramUniformMatrix2x3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37365):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2x3dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7589) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7bb60b581f4f7c25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix2x3fv`](../../docs/core_catalog/bindings/image.lm2#L37536)

  **Call shape [`glProgramUniformMatrix2x3fv`](../../docs/core_catalog/bindings/image.lm2#L37536):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2x3fv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2284) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d86bc60a2c6a42e6).

  **Further reading:** [DevDocs: glProgramUniformMatrix2x3fv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniformMatrix2x3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix2x3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37548)

  **Call shape [`glProgramUniformMatrix2x3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37548):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2x3fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7483) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3036c7c8d4842f5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix2x4dv`](../../docs/core_catalog/bindings/image.lm2#L37374)

  **Call shape [`glProgramUniformMatrix2x4dv`](../../docs/core_catalog/bindings/image.lm2#L37374):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2x4dv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2292) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7427b743a6ef2aef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix2x4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37383)

  **Call shape [`glProgramUniformMatrix2x4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37383):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2x4dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7590) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4bc3129748295cd8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix2x4fv`](../../docs/core_catalog/bindings/image.lm2#L37560)

  **Call shape [`glProgramUniformMatrix2x4fv`](../../docs/core_catalog/bindings/image.lm2#L37560):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2x4fv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2286) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c7f8f9e257017947).

  **Further reading:** [DevDocs: glProgramUniformMatrix2x4fv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniformMatrix2x4fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix2x4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37572)

  **Call shape [`glProgramUniformMatrix2x4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37572):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2x4fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7485) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e724a4f2c6b46413).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix3dv`](../../docs/core_catalog/bindings/image.lm2#L37392)

  **Call shape [`glProgramUniformMatrix3dv`](../../docs/core_catalog/bindings/image.lm2#L37392):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3dv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2282) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_535300a229a2b42e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37401)

  **Call shape [`glProgramUniformMatrix3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37401):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7587) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_454e092234c21502).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix3fv`](../../docs/core_catalog/bindings/image.lm2#L37584)

  **Call shape [`glProgramUniformMatrix3fv`](../../docs/core_catalog/bindings/image.lm2#L37584):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3fv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2279) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a36380775b0ccf9).

  **Further reading:** [DevDocs: glProgramUniformMatrix3fv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniformMatrix3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37596)

  **Call shape [`glProgramUniformMatrix3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37596):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7481) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fcb247b814486909).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix3x2dv`](../../docs/core_catalog/bindings/image.lm2#L37410)

  **Call shape [`glProgramUniformMatrix3x2dv`](../../docs/core_catalog/bindings/image.lm2#L37410):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3x2dv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2291) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_955532e7eb3cd99e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix3x2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37419)

  **Call shape [`glProgramUniformMatrix3x2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37419):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3x2dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7591) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1cd6b12b5f30e317).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix3x2fv`](../../docs/core_catalog/bindings/image.lm2#L37608)

  **Call shape [`glProgramUniformMatrix3x2fv`](../../docs/core_catalog/bindings/image.lm2#L37608):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3x2fv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2285) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aac420e29c7974e4).

  **Further reading:** [DevDocs: glProgramUniformMatrix3x2fv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniformMatrix3x2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix3x2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37620)

  **Call shape [`glProgramUniformMatrix3x2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37620):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3x2fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7484) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd48e0bbe9355572).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix3x4dv`](../../docs/core_catalog/bindings/image.lm2#L37428)

  **Call shape [`glProgramUniformMatrix3x4dv`](../../docs/core_catalog/bindings/image.lm2#L37428):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3x4dv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2294) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a739bf3fc5f544f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix3x4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37437)

  **Call shape [`glProgramUniformMatrix3x4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37437):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3x4dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7592) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e34ae1cc8fc65f98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix3x4fv`](../../docs/core_catalog/bindings/image.lm2#L37632)

  **Call shape [`glProgramUniformMatrix3x4fv`](../../docs/core_catalog/bindings/image.lm2#L37632):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3x4fv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2288) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_45c9735ba5ce5651).

  **Further reading:** [DevDocs: glProgramUniformMatrix3x4fv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniformMatrix3x4fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix3x4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37644)

  **Call shape [`glProgramUniformMatrix3x4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37644):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3x4fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7487) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a4c6e199f0d2188).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix4dv`](../../docs/core_catalog/bindings/image.lm2#L37446)

  **Call shape [`glProgramUniformMatrix4dv`](../../docs/core_catalog/bindings/image.lm2#L37446):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4dv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2283) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6411f6b9d9b0e777).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37455)

  **Call shape [`glProgramUniformMatrix4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37455):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7588) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d51509084fe80ee5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix4fv`](../../docs/core_catalog/bindings/image.lm2#L37656)

  **Call shape [`glProgramUniformMatrix4fv`](../../docs/core_catalog/bindings/image.lm2#L37656):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4fv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2280) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95f6b1a46deaed90).

  **Further reading:** [DevDocs: glProgramUniformMatrix4fv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniformMatrix4fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37668)

  **Call shape [`glProgramUniformMatrix4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37668):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7482) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_827765199d332483).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix4x2dv`](../../docs/core_catalog/bindings/image.lm2#L37464)

  **Call shape [`glProgramUniformMatrix4x2dv`](../../docs/core_catalog/bindings/image.lm2#L37464):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4x2dv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2293) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40a2b5d3f6795f97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix4x2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37473)

  **Call shape [`glProgramUniformMatrix4x2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37473):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4x2dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7593) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f14a6cc6d367550f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix4x2fv`](../../docs/core_catalog/bindings/image.lm2#L37680)

  **Call shape [`glProgramUniformMatrix4x2fv`](../../docs/core_catalog/bindings/image.lm2#L37680):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4x2fv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2287) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_166012bb7f5b16a1).

  **Further reading:** [DevDocs: glProgramUniformMatrix4x2fv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniformMatrix4x2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix4x2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37692)

  **Call shape [`glProgramUniformMatrix4x2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37692):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4x2fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7486) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5320672310de0ee1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix4x3dv`](../../docs/core_catalog/bindings/image.lm2#L37482)

  **Call shape [`glProgramUniformMatrix4x3dv`](../../docs/core_catalog/bindings/image.lm2#L37482):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4x3dv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2295) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a28396caa9bb6ab7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix4x3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37491)

  **Call shape [`glProgramUniformMatrix4x3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37491):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4x3dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7594) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f66d10fd764bb31c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix4x3fv`](../../docs/core_catalog/bindings/image.lm2#L37704)

  **Call shape [`glProgramUniformMatrix4x3fv`](../../docs/core_catalog/bindings/image.lm2#L37704):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4x3fv(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2289) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6921f9c90e623556).

  **Further reading:** [DevDocs: glProgramUniformMatrix4x3fv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniformMatrix4x3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformMatrix4x3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37716)

  **Call shape [`glProgramUniformMatrix4x3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37716):**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4x3fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:7488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7488) · [LMX adapter: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37496) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80e1d10b9b9bfa32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix2dv`](../../docs/core_catalog/bindings/image.lm2#L27659)

  **Call shape [`glUniformMatrix2dv`](../../docs/core_catalog/bindings/image.lm2#L27659):**

  ```lm2
  image\gpu\sdl\glUniformMatrix2dv(input_location input_count input_transpose input_value)
  ```

  <a id="worked-capi_12f13f4f35bd91f9"></a>
  **LMX example · `glUniformMatrix2dv`**

  Count calls to `glUniformMatrix2dv` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glUniformMatrix2dv(location count transpose givenValue)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2070) · [LMX adapter: image.lm2:27648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27648) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12f13f4f35bd91f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix2fv`](../../docs/core_catalog/bindings/image.lm2#L27742)

  **Call shape [`glUniformMatrix2fv`](../../docs/core_catalog/bindings/image.lm2#L27742):**

  ```lm2
  image\gpu\sdl\glUniformMatrix2fv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1092) · [LMX adapter: image.lm2:27728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27728) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_419285d58dfbea65).

  **Further reading:** [DevDocs: glUniformMatrix2fv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniformMatrix2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix2fvARB`](../../docs/core_catalog/bindings/image.lm2#L27753)

  **Call shape [`glUniformMatrix2fvARB`](../../docs/core_catalog/bindings/image.lm2#L27753):**

  ```lm2
  image\gpu\sdl\glUniformMatrix2fvARB(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:4477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4477) · [LMX adapter: image.lm2:27728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27728) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57e6da802c16ce07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix2x3dv`](../../docs/core_catalog/bindings/image.lm2#L27667)

  **Call shape [`glUniformMatrix2x3dv`](../../docs/core_catalog/bindings/image.lm2#L27667):**

  ```lm2
  image\gpu\sdl\glUniformMatrix2x3dv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2073) · [LMX adapter: image.lm2:27648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27648) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc393402d723ee19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix2x3fv`](../../docs/core_catalog/bindings/image.lm2#L27764)

  **Call shape [`glUniformMatrix2x3fv`](../../docs/core_catalog/bindings/image.lm2#L27764):**

  ```lm2
  image\gpu\sdl\glUniformMatrix2x3fv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1168) · [LMX adapter: image.lm2:27728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27728) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ea55814da505b8b).

  **Further reading:** [DevDocs: glUniformMatrix2x3fv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniformMatrix2x3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix2x3fvNV`](../../docs/core_catalog/bindings/image.lm2#L27881)

  **Call shape [`glUniformMatrix2x3fvNV`](../../docs/core_catalog/bindings/image.lm2#L27881):**

  ```lm2
  image\gpu\sdl\glUniformMatrix2x3fvNV(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengles2_gl2ext.h:3180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3180) · [LMX adapter: image.lm2:27867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27867) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cbce0933b7c4958a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix2x4dv`](../../docs/core_catalog/bindings/image.lm2#L27675)

  **Call shape [`glUniformMatrix2x4dv`](../../docs/core_catalog/bindings/image.lm2#L27675):**

  ```lm2
  image\gpu\sdl\glUniformMatrix2x4dv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2074) · [LMX adapter: image.lm2:27648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27648) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_feb28563b6141012).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix2x4fv`](../../docs/core_catalog/bindings/image.lm2#L27775)

  **Call shape [`glUniformMatrix2x4fv`](../../docs/core_catalog/bindings/image.lm2#L27775):**

  ```lm2
  image\gpu\sdl\glUniformMatrix2x4fv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1170) · [LMX adapter: image.lm2:27728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27728) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b8f0065a62899f9).

  **Further reading:** [DevDocs: glUniformMatrix2x4fv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniformMatrix2x4fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix2x4fvNV`](../../docs/core_catalog/bindings/image.lm2#L27892)

  **Call shape [`glUniformMatrix2x4fvNV`](../../docs/core_catalog/bindings/image.lm2#L27892):**

  ```lm2
  image\gpu\sdl\glUniformMatrix2x4fvNV(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengles2_gl2ext.h:3182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3182) · [LMX adapter: image.lm2:27867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27867) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55b5832b56179f57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix3dv`](../../docs/core_catalog/bindings/image.lm2#L27683)

  **Call shape [`glUniformMatrix3dv`](../../docs/core_catalog/bindings/image.lm2#L27683):**

  ```lm2
  image\gpu\sdl\glUniformMatrix3dv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2071) · [LMX adapter: image.lm2:27648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27648) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79b0ffea8ce40686).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix3fv`](../../docs/core_catalog/bindings/image.lm2#L27786)

  **Call shape [`glUniformMatrix3fv`](../../docs/core_catalog/bindings/image.lm2#L27786):**

  ```lm2
  image\gpu\sdl\glUniformMatrix3fv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1093) · [LMX adapter: image.lm2:27728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27728) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e12779c7ddded86).

  **Further reading:** [DevDocs: glUniformMatrix3fv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniformMatrix3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix3fvARB`](../../docs/core_catalog/bindings/image.lm2#L27797)

  **Call shape [`glUniformMatrix3fvARB`](../../docs/core_catalog/bindings/image.lm2#L27797):**

  ```lm2
  image\gpu\sdl\glUniformMatrix3fvARB(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:4478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4478) · [LMX adapter: image.lm2:27728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27728) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dd6bc5135392637f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix3x2dv`](../../docs/core_catalog/bindings/image.lm2#L27691)

  **Call shape [`glUniformMatrix3x2dv`](../../docs/core_catalog/bindings/image.lm2#L27691):**

  ```lm2
  image\gpu\sdl\glUniformMatrix3x2dv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2075) · [LMX adapter: image.lm2:27648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27648) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ef24df668e0f6c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix3x2fv`](../../docs/core_catalog/bindings/image.lm2#L27808)

  **Call shape [`glUniformMatrix3x2fv`](../../docs/core_catalog/bindings/image.lm2#L27808):**

  ```lm2
  image\gpu\sdl\glUniformMatrix3x2fv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1169) · [LMX adapter: image.lm2:27728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27728) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bf100c09f6eb1c5c).

  **Further reading:** [DevDocs: glUniformMatrix3x2fv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniformMatrix3x2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix3x2fvNV`](../../docs/core_catalog/bindings/image.lm2#L27903)

  **Call shape [`glUniformMatrix3x2fvNV`](../../docs/core_catalog/bindings/image.lm2#L27903):**

  ```lm2
  image\gpu\sdl\glUniformMatrix3x2fvNV(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengles2_gl2ext.h:3181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3181) · [LMX adapter: image.lm2:27867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27867) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81a3782853d669fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix3x4dv`](../../docs/core_catalog/bindings/image.lm2#L27699)

  **Call shape [`glUniformMatrix3x4dv`](../../docs/core_catalog/bindings/image.lm2#L27699):**

  ```lm2
  image\gpu\sdl\glUniformMatrix3x4dv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2076) · [LMX adapter: image.lm2:27648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27648) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41be6a5cb437d3b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix3x4fv`](../../docs/core_catalog/bindings/image.lm2#L27819)

  **Call shape [`glUniformMatrix3x4fv`](../../docs/core_catalog/bindings/image.lm2#L27819):**

  ```lm2
  image\gpu\sdl\glUniformMatrix3x4fv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1172) · [LMX adapter: image.lm2:27728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27728) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71e99335fb934c02).

  **Further reading:** [DevDocs: glUniformMatrix3x4fv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniformMatrix3x4fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix3x4fvNV`](../../docs/core_catalog/bindings/image.lm2#L27914)

  **Call shape [`glUniformMatrix3x4fvNV`](../../docs/core_catalog/bindings/image.lm2#L27914):**

  ```lm2
  image\gpu\sdl\glUniformMatrix3x4fvNV(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengles2_gl2ext.h:3184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3184) · [LMX adapter: image.lm2:27867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27867) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6eee38a300146b2c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix4dv`](../../docs/core_catalog/bindings/image.lm2#L27707)

  **Call shape [`glUniformMatrix4dv`](../../docs/core_catalog/bindings/image.lm2#L27707):**

  ```lm2
  image\gpu\sdl\glUniformMatrix4dv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2072) · [LMX adapter: image.lm2:27648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27648) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41c370790a451845).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix4fv`](../../docs/core_catalog/bindings/image.lm2#L27830)

  **Call shape [`glUniformMatrix4fv`](../../docs/core_catalog/bindings/image.lm2#L27830):**

  ```lm2
  image\gpu\sdl\glUniformMatrix4fv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1094) · [LMX adapter: image.lm2:27728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27728) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c4d65d37b670185).

  **Further reading:** [DevDocs: glUniformMatrix4fv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniformMatrix4fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix4fvARB`](../../docs/core_catalog/bindings/image.lm2#L27841)

  **Call shape [`glUniformMatrix4fvARB`](../../docs/core_catalog/bindings/image.lm2#L27841):**

  ```lm2
  image\gpu\sdl\glUniformMatrix4fvARB(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:4479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4479) · [LMX adapter: image.lm2:27728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27728) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4fa8ea0264ebab08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix4x2dv`](../../docs/core_catalog/bindings/image.lm2#L27715)

  **Call shape [`glUniformMatrix4x2dv`](../../docs/core_catalog/bindings/image.lm2#L27715):**

  ```lm2
  image\gpu\sdl\glUniformMatrix4x2dv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2077) · [LMX adapter: image.lm2:27648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27648) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0232658d0fb5b834).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix4x2fv`](../../docs/core_catalog/bindings/image.lm2#L27852)

  **Call shape [`glUniformMatrix4x2fv`](../../docs/core_catalog/bindings/image.lm2#L27852):**

  ```lm2
  image\gpu\sdl\glUniformMatrix4x2fv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1171) · [LMX adapter: image.lm2:27728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27728) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5d03e580caa24e97).

  **Further reading:** [DevDocs: glUniformMatrix4x2fv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniformMatrix4x2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix4x2fvNV`](../../docs/core_catalog/bindings/image.lm2#L27925)

  **Call shape [`glUniformMatrix4x2fvNV`](../../docs/core_catalog/bindings/image.lm2#L27925):**

  ```lm2
  image\gpu\sdl\glUniformMatrix4x2fvNV(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengles2_gl2ext.h:3183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3183) · [LMX adapter: image.lm2:27867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27867) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc6465d021881c26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix4x3dv`](../../docs/core_catalog/bindings/image.lm2#L27723)

  **Call shape [`glUniformMatrix4x3dv`](../../docs/core_catalog/bindings/image.lm2#L27723):**

  ```lm2
  image\gpu\sdl\glUniformMatrix4x3dv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:2078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2078) · [LMX adapter: image.lm2:27648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27648) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a93011d5acf0dafb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix4x3fv`](../../docs/core_catalog/bindings/image.lm2#L27863)

  **Call shape [`glUniformMatrix4x3fv`](../../docs/core_catalog/bindings/image.lm2#L27863):**

  ```lm2
  image\gpu\sdl\glUniformMatrix4x3fv(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengl_glext.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1173) · [LMX adapter: image.lm2:27728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27728) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b5bf5b1737c8580f).

  **Further reading:** [DevDocs: glUniformMatrix4x3fv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniformMatrix4x3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformMatrix4x3fvNV`](../../docs/core_catalog/bindings/image.lm2#L27936)

  **Call shape [`glUniformMatrix4x3fvNV`](../../docs/core_catalog/bindings/image.lm2#L27936):**

  ```lm2
  image\gpu\sdl\glUniformMatrix4x3fvNV(input_location input_count input_transpose input_value)
  ```

  Source: [SDL_opengles2_gl2ext.h:3185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3185) · [LMX adapter: image.lm2:27867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27867) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b00f6678073e9e55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-shaders-uniform"></a>
### Scalar and vector uniforms

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `count`, `value`, `values` | Value array and scalar/vector record count: one Uniform3*v record contains three components. In UniformSubroutinesuiv, count is the number of subroutine indices. |
| `program`, `location` | Program and uniform location. Variants without program modify the current program. |
| `v0`, `v1`, `v2`, `v3`, `x`, `y`, `z`, `w` | Individual scalar/vector components. |
| `cb`, `ub_slot`, `data`, `buffer` | Command buffer, uniform-block slot and supplied data block. length bounds copied data in bytes. |
| `shadertype`, `indices` | Shader stage and subroutine-index array for its uniform locations. |

- [`image\gpu\glProgramUniform3f`](../../docs/core_catalog/bindings/image.lm2#L36562)

  **Call shape [`glProgramUniform3f`](../../docs/core_catalog/bindings/image.lm2#L36562):**

  ```lm2
  image\gpu\sdl\glProgramUniform3f(input_program input_location input_v0 input_v1 input_v2)
  ```

  Source: [SDL_opengl_glext.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2264) · [LMX adapter: image.lm2:36551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36551) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37f7e3704a740ebc).

  **Further reading:** [DevDocs: glProgramUniform3f](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform3f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3fEXT`](../../docs/core_catalog/bindings/image.lm2#L36571)

  **Call shape [`glProgramUniform3fEXT`](../../docs/core_catalog/bindings/image.lm2#L36571):**

  ```lm2
  image\gpu\sdl\glProgramUniform3fEXT(input_program input_location input_v0 input_v1 input_v2)
  ```

  Source: [SDL_opengl_glext.h:7466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7466) · [LMX adapter: image.lm2:36551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36551) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57c5978d946d687d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3fv`](../../docs/core_catalog/bindings/image.lm2#L38053)

  **Call shape [`glProgramUniform3fv`](../../docs/core_catalog/bindings/image.lm2#L38053):**

  ```lm2
  image\gpu\sdl\glProgramUniform3fv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2265) · [LMX adapter: image.lm2:38000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38000) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ddd30392878e603).

  **Further reading:** [DevDocs: glProgramUniform3fv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L38063)

  **Call shape [`glProgramUniform3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L38063):**

  ```lm2
  image\gpu\sdl\glProgramUniform3fvEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7474) · [LMX adapter: image.lm2:38000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38000) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cbd493a9516d82e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3i`](../../docs/core_catalog/bindings/image.lm2#L36842)

  **Call shape [`glProgramUniform3i`](../../docs/core_catalog/bindings/image.lm2#L36842):**

  ```lm2
  image\gpu\sdl\glProgramUniform3i(input_program input_location input_v0 input_v1 input_v2)
  ```

  Source: [SDL_opengl_glext.h:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2262) · [LMX adapter: image.lm2:36832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36832) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90160557467ba305).

  **Further reading:** [DevDocs: glProgramUniform3i](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform3i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36744)

  **Call shape [`glProgramUniform3i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36744):**

  ```lm2
  image\gpu\sdl\glProgramUniform3i64ARB(input_program input_location input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:3752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3752) · [LMX adapter: image.lm2:36733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36733) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06f56cbef6110f5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3i64NV`](../../docs/core_catalog/bindings/image.lm2#L36696)

  **Call shape [`glProgramUniform3i64NV`](../../docs/core_catalog/bindings/image.lm2#L36696):**

  ```lm2
  image\gpu\sdl\glProgramUniform3i64NV(input_program input_location input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5885) · [LMX adapter: image.lm2:36685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36685) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_271f4a2f11d32aef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3i64vARB`](../../docs/core_catalog/bindings/image.lm2#L38203)

  **Call shape [`glProgramUniform3i64vARB`](../../docs/core_catalog/bindings/image.lm2#L38203):**

  ```lm2
  image\gpu\sdl\glProgramUniform3i64vARB(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3756) · [LMX adapter: image.lm2:38176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38176) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a251af5ba280e56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L38243)

  **Call shape [`glProgramUniform3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L38243):**

  ```lm2
  image\gpu\sdl\glProgramUniform3i64vNV(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5889) · [LMX adapter: image.lm2:38216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38216) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_416a6f479e0e2352).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3iEXT`](../../docs/core_catalog/bindings/image.lm2#L36851)

  **Call shape [`glProgramUniform3iEXT`](../../docs/core_catalog/bindings/image.lm2#L36851):**

  ```lm2
  image\gpu\sdl\glProgramUniform3iEXT(input_program input_location input_v0 input_v1 input_v2)
  ```

  Source: [SDL_opengl_glext.h:7470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7470) · [LMX adapter: image.lm2:36832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36832) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f0ceadd63f38ef55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3iv`](../../docs/core_catalog/bindings/image.lm2#L38141)

  **Call shape [`glProgramUniform3iv`](../../docs/core_catalog/bindings/image.lm2#L38141):**

  ```lm2
  image\gpu\sdl\glProgramUniform3iv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2263) · [LMX adapter: image.lm2:38088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38088) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4cfcad4663c3f70a).

  **Further reading:** [DevDocs: glProgramUniform3iv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform3iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L38151)

  **Call shape [`glProgramUniform3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L38151):**

  ```lm2
  image\gpu\sdl\glProgramUniform3ivEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7478) · [LMX adapter: image.lm2:38088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38088) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9407d0069586a79f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3ui`](../../docs/core_catalog/bindings/image.lm2#L38737)

  **Call shape [`glProgramUniform3ui`](../../docs/core_catalog/bindings/image.lm2#L38737):**

  ```lm2
  image\gpu\sdl\glProgramUniform3ui(input_program input_location input_v0 input_v1 input_v2)
  ```

  Source: [SDL_opengl_glext.h:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2268) · [LMX adapter: image.lm2:38726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38726) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39e8d3481a2f5255).

  **Further reading:** [DevDocs: glProgramUniform3ui](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform3ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38665)

  **Call shape [`glProgramUniform3ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38665):**

  ```lm2
  image\gpu\sdl\glProgramUniform3ui64ARB(input_program input_location input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:3760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3760) · [LMX adapter: image.lm2:38654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38654) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f1a9687f9f6bfb9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38617)

  **Call shape [`glProgramUniform3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38617):**

  ```lm2
  image\gpu\sdl\glProgramUniform3ui64NV(input_program input_location input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5893) · [LMX adapter: image.lm2:38606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38606) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0532803ce3302899).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L38371)

  **Call shape [`glProgramUniform3ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L38371):**

  ```lm2
  image\gpu\sdl\glProgramUniform3ui64vARB(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3764) · [LMX adapter: image.lm2:38344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38344) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe57dab130578863).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38449)

  **Call shape [`glProgramUniform3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38449):**

  ```lm2
  image\gpu\sdl\glProgramUniform3ui64vNV(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5897) · [LMX adapter: image.lm2:38422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38422) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fec63a731386fb09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38746)

  **Call shape [`glProgramUniform3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38746):**

  ```lm2
  image\gpu\sdl\glProgramUniform3uiEXT(input_program input_location input_v0 input_v1 input_v2)
  ```

  Source: [SDL_opengl_glext.h:7501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7501) · [LMX adapter: image.lm2:38726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38726) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0d66edaffffa4281).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3uiv`](../../docs/core_catalog/bindings/image.lm2#L38309)

  **Call shape [`glProgramUniform3uiv`](../../docs/core_catalog/bindings/image.lm2#L38309):**

  ```lm2
  image\gpu\sdl\glProgramUniform3uiv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2269) · [LMX adapter: image.lm2:38256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38256) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e4c1b6a3a86d289).

  **Further reading:** [DevDocs: glProgramUniform3uiv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform3uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L38319)

  **Call shape [`glProgramUniform3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L38319):**

  ```lm2
  image\gpu\sdl\glProgramUniform3uivEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7505) · [LMX adapter: image.lm2:38256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38256) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8b315a1425dba8a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4d`](../../docs/core_catalog/bindings/image.lm2#L36105)

  **Call shape [`glProgramUniform4d`](../../docs/core_catalog/bindings/image.lm2#L36105):**

  ```lm2
  image\gpu\sdl\glProgramUniform4d(input_program input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Source: [SDL_opengl_glext.h:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2274) · [LMX adapter: image.lm2:36093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36093) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_984c675af405f7ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4dEXT`](../../docs/core_catalog/bindings/image.lm2#L36121)

  **Call shape [`glProgramUniform4dEXT`](../../docs/core_catalog/bindings/image.lm2#L36121):**

  ```lm2
  image\gpu\sdl\glProgramUniform4dEXT(input_program input_location input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:7581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7581) · [LMX adapter: image.lm2:36109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36109) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_481cfad1056e26cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4dv`](../../docs/core_catalog/bindings/image.lm2#L37987)

  **Call shape [`glProgramUniform4dv`](../../docs/core_catalog/bindings/image.lm2#L37987):**

  ```lm2
  image\gpu\sdl\glProgramUniform4dv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2275) · [LMX adapter: image.lm2:37928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37928) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7904656d384e6152).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37995)

  **Call shape [`glProgramUniform4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37995):**

  ```lm2
  image\gpu\sdl\glProgramUniform4dvEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7585) · [LMX adapter: image.lm2:37928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37928) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a8bd40ec7340e33d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4f`](../../docs/core_catalog/bindings/image.lm2#L36588)

  **Call shape [`glProgramUniform4f`](../../docs/core_catalog/bindings/image.lm2#L36588):**

  ```lm2
  image\gpu\sdl\glProgramUniform4f(input_program input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Source: [SDL_opengl_glext.h:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2272) · [LMX adapter: image.lm2:36576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36576) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f83eda5d8eaf5014).

  **Further reading:** [DevDocs: glProgramUniform4f](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform4f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4fEXT`](../../docs/core_catalog/bindings/image.lm2#L36598)

  **Call shape [`glProgramUniform4fEXT`](../../docs/core_catalog/bindings/image.lm2#L36598):**

  ```lm2
  image\gpu\sdl\glProgramUniform4fEXT(input_program input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Source: [SDL_opengl_glext.h:7467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7467) · [LMX adapter: image.lm2:36576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36576) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_000e12a0ab051b57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4fv`](../../docs/core_catalog/bindings/image.lm2#L38073)

  **Call shape [`glProgramUniform4fv`](../../docs/core_catalog/bindings/image.lm2#L38073):**

  ```lm2
  image\gpu\sdl\glProgramUniform4fv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2273) · [LMX adapter: image.lm2:38000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38000) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c53a2b7c1cffbfb).

  **Further reading:** [DevDocs: glProgramUniform4fv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform4fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L38083)

  **Call shape [`glProgramUniform4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L38083):**

  ```lm2
  image\gpu\sdl\glProgramUniform4fvEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7475) · [LMX adapter: image.lm2:38000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38000) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c1e3a685c5ff04a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4i`](../../docs/core_catalog/bindings/image.lm2#L36867)

  **Call shape [`glProgramUniform4i`](../../docs/core_catalog/bindings/image.lm2#L36867):**

  ```lm2
  image\gpu\sdl\glProgramUniform4i(input_program input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Source: [SDL_opengl_glext.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2270) · [LMX adapter: image.lm2:36856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36856) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de7c4e02cda38c64).

  **Further reading:** [DevDocs: glProgramUniform4i](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform4i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36761)

  **Call shape [`glProgramUniform4i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36761):**

  ```lm2
  image\gpu\sdl\glProgramUniform4i64ARB(input_program input_location input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:3753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3753) · [LMX adapter: image.lm2:36749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36749) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fbd1316896615ace).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4i64NV`](../../docs/core_catalog/bindings/image.lm2#L36713)

  **Call shape [`glProgramUniform4i64NV`](../../docs/core_catalog/bindings/image.lm2#L36713):**

  ```lm2
  image\gpu\sdl\glProgramUniform4i64NV(input_program input_location input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:5886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5886) · [LMX adapter: image.lm2:36701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36701) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc455d84751af46f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4i64vARB`](../../docs/core_catalog/bindings/image.lm2#L38211)

  **Call shape [`glProgramUniform4i64vARB`](../../docs/core_catalog/bindings/image.lm2#L38211):**

  ```lm2
  image\gpu\sdl\glProgramUniform4i64vARB(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3757) · [LMX adapter: image.lm2:38176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38176) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_807b5d87f09ad3a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L38251)

  **Call shape [`glProgramUniform4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L38251):**

  ```lm2
  image\gpu\sdl\glProgramUniform4i64vNV(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5890) · [LMX adapter: image.lm2:38216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38216) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_924556c07ae6807f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4iEXT`](../../docs/core_catalog/bindings/image.lm2#L36877)

  **Call shape [`glProgramUniform4iEXT`](../../docs/core_catalog/bindings/image.lm2#L36877):**

  ```lm2
  image\gpu\sdl\glProgramUniform4iEXT(input_program input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Source: [SDL_opengl_glext.h:7471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7471) · [LMX adapter: image.lm2:36856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36856) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_daf2a420405f8432).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4iv`](../../docs/core_catalog/bindings/image.lm2#L38161)

  **Call shape [`glProgramUniform4iv`](../../docs/core_catalog/bindings/image.lm2#L38161):**

  ```lm2
  image\gpu\sdl\glProgramUniform4iv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2271) · [LMX adapter: image.lm2:38088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38088) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed0100764abef57b).

  **Further reading:** [DevDocs: glProgramUniform4iv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform4iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L38171)

  **Call shape [`glProgramUniform4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L38171):**

  ```lm2
  image\gpu\sdl\glProgramUniform4ivEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7479) · [LMX adapter: image.lm2:38088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38088) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aadfc68812b0c199).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4ui`](../../docs/core_catalog/bindings/image.lm2#L38763)

  **Call shape [`glProgramUniform4ui`](../../docs/core_catalog/bindings/image.lm2#L38763):**

  ```lm2
  image\gpu\sdl\glProgramUniform4ui(input_program input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Source: [SDL_opengl_glext.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2276) · [LMX adapter: image.lm2:38751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38751) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5043190ec7b37e81).

  **Further reading:** [DevDocs: glProgramUniform4ui](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform4ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38682)

  **Call shape [`glProgramUniform4ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38682):**

  ```lm2
  image\gpu\sdl\glProgramUniform4ui64ARB(input_program input_location input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:3761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3761) · [LMX adapter: image.lm2:38670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38670) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b97e3fab661bcfe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38634)

  **Call shape [`glProgramUniform4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38634):**

  ```lm2
  image\gpu\sdl\glProgramUniform4ui64NV(input_program input_location input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:5894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5894) · [LMX adapter: image.lm2:38622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38622) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ab8eddfe5e1ceb3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L38379)

  **Call shape [`glProgramUniform4ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L38379):**

  ```lm2
  image\gpu\sdl\glProgramUniform4ui64vARB(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3765) · [LMX adapter: image.lm2:38344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38344) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9e60e22cf55ea65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38457)

  **Call shape [`glProgramUniform4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38457):**

  ```lm2
  image\gpu\sdl\glProgramUniform4ui64vNV(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5898) · [LMX adapter: image.lm2:38422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38422) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acdb7ba3bae149ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38773)

  **Call shape [`glProgramUniform4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38773):**

  ```lm2
  image\gpu\sdl\glProgramUniform4uiEXT(input_program input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Source: [SDL_opengl_glext.h:7502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7502) · [LMX adapter: image.lm2:38751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38751) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3663568a7735c6c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4uiv`](../../docs/core_catalog/bindings/image.lm2#L38329)

  **Call shape [`glProgramUniform4uiv`](../../docs/core_catalog/bindings/image.lm2#L38329):**

  ```lm2
  image\gpu\sdl\glProgramUniform4uiv(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2277) · [LMX adapter: image.lm2:38256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38256) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bbf035ef0dadf18).

  **Further reading:** [DevDocs: glProgramUniform4uiv](https://devdocs.io/opengl~4/glprogramuniform.xhtml#glProgramUniform4uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniform4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L38339)

  **Call shape [`glProgramUniform4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L38339):**

  ```lm2
  image\gpu\sdl\glProgramUniform4uivEXT(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7506) · [LMX adapter: image.lm2:38256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38256) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_548bebad6b007022).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformHandleui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38526)

  **Call shape [`glProgramUniformHandleui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38526):**

  ```lm2
  image\gpu\sdl\glProgramUniformHandleui64ARB(input_program input_location input_value)
  ```

  Source: [SDL_opengl_glext.h:3239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3239) · [LMX adapter: image.lm2:38517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38517) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d70d0985589e79ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformHandleui64IMG`](../../docs/core_catalog/bindings/image.lm2#L38546)

  **Call shape [`glProgramUniformHandleui64IMG`](../../docs/core_catalog/bindings/image.lm2#L38546):**

  ```lm2
  image\gpu\sdl\glProgramUniformHandleui64IMG(input_program input_location input_value)
  ```

  Source: [SDL_opengles2_gl2ext.h:2391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2391) · [LMX adapter: image.lm2:38537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38537) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_70fe1b5ed5d52135).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformHandleui64NV`](../../docs/core_catalog/bindings/image.lm2#L38533)

  **Call shape [`glProgramUniformHandleui64NV`](../../docs/core_catalog/bindings/image.lm2#L38533):**

  ```lm2
  image\gpu\sdl\glProgramUniformHandleui64NV(input_program input_location input_value)
  ```

  Source: [SDL_opengl_glext.h:9907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9907) · [LMX adapter: image.lm2:38517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38517) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa43039d29269b1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformHandleui64vARB`](../../docs/core_catalog/bindings/image.lm2#L38394)

  **Call shape [`glProgramUniformHandleui64vARB`](../../docs/core_catalog/bindings/image.lm2#L38394):**

  ```lm2
  image\gpu\sdl\glProgramUniformHandleui64vARB(input_program input_location input_count input_values)
  ```

  Source: [SDL_opengl_glext.h:3240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3240) · [LMX adapter: image.lm2:38383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38383) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1eb37f372cf568dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformHandleui64vIMG`](../../docs/core_catalog/bindings/image.lm2#L38417)

  **Call shape [`glProgramUniformHandleui64vIMG`](../../docs/core_catalog/bindings/image.lm2#L38417):**

  ```lm2
  image\gpu\sdl\glProgramUniformHandleui64vIMG(input_program input_location input_count input_values)
  ```

  Source: [SDL_opengles2_gl2ext.h:2392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2392) · [LMX adapter: image.lm2:38406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38406) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_989774908cab2281).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformHandleui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38402)

  **Call shape [`glProgramUniformHandleui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38402):**

  ```lm2
  image\gpu\sdl\glProgramUniformHandleui64vNV(input_program input_location input_count input_values)
  ```

  Source: [SDL_opengl_glext.h:9908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9908) · [LMX adapter: image.lm2:38383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38383) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95f609bc73b85ee7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformui64NV`](../../docs/core_catalog/bindings/image.lm2#L38573)

  **Call shape [`glProgramUniformui64NV`](../../docs/core_catalog/bindings/image.lm2#L38573):**

  ```lm2
  image\gpu\sdl\glProgramUniformui64NV(input_program input_location input_value)
  ```

  Source: [SDL_opengl_glext.h:11403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11403) · [LMX adapter: image.lm2:38564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38564) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32cb47a3fe813005).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glProgramUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38465)

  **Call shape [`glProgramUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38465):**

  ```lm2
  image\gpu\sdl\glProgramUniformui64vNV(input_program input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:11404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11404) · [LMX adapter: image.lm2:38422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38422) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c742251519f2bfee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1d`](../../docs/core_catalog/bindings/image.lm2#L26775)

  **Call shape [`glUniform1d`](../../docs/core_catalog/bindings/image.lm2#L26775):**

  ```lm2
  image\gpu\sdl\glUniform1d(input_location input_x)
  ```

  <a id="worked-capi_d06d86cfc7cf423e"></a>
  **LMX example · `glUniform1d`**

  Count calls to `glUniform1d` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glUniform1d(location x)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:2062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2062) · [LMX adapter: image.lm2:26768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26768)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d06d86cfc7cf423e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L27950)

  **Call shape [`glUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L27950):**

  ```lm2
  image\gpu\sdl\glUniform1dv(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2066) · [LMX adapter: image.lm2:27941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27941) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_34092d30a30cde13).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1f`](../../docs/core_catalog/bindings/image.lm2#L27130)

  **Call shape [`glUniform1f`](../../docs/core_catalog/bindings/image.lm2#L27130):**

  ```lm2
  image\gpu\sdl\glUniform1f(input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1076) · [LMX adapter: image.lm2:27123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27123) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7ebf419005e5dbf).

  **Further reading:** [DevDocs: glUniform1f](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform1f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1fARB`](../../docs/core_catalog/bindings/image.lm2#L27136)

  **Call shape [`glUniform1fARB`](../../docs/core_catalog/bindings/image.lm2#L27136):**

  ```lm2
  image\gpu\sdl\glUniform1fARB(input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4461) · [LMX adapter: image.lm2:27123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27123) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eebcf684d813e668).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L27987)

  **Call shape [`glUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L27987):**

  ```lm2
  image\gpu\sdl\glUniform1fv(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1084) · [LMX adapter: image.lm2:27976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27976) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecdbe773dbbeaa3d).

  **Further reading:** [DevDocs: glUniform1fv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform1fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1fvARB`](../../docs/core_catalog/bindings/image.lm2#L27996)

  **Call shape [`glUniform1fvARB`](../../docs/core_catalog/bindings/image.lm2#L27996):**

  ```lm2
  image\gpu\sdl\glUniform1fvARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:4469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4469) · [LMX adapter: image.lm2:27976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27976) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ea7c1ffe1074a28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1i`](../../docs/core_catalog/bindings/image.lm2#L7120)

  **Call shape [`glUniform1i`](../../docs/core_catalog/bindings/image.lm2#L7120):**

  ```lm2
  image\gpu\sdl\glUniform1i(input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1080) · [LMX adapter: image.lm2:7114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7114) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_adfff1ee6104b460).

  **Further reading:** [DevDocs: glUniform1i](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform1i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L27244)

  **Call shape [`glUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L27244):**

  ```lm2
  image\gpu\sdl\glUniform1i64ARB(input_location input_x)
  ```

  Source: [SDL_opengl_glext.h:3730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3730) · [LMX adapter: image.lm2:27237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27237)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff103d06b877a234).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L27256)

  **Call shape [`glUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L27256):**

  ```lm2
  image\gpu\sdl\glUniform1i64NV(input_location input_x)
  ```

  Source: [SDL_opengl_glext.h:5865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5865) · [LMX adapter: image.lm2:27249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27249)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a5c0aea9b8b662d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L28143)

  **Call shape [`glUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L28143):**

  ```lm2
  image\gpu\sdl\glUniform1i64vARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3734) · [LMX adapter: image.lm2:28134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28134) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40bc8a8855d224f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L28178)

  **Call shape [`glUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L28178):**

  ```lm2
  image\gpu\sdl\glUniform1i64vNV(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5869) · [LMX adapter: image.lm2:28169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28169) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d5d67ec397d8ea9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1iARB`](../../docs/core_catalog/bindings/image.lm2#L7126)

  **Call shape [`glUniform1iARB`](../../docs/core_catalog/bindings/image.lm2#L7126):**

  ```lm2
  image\gpu\sdl\glUniform1iARB(input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:4465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4465) · [LMX adapter: image.lm2:7114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7114) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1911c1cc4f598c7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L28066)

  **Call shape [`glUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L28066):**

  ```lm2
  image\gpu\sdl\glUniform1iv(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1088) · [LMX adapter: image.lm2:28055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28055) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_645d17033ab2d88e).

  **Further reading:** [DevDocs: glUniform1iv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform1iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1ivARB`](../../docs/core_catalog/bindings/image.lm2#L28075)

  **Call shape [`glUniform1ivARB`](../../docs/core_catalog/bindings/image.lm2#L28075):**

  ```lm2
  image\gpu\sdl\glUniform1ivARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:4473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4473) · [LMX adapter: image.lm2:28055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28055) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ec5fd02cf7b84bf4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L28394)

  **Call shape [`glUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L28394):**

  ```lm2
  image\gpu\sdl\glUniform1ui(input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1543) · [LMX adapter: image.lm2:28387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28387) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e0220c548d1cec8f).

  **Further reading:** [DevDocs: glUniform1ui](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform1ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L28440)

  **Call shape [`glUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L28440):**

  ```lm2
  image\gpu\sdl\glUniform1ui64ARB(input_location input_x)
  ```

  Source: [SDL_opengl_glext.h:3738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3738) · [LMX adapter: image.lm2:28433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28433)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19bd1747f8d7509f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L28463)

  **Call shape [`glUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L28463):**

  ```lm2
  image\gpu\sdl\glUniform1ui64NV(input_location input_x)
  ```

  Source: [SDL_opengl_glext.h:5873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5873) · [LMX adapter: image.lm2:28456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28456)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f47af4b85ee414c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L28292)

  **Call shape [`glUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L28292):**

  ```lm2
  image\gpu\sdl\glUniform1ui64vARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3742) · [LMX adapter: image.lm2:28283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28283) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d0c8d4ae096fad93).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L28354)

  **Call shape [`glUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L28354):**

  ```lm2
  image\gpu\sdl\glUniform1ui64vNV(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5877) · [LMX adapter: image.lm2:28345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28345) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbe27bd9821bf752).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L28400)

  **Call shape [`glUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L28400):**

  ```lm2
  image\gpu\sdl\glUniform1uiEXT(input_location input_v0)
  ```

  Source: [SDL_opengl_glext.h:7908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7908) · [LMX adapter: image.lm2:28387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28387) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a0279a15d5986dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L28215)

  **Call shape [`glUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L28215):**

  ```lm2
  image\gpu\sdl\glUniform1uiv(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1547) · [LMX adapter: image.lm2:28204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28204) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57aad093ad3d102e).

  **Further reading:** [DevDocs: glUniform1uiv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform1uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L28224)

  **Call shape [`glUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L28224):**

  ```lm2
  image\gpu\sdl\glUniform1uivEXT(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7912) · [LMX adapter: image.lm2:28204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28204) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac460e089d78a355).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2d`](../../docs/core_catalog/bindings/image.lm2#L26788)

  **Call shape [`glUniform2d`](../../docs/core_catalog/bindings/image.lm2#L26788):**

  ```lm2
  image\gpu\sdl\glUniform2d(input_location input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:2063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2063) · [LMX adapter: image.lm2:26780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26780)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e16c01ae4e818cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L27957)

  **Call shape [`glUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L27957):**

  ```lm2
  image\gpu\sdl\glUniform2dv(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2067) · [LMX adapter: image.lm2:27941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27941) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8124d83f36ddcb44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2f`](../../docs/core_catalog/bindings/image.lm2#L27149)

  **Call shape [`glUniform2f`](../../docs/core_catalog/bindings/image.lm2#L27149):**

  ```lm2
  image\gpu\sdl\glUniform2f(input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1077) · [LMX adapter: image.lm2:27141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27141) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b76ad471906ba094).

  **Further reading:** [DevDocs: glUniform2f](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform2f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2fARB`](../../docs/core_catalog/bindings/image.lm2#L27156)

  **Call shape [`glUniform2fARB`](../../docs/core_catalog/bindings/image.lm2#L27156):**

  ```lm2
  image\gpu\sdl\glUniform2fARB(input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:4462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4462) · [LMX adapter: image.lm2:27141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27141) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e676acdfbdfb6789).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L28005)

  **Call shape [`glUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L28005):**

  ```lm2
  image\gpu\sdl\glUniform2fv(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1085) · [LMX adapter: image.lm2:27976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27976) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_258a23030a09d0c7).

  **Further reading:** [DevDocs: glUniform2fv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2fvARB`](../../docs/core_catalog/bindings/image.lm2#L28014)

  **Call shape [`glUniform2fvARB`](../../docs/core_catalog/bindings/image.lm2#L28014):**

  ```lm2
  image\gpu\sdl\glUniform2fvARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:4470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4470) · [LMX adapter: image.lm2:27976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27976) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4a9ea0f01d41cc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2i`](../../docs/core_catalog/bindings/image.lm2#L7137)

  **Call shape [`glUniform2i`](../../docs/core_catalog/bindings/image.lm2#L7137):**

  ```lm2
  image\gpu\sdl\glUniform2i(input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1081) · [LMX adapter: image.lm2:7130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7130) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58ae6e6a7a51a00d).

  **Further reading:** [DevDocs: glUniform2i](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform2i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L27311)

  **Call shape [`glUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L27311):**

  ```lm2
  image\gpu\sdl\glUniform2i64ARB(input_location input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:3731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3731) · [LMX adapter: image.lm2:27303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27303)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b63f4252b732336a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L27269)

  **Call shape [`glUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L27269):**

  ```lm2
  image\gpu\sdl\glUniform2i64NV(input_location input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5866) · [LMX adapter: image.lm2:27261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27261)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e554a33c3c5a40e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L28150)

  **Call shape [`glUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L28150):**

  ```lm2
  image\gpu\sdl\glUniform2i64vARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3735) · [LMX adapter: image.lm2:28134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28134) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a21155023e244dcc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L28185)

  **Call shape [`glUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L28185):**

  ```lm2
  image\gpu\sdl\glUniform2i64vNV(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5870) · [LMX adapter: image.lm2:28169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28169) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_331c056f802c3e28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2iARB`](../../docs/core_catalog/bindings/image.lm2#L7144)

  **Call shape [`glUniform2iARB`](../../docs/core_catalog/bindings/image.lm2#L7144):**

  ```lm2
  image\gpu\sdl\glUniform2iARB(input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:4466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4466) · [LMX adapter: image.lm2:7130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7130) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c17f5411dcc45d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L28084)

  **Call shape [`glUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L28084):**

  ```lm2
  image\gpu\sdl\glUniform2iv(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1089) · [LMX adapter: image.lm2:28055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28055) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3076f878117e34a).

  **Further reading:** [DevDocs: glUniform2iv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform2iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2ivARB`](../../docs/core_catalog/bindings/image.lm2#L28093)

  **Call shape [`glUniform2ivARB`](../../docs/core_catalog/bindings/image.lm2#L28093):**

  ```lm2
  image\gpu\sdl\glUniform2ivARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:4474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4474) · [LMX adapter: image.lm2:28055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28055) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12131d6b1b073792).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L28560)

  **Call shape [`glUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L28560):**

  ```lm2
  image\gpu\sdl\glUniform2ui(input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1544) · [LMX adapter: image.lm2:28552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28552) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_760b239b050d5a7a).

  **Further reading:** [DevDocs: glUniform2ui](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform2ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L28518)

  **Call shape [`glUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L28518):**

  ```lm2
  image\gpu\sdl\glUniform2ui64ARB(input_location input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3739) · [LMX adapter: image.lm2:28510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28510)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54fc4e961ec93b4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L28476)

  **Call shape [`glUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L28476):**

  ```lm2
  image\gpu\sdl\glUniform2ui64NV(input_location input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:5874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5874) · [LMX adapter: image.lm2:28468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28468)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1bfb01fbbac6bfe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L28299)

  **Call shape [`glUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L28299):**

  ```lm2
  image\gpu\sdl\glUniform2ui64vARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3743) · [LMX adapter: image.lm2:28283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28283) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_766eb468b0f90192).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L28361)

  **Call shape [`glUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L28361):**

  ```lm2
  image\gpu\sdl\glUniform2ui64vNV(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5878) · [LMX adapter: image.lm2:28345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28345) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a562be31c72d1621).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L28567)

  **Call shape [`glUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L28567):**

  ```lm2
  image\gpu\sdl\glUniform2uiEXT(input_location input_v0 input_v1)
  ```

  Source: [SDL_opengl_glext.h:7909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7909) · [LMX adapter: image.lm2:28552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28552) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0c93fa08641dfb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L28233)

  **Call shape [`glUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L28233):**

  ```lm2
  image\gpu\sdl\glUniform2uiv(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1548) · [LMX adapter: image.lm2:28204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28204) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5da6e54edf273255).

  **Further reading:** [DevDocs: glUniform2uiv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform2uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L28242)

  **Call shape [`glUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L28242):**

  ```lm2
  image\gpu\sdl\glUniform2uivEXT(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7913) · [LMX adapter: image.lm2:28204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28204) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3027e54ec6299b06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3d`](../../docs/core_catalog/bindings/image.lm2#L26814)

  **Call shape [`glUniform3d`](../../docs/core_catalog/bindings/image.lm2#L26814):**

  ```lm2
  image\gpu\sdl\glUniform3d(input_location input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:2064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2064) · [LMX adapter: image.lm2:26805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26805)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc0008f9c28ab042).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L27964)

  **Call shape [`glUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L27964):**

  ```lm2
  image\gpu\sdl\glUniform3dv(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2068) · [LMX adapter: image.lm2:27941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27941) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_51ef3da8d8308d0a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3f`](../../docs/core_catalog/bindings/image.lm2#L27182)

  **Call shape [`glUniform3f`](../../docs/core_catalog/bindings/image.lm2#L27182):**

  ```lm2
  image\gpu\sdl\glUniform3f(input_location input_v0 input_v1 input_v2)
  ```

  Source: [SDL_opengl_glext.h:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1078) · [LMX adapter: image.lm2:27173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27173) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_953bbd1db92e903a).

  **Further reading:** [DevDocs: glUniform3f](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform3f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3fARB`](../../docs/core_catalog/bindings/image.lm2#L27190)

  **Call shape [`glUniform3fARB`](../../docs/core_catalog/bindings/image.lm2#L27190):**

  ```lm2
  image\gpu\sdl\glUniform3fARB(input_location input_v0 input_v1 input_v2)
  ```

  Source: [SDL_opengl_glext.h:4463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4463) · [LMX adapter: image.lm2:27173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27173) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_606dc3f07489b640).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3fv`](../../docs/core_catalog/bindings/image.lm2#L28023)

  **Call shape [`glUniform3fv`](../../docs/core_catalog/bindings/image.lm2#L28023):**

  ```lm2
  image\gpu\sdl\glUniform3fv(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1086) · [LMX adapter: image.lm2:27976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27976) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25822df8c065f951).

  **Further reading:** [DevDocs: glUniform3fv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3fvARB`](../../docs/core_catalog/bindings/image.lm2#L28032)

  **Call shape [`glUniform3fvARB`](../../docs/core_catalog/bindings/image.lm2#L28032):**

  ```lm2
  image\gpu\sdl\glUniform3fvARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:4471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4471) · [LMX adapter: image.lm2:27976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27976) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ab5c5b487bb8160).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3i`](../../docs/core_catalog/bindings/image.lm2#L7156)

  **Call shape [`glUniform3i`](../../docs/core_catalog/bindings/image.lm2#L7156):**

  ```lm2
  image\gpu\sdl\glUniform3i(input_location input_v0 input_v1 input_v2)
  ```

  Source: [SDL_opengl_glext.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1082) · [LMX adapter: image.lm2:7148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7148) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e0fd4b4ae93bddf).

  **Further reading:** [DevDocs: glUniform3i](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform3i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3i64ARB`](../../docs/core_catalog/bindings/image.lm2#L27325)

  **Call shape [`glUniform3i64ARB`](../../docs/core_catalog/bindings/image.lm2#L27325):**

  ```lm2
  image\gpu\sdl\glUniform3i64ARB(input_location input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:3732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3732) · [LMX adapter: image.lm2:27316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27316)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78df6599f6c8dff1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3i64NV`](../../docs/core_catalog/bindings/image.lm2#L27283)

  **Call shape [`glUniform3i64NV`](../../docs/core_catalog/bindings/image.lm2#L27283):**

  ```lm2
  image\gpu\sdl\glUniform3i64NV(input_location input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5867) · [LMX adapter: image.lm2:27274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27274)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ddc09fc6d4e15ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3i64vARB`](../../docs/core_catalog/bindings/image.lm2#L28157)

  **Call shape [`glUniform3i64vARB`](../../docs/core_catalog/bindings/image.lm2#L28157):**

  ```lm2
  image\gpu\sdl\glUniform3i64vARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3736) · [LMX adapter: image.lm2:28134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28134) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f74728b9b200f12e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L28192)

  **Call shape [`glUniform3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L28192):**

  ```lm2
  image\gpu\sdl\glUniform3i64vNV(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5871) · [LMX adapter: image.lm2:28169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28169) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1c05c4c7731450e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3iARB`](../../docs/core_catalog/bindings/image.lm2#L7164)

  **Call shape [`glUniform3iARB`](../../docs/core_catalog/bindings/image.lm2#L7164):**

  ```lm2
  image\gpu\sdl\glUniform3iARB(input_location input_v0 input_v1 input_v2)
  ```

  Source: [SDL_opengl_glext.h:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4467) · [LMX adapter: image.lm2:7148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7148) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2936b5929303564).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3iv`](../../docs/core_catalog/bindings/image.lm2#L28102)

  **Call shape [`glUniform3iv`](../../docs/core_catalog/bindings/image.lm2#L28102):**

  ```lm2
  image\gpu\sdl\glUniform3iv(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1090) · [LMX adapter: image.lm2:28055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28055) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e659778ea92dd2da).

  **Further reading:** [DevDocs: glUniform3iv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform3iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3ivARB`](../../docs/core_catalog/bindings/image.lm2#L28111)

  **Call shape [`glUniform3ivARB`](../../docs/core_catalog/bindings/image.lm2#L28111):**

  ```lm2
  image\gpu\sdl\glUniform3ivARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:4475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4475) · [LMX adapter: image.lm2:28055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28055) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c0bb7d8ceda7fc1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3ui`](../../docs/core_catalog/bindings/image.lm2#L28581)

  **Call shape [`glUniform3ui`](../../docs/core_catalog/bindings/image.lm2#L28581):**

  ```lm2
  image\gpu\sdl\glUniform3ui(input_location input_v0 input_v1 input_v2)
  ```

  Source: [SDL_opengl_glext.h:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1545) · [LMX adapter: image.lm2:28572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28572) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a95192749c1c036).

  **Further reading:** [DevDocs: glUniform3ui](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform3ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L28532)

  **Call shape [`glUniform3ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L28532):**

  ```lm2
  image\gpu\sdl\glUniform3ui64ARB(input_location input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:3740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3740) · [LMX adapter: image.lm2:28523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28523)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a47bfdb3c2ac0ac3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L28490)

  **Call shape [`glUniform3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L28490):**

  ```lm2
  image\gpu\sdl\glUniform3ui64NV(input_location input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:5875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5875) · [LMX adapter: image.lm2:28481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28481)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3124f9d0b154c559).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L28306)

  **Call shape [`glUniform3ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L28306):**

  ```lm2
  image\gpu\sdl\glUniform3ui64vARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3744) · [LMX adapter: image.lm2:28283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28283) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3ae3e4f583b1d92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L28368)

  **Call shape [`glUniform3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L28368):**

  ```lm2
  image\gpu\sdl\glUniform3ui64vNV(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5879) · [LMX adapter: image.lm2:28345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28345) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f69ca8b2fd80d587).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L28589)

  **Call shape [`glUniform3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L28589):**

  ```lm2
  image\gpu\sdl\glUniform3uiEXT(input_location input_v0 input_v1 input_v2)
  ```

  Source: [SDL_opengl_glext.h:7910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7910) · [LMX adapter: image.lm2:28572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28572) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_394edf82b38dc6bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3uiv`](../../docs/core_catalog/bindings/image.lm2#L28251)

  **Call shape [`glUniform3uiv`](../../docs/core_catalog/bindings/image.lm2#L28251):**

  ```lm2
  image\gpu\sdl\glUniform3uiv(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1549) · [LMX adapter: image.lm2:28204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28204) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db5ad1e86541dd83).

  **Further reading:** [DevDocs: glUniform3uiv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform3uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L28260)

  **Call shape [`glUniform3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L28260):**

  ```lm2
  image\gpu\sdl\glUniform3uivEXT(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7914) · [LMX adapter: image.lm2:28204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28204) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac0c89fa06110bbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4d`](../../docs/core_catalog/bindings/image.lm2#L26829)

  **Call shape [`glUniform4d`](../../docs/core_catalog/bindings/image.lm2#L26829):**

  ```lm2
  image\gpu\sdl\glUniform4d(input_location input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2065) · [LMX adapter: image.lm2:26819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26819)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5de37cec0cb0950).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4dv`](../../docs/core_catalog/bindings/image.lm2#L27971)

  **Call shape [`glUniform4dv`](../../docs/core_catalog/bindings/image.lm2#L27971):**

  ```lm2
  image\gpu\sdl\glUniform4dv(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2069) · [LMX adapter: image.lm2:27941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27941) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8b819e4f35ea6567).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4f`](../../docs/core_catalog/bindings/image.lm2#L27205)

  **Call shape [`glUniform4f`](../../docs/core_catalog/bindings/image.lm2#L27205):**

  ```lm2
  image\gpu\sdl\glUniform4f(input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Source: [SDL_opengl_glext.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1079) · [LMX adapter: image.lm2:27195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27195) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acae80b7828832c2).

  **Further reading:** [DevDocs: glUniform4f](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform4f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4fARB`](../../docs/core_catalog/bindings/image.lm2#L27214)

  **Call shape [`glUniform4fARB`](../../docs/core_catalog/bindings/image.lm2#L27214):**

  ```lm2
  image\gpu\sdl\glUniform4fARB(input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Source: [SDL_opengl_glext.h:4464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4464) · [LMX adapter: image.lm2:27195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27195) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce93fa968f001d9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4fv`](../../docs/core_catalog/bindings/image.lm2#L28041)

  **Call shape [`glUniform4fv`](../../docs/core_catalog/bindings/image.lm2#L28041):**

  ```lm2
  image\gpu\sdl\glUniform4fv(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1087) · [LMX adapter: image.lm2:27976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27976) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dd27ef01899cc236).

  **Further reading:** [DevDocs: glUniform4fv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform4fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4fvARB`](../../docs/core_catalog/bindings/image.lm2#L28050)

  **Call shape [`glUniform4fvARB`](../../docs/core_catalog/bindings/image.lm2#L28050):**

  ```lm2
  image\gpu\sdl\glUniform4fvARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:4472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4472) · [LMX adapter: image.lm2:27976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27976) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_628142a39626d7d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4i`](../../docs/core_catalog/bindings/image.lm2#L7177)

  **Call shape [`glUniform4i`](../../docs/core_catalog/bindings/image.lm2#L7177):**

  ```lm2
  image\gpu\sdl\glUniform4i(input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Source: [SDL_opengl_glext.h:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1083) · [LMX adapter: image.lm2:7168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7168) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eca0ec73394edbd5).

  **Further reading:** [DevDocs: glUniform4i](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform4i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4i64ARB`](../../docs/core_catalog/bindings/image.lm2#L27340)

  **Call shape [`glUniform4i64ARB`](../../docs/core_catalog/bindings/image.lm2#L27340):**

  ```lm2
  image\gpu\sdl\glUniform4i64ARB(input_location input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:3733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3733) · [LMX adapter: image.lm2:27330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27330)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_609fa41e55d1d10d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4i64NV`](../../docs/core_catalog/bindings/image.lm2#L27298)

  **Call shape [`glUniform4i64NV`](../../docs/core_catalog/bindings/image.lm2#L27298):**

  ```lm2
  image\gpu\sdl\glUniform4i64NV(input_location input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:5868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5868) · [LMX adapter: image.lm2:27288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27288)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea27f7df91a5f2be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4i64vARB`](../../docs/core_catalog/bindings/image.lm2#L28164)

  **Call shape [`glUniform4i64vARB`](../../docs/core_catalog/bindings/image.lm2#L28164):**

  ```lm2
  image\gpu\sdl\glUniform4i64vARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3737) · [LMX adapter: image.lm2:28134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28134) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7f898afafb7366e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L28199)

  **Call shape [`glUniform4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L28199):**

  ```lm2
  image\gpu\sdl\glUniform4i64vNV(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5872) · [LMX adapter: image.lm2:28169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28169) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a84f3ac7c8aef170).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4iARB`](../../docs/core_catalog/bindings/image.lm2#L7186)

  **Call shape [`glUniform4iARB`](../../docs/core_catalog/bindings/image.lm2#L7186):**

  ```lm2
  image\gpu\sdl\glUniform4iARB(input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Source: [SDL_opengl_glext.h:4468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4468) · [LMX adapter: image.lm2:7168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7168) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_986d0ad8f1b3bdd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4iv`](../../docs/core_catalog/bindings/image.lm2#L28120)

  **Call shape [`glUniform4iv`](../../docs/core_catalog/bindings/image.lm2#L28120):**

  ```lm2
  image\gpu\sdl\glUniform4iv(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1091) · [LMX adapter: image.lm2:28055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28055) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e295950af4f2cbac).

  **Further reading:** [DevDocs: glUniform4iv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform4iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4ivARB`](../../docs/core_catalog/bindings/image.lm2#L28129)

  **Call shape [`glUniform4ivARB`](../../docs/core_catalog/bindings/image.lm2#L28129):**

  ```lm2
  image\gpu\sdl\glUniform4ivARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:4476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4476) · [LMX adapter: image.lm2:28055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28055) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_621cd0510ca514c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4ui`](../../docs/core_catalog/bindings/image.lm2#L28604)

  **Call shape [`glUniform4ui`](../../docs/core_catalog/bindings/image.lm2#L28604):**

  ```lm2
  image\gpu\sdl\glUniform4ui(input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Source: [SDL_opengl_glext.h:1546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1546) · [LMX adapter: image.lm2:28594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28594) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c88bfb3db2004066).

  **Further reading:** [DevDocs: glUniform4ui](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform4ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L28547)

  **Call shape [`glUniform4ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L28547):**

  ```lm2
  image\gpu\sdl\glUniform4ui64ARB(input_location input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:3741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3741) · [LMX adapter: image.lm2:28537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28537)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0883894a9fdd6079).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L28505)

  **Call shape [`glUniform4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L28505):**

  ```lm2
  image\gpu\sdl\glUniform4ui64NV(input_location input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:5876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5876) · [LMX adapter: image.lm2:28495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28495)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09364340b3906922).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L28313)

  **Call shape [`glUniform4ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L28313):**

  ```lm2
  image\gpu\sdl\glUniform4ui64vARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3745) · [LMX adapter: image.lm2:28283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28283) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b2aa9c68f21d19fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L28375)

  **Call shape [`glUniform4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L28375):**

  ```lm2
  image\gpu\sdl\glUniform4ui64vNV(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:5880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5880) · [LMX adapter: image.lm2:28345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28345) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3019cd9641d645e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L28613)

  **Call shape [`glUniform4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L28613):**

  ```lm2
  image\gpu\sdl\glUniform4uiEXT(input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Source: [SDL_opengl_glext.h:7911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7911) · [LMX adapter: image.lm2:28594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28594) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e29ab3319b8aa5e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4uiv`](../../docs/core_catalog/bindings/image.lm2#L28269)

  **Call shape [`glUniform4uiv`](../../docs/core_catalog/bindings/image.lm2#L28269):**

  ```lm2
  image\gpu\sdl\glUniform4uiv(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1550) · [LMX adapter: image.lm2:28204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28204) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68cd0eff6a48415a).

  **Further reading:** [DevDocs: glUniform4uiv](https://devdocs.io/opengl~4/gluniform.xhtml#glUniform4uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniform4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L28278)

  **Call shape [`glUniform4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L28278):**

  ```lm2
  image\gpu\sdl\glUniform4uivEXT(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:7915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7915) · [LMX adapter: image.lm2:28204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28204) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b409a378a441483e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L38492)

  **Call shape [`glUniformBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L38492):**

  ```lm2
  image\gpu\sdl\glUniformBufferEXT(input_program input_location input_buffer)
  ```

  Source: [SDL_opengl_glext.h:6813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6813) · [LMX adapter: image.lm2:38483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38483) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a702bfddd837f71).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformHandleui64ARB`](../../docs/core_catalog/bindings/image.lm2#L28412)

  **Call shape [`glUniformHandleui64ARB`](../../docs/core_catalog/bindings/image.lm2#L28412):**

  ```lm2
  image\gpu\sdl\glUniformHandleui64ARB(input_location input_value)
  ```

  Source: [SDL_opengl_glext.h:3237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3237) · [LMX adapter: image.lm2:28405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28405)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_398df7808392bfe5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformHandleui64IMG`](../../docs/core_catalog/bindings/image.lm2#L28429)

  **Call shape [`glUniformHandleui64IMG`](../../docs/core_catalog/bindings/image.lm2#L28429):**

  ```lm2
  image\gpu\sdl\glUniformHandleui64IMG(input_location input_value)
  ```

  Source: [SDL_opengles2_gl2ext.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2389) · [LMX adapter: image.lm2:28422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28422)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7c9973827616832).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformHandleui64NV`](../../docs/core_catalog/bindings/image.lm2#L28418)

  **Call shape [`glUniformHandleui64NV`](../../docs/core_catalog/bindings/image.lm2#L28418):**

  ```lm2
  image\gpu\sdl\glUniformHandleui64NV(input_location input_value)
  ```

  Source: [SDL_opengl_glext.h:9905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9905) · [LMX adapter: image.lm2:28405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28405)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0e3074c49fd431f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformHandleui64vARB`](../../docs/core_catalog/bindings/image.lm2#L28320)

  **Call shape [`glUniformHandleui64vARB`](../../docs/core_catalog/bindings/image.lm2#L28320):**

  ```lm2
  image\gpu\sdl\glUniformHandleui64vARB(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:3238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3238) · [LMX adapter: image.lm2:28283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28283)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a7f0bfe1ac09ee2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformHandleui64vIMG`](../../docs/core_catalog/bindings/image.lm2#L28340)

  **Call shape [`glUniformHandleui64vIMG`](../../docs/core_catalog/bindings/image.lm2#L28340):**

  ```lm2
  image\gpu\sdl\glUniformHandleui64vIMG(input_location input_count input_value)
  ```

  Source: [SDL_opengles2_gl2ext.h:2390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2390) · [LMX adapter: image.lm2:28331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28331)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a137c5a9863a7ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformHandleui64vNV`](../../docs/core_catalog/bindings/image.lm2#L28327)

  **Call shape [`glUniformHandleui64vNV`](../../docs/core_catalog/bindings/image.lm2#L28327):**

  ```lm2
  image\gpu\sdl\glUniformHandleui64vNV(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:9906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9906) · [LMX adapter: image.lm2:28283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28283)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24ee81efc2052449).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformSubroutinesuiv`](../../docs/core_catalog/bindings/image.lm2#L22451)

  **Call shape [`glUniformSubroutinesuiv`](../../docs/core_catalog/bindings/image.lm2#L22451):**

  ```lm2
  image\gpu\sdl\glUniformSubroutinesuiv(input_shadertype input_count input_indices)
  ```

  Source: [SDL_opengl_glext.h:2085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2085) · [LMX adapter: image.lm2:22439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22439) · [glUniformSubroutines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniformSubroutines.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c083af4c4a935335).

  **Further reading:** [DevDocs: glUniformSubroutinesuiv](https://devdocs.io/opengl~4/gluniformsubroutines.xhtml#glUniformSubroutinesuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformui64NV`](../../docs/core_catalog/bindings/image.lm2#L28452)

  **Call shape [`glUniformui64NV`](../../docs/core_catalog/bindings/image.lm2#L28452):**

  ```lm2
  image\gpu\sdl\glUniformui64NV(input_location input_value)
  ```

  Source: [SDL_opengl_glext.h:11401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11401) · [LMX adapter: image.lm2:28445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28445)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a99b76077edf7574).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L28382)

  **Call shape [`glUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L28382):**

  ```lm2
  image\gpu\sdl\glUniformui64vNV(input_location input_count input_value)
  ```

  Source: [SDL_opengl_glext.h:11402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11402) · [LMX adapter: image.lm2:28345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28345)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4487d77ca98a517a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\scb_apply_uniforms`](../../docs/core_catalog/bindings/image.lm2#L56160)

  record apply uniforms command

  **Call shape [`scb_apply_uniforms`](../../docs/core_catalog/bindings/image.lm2#L56160):**

  ```lm2
  image\gpu\sokol\scb_apply_uniforms(input_cb input_ub_slot input_data)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1384) · [LMX adapter: image.lm2:56151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56151)

  Source: [sokol_cmdbuf.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-429) · [LMX adapter: image.lm2:56151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56151) · [sokol_cmdbuf.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-430) · [LMX adapter: image.lm2:56151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56151)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_0b23ca2b2e7d7f79).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_apply_uniforms`](../../docs/core_catalog/bindings/image.lm2#L55941)

  **Call shape [`sg_apply_uniforms`](../../docs/core_catalog/bindings/image.lm2#L55941):**

  ```lm2
  image\gpu\sokol\sg_apply_uniforms(input_ub_slot input_data)
  ```

  **Implementation in header:** [sokol_gfx.h:29711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29711) · [LMX adapter: image.lm2:55935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55935)

  Source: [sokol_gfx.h:6318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6318) · [LMX adapter: image.lm2:55935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55935) · [sokol_gfx.h:6318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6318) · [LMX adapter: image.lm2:55935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55935)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1f513f20dc749dec).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6318 (sokol: sg_apply_uniforms)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6318) · [LMX adapter: image.lm2:55935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55935)

<a id="family-shaders-program-storage"></a>
### Program loading and residency

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `shader`, `programs` | Shader, linked program or pipeline. Attach/Detach takes a program and shader; Use selects the program for subsequent commands. |
| `pEntryPoint`, `pConstantIndex`, `pConstantValue`, `numSpecializationConstants` | SPIR-V entry point and parallel specialization-constant ID/value arrays with count. |
| `n` | Object count/list capacity and output GPU-residency flags. |

- [`image\gpu\glRequestResidentProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L29959)

  **Call shape [`glRequestResidentProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L29959):**

  ```lm2
  image\gpu\sdl\glRequestResidentProgramsNV(input_n input_programs)
  ```

  <a id="worked-capi_170fc4990ec6d6cb"></a>
  **LMX example · `glRequestResidentProgramsNV`**

  Count calls to `glRequestResidentProgramsNV` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glRequestResidentProgramsNV(n programs)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:12104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12104) · [LMX adapter: image.lm2:29940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29940) · [gl.xml:22778](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_170fc4990ec6d6cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSpecializeShader`](../../docs/core_catalog/bindings/image.lm2#L42626)

  **Call shape [`glSpecializeShader`](../../docs/core_catalog/bindings/image.lm2#L42626):**

  ```lm2
  image\gpu\sdl\glSpecializeShader(input_shader input_pEntryPoint input_numSpecializationConstants input_pConstantIndex input_pConstantValue)
  ```

  Source: [SDL_opengl_glext.h:3171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3171) · [LMX adapter: image.lm2:42614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42614) · [gl.xml:23546](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23546)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9defd32a66ec1c31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSpecializeShaderARB`](../../docs/core_catalog/bindings/image.lm2#L42635)

  **Call shape [`glSpecializeShaderARB`](../../docs/core_catalog/bindings/image.lm2#L42635):**

  ```lm2
  image\gpu\sdl\glSpecializeShaderARB(input_shader input_pEntryPoint input_numSpecializationConstants input_pConstantIndex input_pConstantValue)
  ```

  Source: [SDL_opengl_glext.h:3672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3672) · [LMX adapter: image.lm2:42614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42614) · [gl.xml:23554](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23554)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2e402b09ecdafc4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-shaders-program-params"></a>
### Extension-program parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Program, parameter category/index, binding index or parameter-word index. |
| `limit` | Maximum number of vertices the program can produce. |

- [`image\gpu\glProgramVertexLimitNV`](../../docs/core_catalog/bindings/image.lm2#L18765)

  **Call shape [`glProgramVertexLimitNV`](../../docs/core_catalog/bindings/image.lm2#L18765):**

  ```lm2
  image\gpu\sdl\glProgramVertexLimitNV(input_target input_limit)
  ```

  <a id="worked-capi_9652e5b745440b7a"></a>
  **LMX example · `glProgramVertexLimitNV`**

  Count calls to `glProgramVertexLimitNV` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glProgramVertexLimitNV(target limit)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:10413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10413) · [LMX adapter: image.lm2:18758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18758) · [gl.xml:22071](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22071)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9652e5b745440b7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-shaders-components"></a>
### Value components and swizzles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `res`, `in` | Result register, source and component index to extract/insert. |
| `outX`, `outY`, `outZ`, `outW` | Source-component selectors for result X/Y/Z/W. |
| `index`, `swizzlex`, `swizzley`, `swizzlez`, `swizzlew` | Viewport index and permutation/signs of its four coordinates. |

- [`image\gpu\glSwizzleEXT`](../../docs/core_catalog/bindings/image.lm2#L40901)

  **Call shape [`glSwizzleEXT`](../../docs/core_catalog/bindings/image.lm2#L40901):**

  ```lm2
  image\gpu\sdl\glSwizzleEXT(input_res input_in input_outX input_outY input_outZ input_outW)
  ```

  Source: [SDL_opengl_glext.h:9293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9293) · [LMX adapter: image.lm2:40890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40890) · [gl.xml:23755](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23755)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2fa9f5c62ed9ca66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glViewportSwizzleNV`](../../docs/core_catalog/bindings/image.lm2#L31502)

  **Call shape [`glViewportSwizzleNV`](../../docs/core_catalog/bindings/image.lm2#L31502):**

  ```lm2
  image\gpu\sdl\glViewportSwizzleNV(input_index input_swizzlex input_swizzley input_swizzlez input_swizzlew)
  ```

  <a id="worked-capi_9714d42c8d32bca2"></a>
  **LMX example · `glViewportSwizzleNV`**

  Count calls to `glViewportSwizzleNV` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glViewportSwizzleNV(index swizzlex swizzley swizzlez swizzlew)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:12249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12249) · [LMX adapter: image.lm2:31492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31492) · [gl.xml:29227](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29227)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9714d42c8d32bca2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-shaders-variants"></a>
### Constants and variant inputs

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `dst` | Constant or variant-input identifier. |
| `type`, `value`, `addr` | Component type and value array, or output storage for a data address. |
| `buffer`, `offset`, `stride` | Buffer, initial offset and record stride in bytes. |

- [`image\gpu\glSetFragmentShaderConstantATI`](../../docs/core_catalog/bindings/image.lm2#L42804)

  **Call shape [`glSetFragmentShaderConstantATI`](../../docs/core_catalog/bindings/image.lm2#L42804):**

  ```lm2
  image\gpu\sdl\glSetFragmentShaderConstantATI(input_dst input_value)
  ```

  Source: [SDL_opengl_glext.h:6517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6517) · [LMX adapter: image.lm2:42797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42797) · [gl.xml:23411](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23411)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48b6b4629ddc2154).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSetInvariantEXT`](../../docs/core_catalog/bindings/image.lm2#L33764)

  **Call shape [`glSetInvariantEXT`](../../docs/core_catalog/bindings/image.lm2#L33764):**

  ```lm2
  image\gpu\sdl\glSetInvariantEXT(input_id input_type input_addr)
  ```

  Source: [SDL_opengl_glext.h:9298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9298) · [LMX adapter: image.lm2:33755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33755) · [gl.xml:23416](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23416)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42d629941ff8ab89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSetLocalConstantEXT`](../../docs/core_catalog/bindings/image.lm2#L33771)

  **Call shape [`glSetLocalConstantEXT`](../../docs/core_catalog/bindings/image.lm2#L33771):**

  ```lm2
  image\gpu\sdl\glSetLocalConstantEXT(input_id input_type input_addr)
  ```

  Source: [SDL_opengl_glext.h:9299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9299) · [LMX adapter: image.lm2:33755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33755) · [gl.xml:23422](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23422)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_890f2eb71fedeab5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVariantArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L33021)

  **Call shape [`glVariantArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L33021):**

  ```lm2
  image\gpu\sdl\glVariantArrayObjectATI(input_id input_type input_stride input_buffer input_offset)
  ```

  Source: [SDL_opengl_glext.h:6643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6643) · [LMX adapter: image.lm2:33009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33009) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dcf43400f79b025d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVariantPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L33585)

  **Call shape [`glVariantPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L33585):**

  ```lm2
  image\gpu\sdl\glVariantPointerEXT(input_id input_type input_stride input_addr)
  ```

  Source: [SDL_opengl_glext.h:9308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9308) · [LMX adapter: image.lm2:33574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33574) · [gl.xml:26773](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26773)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e594e29f9d0fd4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVariantbvEXT`](../../docs/core_catalog/bindings/image.lm2#L42484)

  **Call shape [`glVariantbvEXT`](../../docs/core_catalog/bindings/image.lm2#L42484):**

  ```lm2
  image\gpu\sdl\glVariantbvEXT(input_id input_addr)
  ```

  <a id="worked-capi_9989391b43226bee"></a>
  **LMX example · `glVariantbvEXT`**

  Count calls to `glVariantbvEXT` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glVariantbvEXT(id addr)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:9300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9300) · [LMX adapter: image.lm2:42477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42477) · [gl.xml:26780](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26780)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9989391b43226bee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVariantdvEXT`](../../docs/core_catalog/bindings/image.lm2#L42647)

  **Call shape [`glVariantdvEXT`](../../docs/core_catalog/bindings/image.lm2#L42647):**

  ```lm2
  image\gpu\sdl\glVariantdvEXT(input_id input_addr)
  ```

  Source: [SDL_opengl_glext.h:9304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9304) · [LMX adapter: image.lm2:42640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42640) · [gl.xml:26785](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26785)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b891c197b016159).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVariantfvEXT`](../../docs/core_catalog/bindings/image.lm2#L42815)

  **Call shape [`glVariantfvEXT`](../../docs/core_catalog/bindings/image.lm2#L42815):**

  ```lm2
  image\gpu\sdl\glVariantfvEXT(input_id input_addr)
  ```

  Source: [SDL_opengl_glext.h:9303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9303) · [LMX adapter: image.lm2:42808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42808) · [gl.xml:26790](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26790)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_065a954e296740c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVariantivEXT`](../../docs/core_catalog/bindings/image.lm2#L42972)

  **Call shape [`glVariantivEXT`](../../docs/core_catalog/bindings/image.lm2#L42972):**

  ```lm2
  image\gpu\sdl\glVariantivEXT(input_id input_addr)
  ```

  Source: [SDL_opengl_glext.h:9302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9302) · [LMX adapter: image.lm2:42965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42965) · [gl.xml:26795](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26795)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1809cdb7d7a707a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVariantsvEXT`](../../docs/core_catalog/bindings/image.lm2#L43149)

  **Call shape [`glVariantsvEXT`](../../docs/core_catalog/bindings/image.lm2#L43149):**

  ```lm2
  image\gpu\sdl\glVariantsvEXT(input_id input_addr)
  ```

  Source: [SDL_opengl_glext.h:9301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9301) · [LMX adapter: image.lm2:43142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43142) · [gl.xml:26800](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26800)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_755dad40e3086bb8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVariantubvEXT`](../../docs/core_catalog/bindings/image.lm2#L43278)

  **Call shape [`glVariantubvEXT`](../../docs/core_catalog/bindings/image.lm2#L43278):**

  ```lm2
  image\gpu\sdl\glVariantubvEXT(input_id input_addr)
  ```

  Source: [SDL_opengl_glext.h:9305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9305) · [LMX adapter: image.lm2:43271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43271) · [gl.xml:26805](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26805)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5b64af263bccbd8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVariantuivEXT`](../../docs/core_catalog/bindings/image.lm2#L43344)

  **Call shape [`glVariantuivEXT`](../../docs/core_catalog/bindings/image.lm2#L43344):**

  ```lm2
  image\gpu\sdl\glVariantuivEXT(input_id input_addr)
  ```

  Source: [SDL_opengl_glext.h:9307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9307) · [LMX adapter: image.lm2:43337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43337) · [gl.xml:26810](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26810)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00ec1b29816b3d45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVariantusvEXT`](../../docs/core_catalog/bindings/image.lm2#L43481)

  **Call shape [`glVariantusvEXT`](../../docs/core_catalog/bindings/image.lm2#L43481):**

  ```lm2
  image\gpu\sdl\glVariantusvEXT(input_id input_addr)
  ```

  Source: [SDL_opengl_glext.h:9306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9306) · [LMX adapter: image.lm2:43474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43474) · [gl.xml:26815](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26815)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b099d5c0574833b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
