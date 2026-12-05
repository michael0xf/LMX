# Shaders, programs and uniforms — 2

Shaders, programs and uniforms — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-shaders"></a>
## Shaders, programs and uniforms

A shader describes one processing stage; a program combines stages. Uniforms carry small shared parameters such as scalars, vectors and matrices. Prepare the program, locate its parameters, then assign their values.

Prepare frame parameters in an ordinary LMX structure. This example contains opacity and a 4-by-4 identity matrix; uniform transfer follows the shader’s layout.

```lmx
FrameParameters:
    float: opacity 0.75
    [4][4]float: transform [[1.0 0.0 0.0 0.0] [0.0 1.0 0.0 0.0] [0.0 0.0 1.0 0.0] [0.0 0.0 0.0 1.0]]
```

<a id="family-shaders-lifetime"></a>
### Creation and compilation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `shader`, `shaderObj`, `shaders`, `shd` | Shader, linked program or pipeline. Attach/Detach takes a program and shader; Use selects the program for subsequent commands. |
| `desc` | Shader stage and object description: source/bytecode, entry point and resources. |
| `string`, `count`, `length`, `binary`, `binaryFormat` | Source-string array and lengths, or binary code with length/format. ShaderSource count counts strings; ShaderBinary count counts shader objects. |

- [`image\gpu\glReleaseShaderCompiler`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92076)
- [`image\gpu\glShaderBinary`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93985)
- [`image\gpu\glShaderSource`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94046)
- [`image\gpu\glShaderSourceARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94061)
- [`image\gpu\sg_alloc_shader`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5887)
- [`image\gpu\sg_dealloc_shader`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6252)
- [`image\gpu\sg_destroy_shader`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6324)
- [`image\gpu\sg_fail_shader`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6499)
- [`image\gpu\sg_init_shader`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6635)
- [`image\gpu\sg_make_shader`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6774)
- [`image\gpu\sg_uninit_shader`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7605)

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

- [`image\gpu\glShaderOp1EXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94001)
- [`image\gpu\glShaderOp2EXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94015)
- [`image\gpu\glShaderOp3EXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94030)
- [`image\gpu\glShaderStorageBlockBinding`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94076)
- [`image\gpu\glUniformBlockBinding`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99809)
- [`image\gpu\glUseProgram`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100488)
- [`image\gpu\glUseProgramObjectARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100500)
- [`image\gpu\glUseProgramStages`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100512)
- [`image\gpu\glUseProgramStagesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100526)
- [`image\gpu\glUseShaderProgramEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100540)
- [`image\gpu\glValidateProgram`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100702)
- [`image\gpu\glValidateProgramARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100714)
- [`image\gpu\glValidateProgramPipeline`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100726)
- [`image\gpu\glValidateProgramPipelineEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100738)

<a id="family-shaders-matrix"></a>
### Uniform matrices

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `transpose` | In OpenGL, false reads column-major components; true transposes row-major input. OpenGL ES requires false. |
| `program`, `location` | Program and location of a matrix or matrix-array start. |
| `count`, `value` | Matrix count and contiguous components. In MatrixCxR, C is the column count and R the row count. |

- [`image\gpu\glProgramUniformMatrix2dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90539)
- [`image\gpu\glProgramUniformMatrix2dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90555)
- [`image\gpu\glProgramUniformMatrix2fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90571)
- [`image\gpu\glProgramUniformMatrix2fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90587)
- [`image\gpu\glProgramUniformMatrix2x3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90603)
- [`image\gpu\glProgramUniformMatrix2x3dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90619)
- [`image\gpu\glProgramUniformMatrix2x3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90635)
- [`image\gpu\glProgramUniformMatrix2x3fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90651)
- [`image\gpu\glProgramUniformMatrix2x4dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90667)
- [`image\gpu\glProgramUniformMatrix2x4dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90683)
- [`image\gpu\glProgramUniformMatrix2x4fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90699)
- [`image\gpu\glProgramUniformMatrix2x4fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90715)
- [`image\gpu\glProgramUniformMatrix3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90731)
- [`image\gpu\glProgramUniformMatrix3dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90747)
- [`image\gpu\glProgramUniformMatrix3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90763)
- [`image\gpu\glProgramUniformMatrix3fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90779)
- [`image\gpu\glProgramUniformMatrix3x2dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90795)
- [`image\gpu\glProgramUniformMatrix3x2dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90811)
- [`image\gpu\glProgramUniformMatrix3x2fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90827)
- [`image\gpu\glProgramUniformMatrix3x2fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90843)
- [`image\gpu\glProgramUniformMatrix3x4dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90859)
- [`image\gpu\glProgramUniformMatrix3x4dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90875)
- [`image\gpu\glProgramUniformMatrix3x4fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90891)
- [`image\gpu\glProgramUniformMatrix3x4fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90907)
- [`image\gpu\glProgramUniformMatrix4dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90923)
- [`image\gpu\glProgramUniformMatrix4dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90939)
- [`image\gpu\glProgramUniformMatrix4fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90955)
- [`image\gpu\glProgramUniformMatrix4fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90971)
- [`image\gpu\glProgramUniformMatrix4x2dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90987)
- [`image\gpu\glProgramUniformMatrix4x2dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91003)
- [`image\gpu\glProgramUniformMatrix4x2fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91019)
- [`image\gpu\glProgramUniformMatrix4x2fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91035)
- [`image\gpu\glProgramUniformMatrix4x3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91051)
- [`image\gpu\glProgramUniformMatrix4x3dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91067)
- [`image\gpu\glProgramUniformMatrix4x3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91083)
- [`image\gpu\glProgramUniformMatrix4x3fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91099)
- [`image\gpu\glUniformMatrix2dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99918)
- [`image\gpu\glUniformMatrix2fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99933)
- [`image\gpu\glUniformMatrix2fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99948)
- [`image\gpu\glUniformMatrix2x3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99963)
- [`image\gpu\glUniformMatrix2x3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99978)
- [`image\gpu\glUniformMatrix2x3fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99993)
- [`image\gpu\glUniformMatrix2x4dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100008)
- [`image\gpu\glUniformMatrix2x4fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100023)
- [`image\gpu\glUniformMatrix2x4fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100038)
- [`image\gpu\glUniformMatrix3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100053)
- [`image\gpu\glUniformMatrix3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100068)
- [`image\gpu\glUniformMatrix3fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100083)
- [`image\gpu\glUniformMatrix3x2dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100098)
- [`image\gpu\glUniformMatrix3x2fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100113)
- [`image\gpu\glUniformMatrix3x2fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100128)
- [`image\gpu\glUniformMatrix3x4dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100143)
- [`image\gpu\glUniformMatrix3x4fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100158)
- [`image\gpu\glUniformMatrix3x4fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100173)
- [`image\gpu\glUniformMatrix4dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100188)
- [`image\gpu\glUniformMatrix4fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100203)
- [`image\gpu\glUniformMatrix4fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100218)
- [`image\gpu\glUniformMatrix4x2dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100233)
- [`image\gpu\glUniformMatrix4x2fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100248)
- [`image\gpu\glUniformMatrix4x2fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100263)
- [`image\gpu\glUniformMatrix4x3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100278)
- [`image\gpu\glUniformMatrix4x3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100293)
- [`image\gpu\glUniformMatrix4x3fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100308)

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

- [`image\gpu\glProgramUniform3f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89758)
- [`image\gpu\glProgramUniform3fEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89774)
- [`image\gpu\glProgramUniform3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89790)
- [`image\gpu\glProgramUniform3fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89805)
- [`image\gpu\glProgramUniform3i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89820)
- [`image\gpu\glProgramUniform3i64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89836)
- [`image\gpu\glProgramUniform3i64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89852)
- [`image\gpu\glProgramUniform3i64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89868)
- [`image\gpu\glProgramUniform3i64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89883)
- [`image\gpu\glProgramUniform3iEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89898)
- [`image\gpu\glProgramUniform3iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89914)
- [`image\gpu\glProgramUniform3ivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89929)
- [`image\gpu\glProgramUniform3ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89944)
- [`image\gpu\glProgramUniform3ui64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89960)
- [`image\gpu\glProgramUniform3ui64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89976)
- [`image\gpu\glProgramUniform3ui64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89992)
- [`image\gpu\glProgramUniform3ui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90007)
- [`image\gpu\glProgramUniform3uiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90022)
- [`image\gpu\glProgramUniform3uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90038)
- [`image\gpu\glProgramUniform3uivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90053)
- [`image\gpu\glProgramUniform4d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90068)
- [`image\gpu\glProgramUniform4dEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90085)
- [`image\gpu\glProgramUniform4dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90102)
- [`image\gpu\glProgramUniform4dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90117)
- [`image\gpu\glProgramUniform4f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90132)
- [`image\gpu\glProgramUniform4fEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90149)
- [`image\gpu\glProgramUniform4fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90166)
- [`image\gpu\glProgramUniform4fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90181)
- [`image\gpu\glProgramUniform4i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90196)
- [`image\gpu\glProgramUniform4i64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90213)
- [`image\gpu\glProgramUniform4i64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90230)
- [`image\gpu\glProgramUniform4i64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90247)
- [`image\gpu\glProgramUniform4i64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90262)
- [`image\gpu\glProgramUniform4iEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90277)
- [`image\gpu\glProgramUniform4iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90294)
- [`image\gpu\glProgramUniform4ivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90309)
- [`image\gpu\glProgramUniform4ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90324)
- [`image\gpu\glProgramUniform4ui64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90341)
- [`image\gpu\glProgramUniform4ui64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90358)
- [`image\gpu\glProgramUniform4ui64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90375)
- [`image\gpu\glProgramUniform4ui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90390)
- [`image\gpu\glProgramUniform4uiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90405)
- [`image\gpu\glProgramUniform4uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90422)
- [`image\gpu\glProgramUniform4uivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90437)
- [`image\gpu\glProgramUniformHandleui64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90452)
- [`image\gpu\glProgramUniformHandleui64IMG`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90466)
- [`image\gpu\glProgramUniformHandleui64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90480)
- [`image\gpu\glProgramUniformHandleui64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90494)
- [`image\gpu\glProgramUniformHandleui64vIMG`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90509)
- [`image\gpu\glProgramUniformHandleui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L90524)
- [`image\gpu\glProgramUniformui64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91115)
- [`image\gpu\glProgramUniformui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91129)
- [`image\gpu\glUniform1d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98555)
- [`image\gpu\glUniform1dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98568)
- [`image\gpu\glUniform1f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98582)
- [`image\gpu\glUniform1fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98595)
- [`image\gpu\glUniform1fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98608)
- [`image\gpu\glUniform1fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98622)
- [`image\gpu\glUniform1i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98636)
- [`image\gpu\glUniform1i64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98649)
- [`image\gpu\glUniform1i64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98662)
- [`image\gpu\glUniform1i64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98675)
- [`image\gpu\glUniform1i64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98689)
- [`image\gpu\glUniform1iARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98703)
- [`image\gpu\glUniform1iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98716)
- [`image\gpu\glUniform1ivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98730)
- [`image\gpu\glUniform1ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98744)
- [`image\gpu\glUniform1ui64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98757)
- [`image\gpu\glUniform1ui64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98770)
- [`image\gpu\glUniform1ui64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98783)
- [`image\gpu\glUniform1ui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98797)
- [`image\gpu\glUniform1uiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98811)
- [`image\gpu\glUniform1uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98824)
- [`image\gpu\glUniform1uivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98838)
- [`image\gpu\glUniform2d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98852)
- [`image\gpu\glUniform2dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98866)
- [`image\gpu\glUniform2f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98880)
- [`image\gpu\glUniform2fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98894)
- [`image\gpu\glUniform2fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98908)
- [`image\gpu\glUniform2fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98922)
- [`image\gpu\glUniform2i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98936)
- [`image\gpu\glUniform2i64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98950)
- [`image\gpu\glUniform2i64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98964)
- [`image\gpu\glUniform2i64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98978)
- [`image\gpu\glUniform2i64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98992)
- [`image\gpu\glUniform2iARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99006)
- [`image\gpu\glUniform2iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99020)
- [`image\gpu\glUniform2ivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99034)
- [`image\gpu\glUniform2ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99048)
- [`image\gpu\glUniform2ui64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99062)
- [`image\gpu\glUniform2ui64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99076)
- [`image\gpu\glUniform2ui64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99090)
- [`image\gpu\glUniform2ui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99104)
- [`image\gpu\glUniform2uiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99118)
- [`image\gpu\glUniform2uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99132)
- [`image\gpu\glUniform2uivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99146)
- [`image\gpu\glUniform3d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99160)
- [`image\gpu\glUniform3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99175)
- [`image\gpu\glUniform3f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99189)
- [`image\gpu\glUniform3fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99204)
- [`image\gpu\glUniform3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99219)
- [`image\gpu\glUniform3fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99233)
- [`image\gpu\glUniform3i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99247)
- [`image\gpu\glUniform3i64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99262)
- [`image\gpu\glUniform3i64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99277)
- [`image\gpu\glUniform3i64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99292)
- [`image\gpu\glUniform3i64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99306)
- [`image\gpu\glUniform3iARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99320)
- [`image\gpu\glUniform3iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99335)
- [`image\gpu\glUniform3ivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99349)
- [`image\gpu\glUniform3ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99363)
- [`image\gpu\glUniform3ui64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99378)
- [`image\gpu\glUniform3ui64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99393)
- [`image\gpu\glUniform3ui64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99408)
- [`image\gpu\glUniform3ui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99422)
- [`image\gpu\glUniform3uiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99436)
- [`image\gpu\glUniform3uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99451)
- [`image\gpu\glUniform3uivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99465)
- [`image\gpu\glUniform4d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99479)
- [`image\gpu\glUniform4dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99495)
- [`image\gpu\glUniform4f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99509)
- [`image\gpu\glUniform4fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99525)
- [`image\gpu\glUniform4fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99541)
- [`image\gpu\glUniform4fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99555)
- [`image\gpu\glUniform4i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99569)
- [`image\gpu\glUniform4i64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99585)
- [`image\gpu\glUniform4i64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99601)
- [`image\gpu\glUniform4i64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99617)
- [`image\gpu\glUniform4i64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99631)
- [`image\gpu\glUniform4iARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99645)
- [`image\gpu\glUniform4iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99661)
- [`image\gpu\glUniform4ivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99675)
- [`image\gpu\glUniform4ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99689)
- [`image\gpu\glUniform4ui64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99705)
- [`image\gpu\glUniform4ui64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99721)
- [`image\gpu\glUniform4ui64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99737)
- [`image\gpu\glUniform4ui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99751)
- [`image\gpu\glUniform4uiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99765)
- [`image\gpu\glUniform4uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99781)
- [`image\gpu\glUniform4uivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99795)
- [`image\gpu\glUniformBufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99823)
- [`image\gpu\glUniformHandleui64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99837)
- [`image\gpu\glUniformHandleui64IMG`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99850)
- [`image\gpu\glUniformHandleui64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99863)
- [`image\gpu\glUniformHandleui64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99876)
- [`image\gpu\glUniformHandleui64vIMG`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99890)
- [`image\gpu\glUniformHandleui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L99904)
- [`image\gpu\glUniformSubroutinesuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100323)
- [`image\gpu\glUniformui64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100337)
- [`image\gpu\glUniformui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100350)
- [`image\gpu\scb_apply_uniforms`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4875)
- [`image\gpu\sg_apply_uniforms`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5965)

<a id="family-shaders-program-storage"></a>
### Program loading and residency

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `shader`, `programs` | Shader, linked program or pipeline. Attach/Detach takes a program and shader; Use selects the program for subsequent commands. |
| `pEntryPoint`, `pConstantIndex`, `pConstantValue`, `numSpecializationConstants` | SPIR-V entry point and parallel specialization-constant ID/value arrays with count. |
| `n` | Object count/list capacity and output GPU-residency flags. |

- [`image\gpu\glRequestResidentProgramsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92625)
- [`image\gpu\glSpecializeShader`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94250)
- [`image\gpu\glSpecializeShaderARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94266)

<a id="family-shaders-program-params"></a>
### Extension-program parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Program, parameter category/index, binding index or parameter-word index. |
| `limit` | Maximum number of vertices the program can produce. |

- [`image\gpu\glProgramVertexLimitNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91144)

<a id="family-shaders-components"></a>
### Value components and swizzles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `res`, `in` | Result register, source and component index to extract/insert. |
| `outX`, `outY`, `outZ`, `outW` | Source-component selectors for result X/Y/Z/W. |
| `index`, `swizzlex`, `swizzley`, `swizzlez`, `swizzlew` | Viewport index and permutation/signs of its four coordinates. |

- [`image\gpu\glSwizzleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94687)
- [`image\gpu\glViewportSwizzleNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105956)

<a id="family-shaders-variants"></a>
### Constants and variant inputs

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `dst` | Constant or variant-input identifier. |
| `type`, `value`, `addr` | Component type and value array, or output storage for a data address. |
| `buffer`, `offset`, `stride` | Buffer, initial offset and record stride in bytes. |

- [`image\gpu\glSetFragmentShaderConstantATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93918)
- [`image\gpu\glSetInvariantEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93931)
- [`image\gpu\glSetLocalConstantEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93945)
- [`image\gpu\glVariantArrayObjectATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100750)
- [`image\gpu\glVariantPointerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100766)
- [`image\gpu\glVariantbvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100781)
- [`image\gpu\glVariantdvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100794)
- [`image\gpu\glVariantfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100807)
- [`image\gpu\glVariantivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100820)
- [`image\gpu\glVariantsvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100833)
- [`image\gpu\glVariantubvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100846)
- [`image\gpu\glVariantuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100859)
- [`image\gpu\glVariantusvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100872)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
