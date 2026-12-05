# Shaders, programs and uniforms — 2

Shaders, programs and uniforms — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70158) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L3117) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\glReleaseShaderCompiler`](../../docs/core_catalog/bindings/image.lm2#L80440)
- [`image\gpu\glShaderBinary`](../../docs/core_catalog/bindings/image.lm2#L80577)
- [`image\gpu\glShaderSource`](../../docs/core_catalog/bindings/image.lm2#L80581)
- [`image\gpu\glShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L80582)
- [`image\gpu\sg_alloc_shader`](../../docs/core_catalog/bindings/image.lm2#L81643)
- [`image\gpu\sg_dealloc_shader`](../../docs/core_catalog/bindings/image.lm2#L81672)
- [`image\gpu\sg_destroy_shader`](../../docs/core_catalog/bindings/image.lm2#L81678)
- [`image\gpu\sg_fail_shader`](../../docs/core_catalog/bindings/image.lm2#L81692)
- [`image\gpu\sg_init_shader`](../../docs/core_catalog/bindings/image.lm2#L81703)
- [`image\gpu\sg_make_shader`](../../docs/core_catalog/bindings/image.lm2#L81714)
- [`image\gpu\sg_uninit_shader`](../../docs/core_catalog/bindings/image.lm2#L81784)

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

- [`image\gpu\glShaderOp1EXT`](../../docs/core_catalog/bindings/image.lm2#L80578)
- [`image\gpu\glShaderOp2EXT`](../../docs/core_catalog/bindings/image.lm2#L80579)
- [`image\gpu\glShaderOp3EXT`](../../docs/core_catalog/bindings/image.lm2#L80580)
- [`image\gpu\glShaderStorageBlockBinding`](../../docs/core_catalog/bindings/image.lm2#L80583)
- [`image\gpu\glUniformBlockBinding`](../../docs/core_catalog/bindings/image.lm2#L80967)
- [`image\gpu\glUseProgram`](../../docs/core_catalog/bindings/image.lm2#L81015)
- [`image\gpu\glUseProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L81016)
- [`image\gpu\glUseProgramStages`](../../docs/core_catalog/bindings/image.lm2#L81017)
- [`image\gpu\glUseProgramStagesEXT`](../../docs/core_catalog/bindings/image.lm2#L81018)
- [`image\gpu\glUseShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L81019)
- [`image\gpu\glValidateProgram`](../../docs/core_catalog/bindings/image.lm2#L81031)
- [`image\gpu\glValidateProgramARB`](../../docs/core_catalog/bindings/image.lm2#L81032)
- [`image\gpu\glValidateProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L81033)
- [`image\gpu\glValidateProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L81034)

<a id="family-shaders-matrix"></a>
### Uniform matrices

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `transpose` | In OpenGL, false reads column-major components; true transposes row-major input. OpenGL ES requires false. |
| `program`, `location` | Program and location of a matrix or matrix-array start. |
| `count`, `value` | Matrix count and contiguous components. In MatrixCxR, C is the column count and R the row count. |

- [`image\gpu\glProgramUniformMatrix2dv`](../../docs/core_catalog/bindings/image.lm2#L80333)
- [`image\gpu\glProgramUniformMatrix2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L80334)
- [`image\gpu\glProgramUniformMatrix2fv`](../../docs/core_catalog/bindings/image.lm2#L80335)
- [`image\gpu\glProgramUniformMatrix2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80336)
- [`image\gpu\glProgramUniformMatrix2x3dv`](../../docs/core_catalog/bindings/image.lm2#L80337)
- [`image\gpu\glProgramUniformMatrix2x3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L80338)
- [`image\gpu\glProgramUniformMatrix2x3fv`](../../docs/core_catalog/bindings/image.lm2#L80339)
- [`image\gpu\glProgramUniformMatrix2x3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80340)
- [`image\gpu\glProgramUniformMatrix2x4dv`](../../docs/core_catalog/bindings/image.lm2#L80341)
- [`image\gpu\glProgramUniformMatrix2x4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L80342)
- [`image\gpu\glProgramUniformMatrix2x4fv`](../../docs/core_catalog/bindings/image.lm2#L80343)
- [`image\gpu\glProgramUniformMatrix2x4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80344)
- [`image\gpu\glProgramUniformMatrix3dv`](../../docs/core_catalog/bindings/image.lm2#L80345)
- [`image\gpu\glProgramUniformMatrix3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L80346)
- [`image\gpu\glProgramUniformMatrix3fv`](../../docs/core_catalog/bindings/image.lm2#L80347)
- [`image\gpu\glProgramUniformMatrix3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80348)
- [`image\gpu\glProgramUniformMatrix3x2dv`](../../docs/core_catalog/bindings/image.lm2#L80349)
- [`image\gpu\glProgramUniformMatrix3x2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L80350)
- [`image\gpu\glProgramUniformMatrix3x2fv`](../../docs/core_catalog/bindings/image.lm2#L80351)
- [`image\gpu\glProgramUniformMatrix3x2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80352)
- [`image\gpu\glProgramUniformMatrix3x4dv`](../../docs/core_catalog/bindings/image.lm2#L80353)
- [`image\gpu\glProgramUniformMatrix3x4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L80354)
- [`image\gpu\glProgramUniformMatrix3x4fv`](../../docs/core_catalog/bindings/image.lm2#L80355)
- [`image\gpu\glProgramUniformMatrix3x4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80356)
- [`image\gpu\glProgramUniformMatrix4dv`](../../docs/core_catalog/bindings/image.lm2#L80357)
- [`image\gpu\glProgramUniformMatrix4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L80358)
- [`image\gpu\glProgramUniformMatrix4fv`](../../docs/core_catalog/bindings/image.lm2#L80359)
- [`image\gpu\glProgramUniformMatrix4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80360)
- [`image\gpu\glProgramUniformMatrix4x2dv`](../../docs/core_catalog/bindings/image.lm2#L80361)
- [`image\gpu\glProgramUniformMatrix4x2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L80362)
- [`image\gpu\glProgramUniformMatrix4x2fv`](../../docs/core_catalog/bindings/image.lm2#L80363)
- [`image\gpu\glProgramUniformMatrix4x2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80364)
- [`image\gpu\glProgramUniformMatrix4x3dv`](../../docs/core_catalog/bindings/image.lm2#L80365)
- [`image\gpu\glProgramUniformMatrix4x3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L80366)
- [`image\gpu\glProgramUniformMatrix4x3fv`](../../docs/core_catalog/bindings/image.lm2#L80367)
- [`image\gpu\glProgramUniformMatrix4x3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80368)
- [`image\gpu\glUniformMatrix2dv`](../../docs/core_catalog/bindings/image.lm2#L80975)
- [`image\gpu\glUniformMatrix2fv`](../../docs/core_catalog/bindings/image.lm2#L80976)
- [`image\gpu\glUniformMatrix2fvARB`](../../docs/core_catalog/bindings/image.lm2#L80977)
- [`image\gpu\glUniformMatrix2x3dv`](../../docs/core_catalog/bindings/image.lm2#L80978)
- [`image\gpu\glUniformMatrix2x3fv`](../../docs/core_catalog/bindings/image.lm2#L80979)
- [`image\gpu\glUniformMatrix2x3fvNV`](../../docs/core_catalog/bindings/image.lm2#L80980)
- [`image\gpu\glUniformMatrix2x4dv`](../../docs/core_catalog/bindings/image.lm2#L80981)
- [`image\gpu\glUniformMatrix2x4fv`](../../docs/core_catalog/bindings/image.lm2#L80982)
- [`image\gpu\glUniformMatrix2x4fvNV`](../../docs/core_catalog/bindings/image.lm2#L80983)
- [`image\gpu\glUniformMatrix3dv`](../../docs/core_catalog/bindings/image.lm2#L80984)
- [`image\gpu\glUniformMatrix3fv`](../../docs/core_catalog/bindings/image.lm2#L80985)
- [`image\gpu\glUniformMatrix3fvARB`](../../docs/core_catalog/bindings/image.lm2#L80986)
- [`image\gpu\glUniformMatrix3x2dv`](../../docs/core_catalog/bindings/image.lm2#L80987)
- [`image\gpu\glUniformMatrix3x2fv`](../../docs/core_catalog/bindings/image.lm2#L80988)
- [`image\gpu\glUniformMatrix3x2fvNV`](../../docs/core_catalog/bindings/image.lm2#L80989)
- [`image\gpu\glUniformMatrix3x4dv`](../../docs/core_catalog/bindings/image.lm2#L80990)
- [`image\gpu\glUniformMatrix3x4fv`](../../docs/core_catalog/bindings/image.lm2#L80991)
- [`image\gpu\glUniformMatrix3x4fvNV`](../../docs/core_catalog/bindings/image.lm2#L80992)
- [`image\gpu\glUniformMatrix4dv`](../../docs/core_catalog/bindings/image.lm2#L80993)
- [`image\gpu\glUniformMatrix4fv`](../../docs/core_catalog/bindings/image.lm2#L80994)
- [`image\gpu\glUniformMatrix4fvARB`](../../docs/core_catalog/bindings/image.lm2#L80995)
- [`image\gpu\glUniformMatrix4x2dv`](../../docs/core_catalog/bindings/image.lm2#L80996)
- [`image\gpu\glUniformMatrix4x2fv`](../../docs/core_catalog/bindings/image.lm2#L80997)
- [`image\gpu\glUniformMatrix4x2fvNV`](../../docs/core_catalog/bindings/image.lm2#L80998)
- [`image\gpu\glUniformMatrix4x3dv`](../../docs/core_catalog/bindings/image.lm2#L80999)
- [`image\gpu\glUniformMatrix4x3fv`](../../docs/core_catalog/bindings/image.lm2#L81000)
- [`image\gpu\glUniformMatrix4x3fvNV`](../../docs/core_catalog/bindings/image.lm2#L81001)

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

- [`image\gpu\glProgramUniform3f`](../../docs/core_catalog/bindings/image.lm2#L80283)
- [`image\gpu\glProgramUniform3fEXT`](../../docs/core_catalog/bindings/image.lm2#L80284)
- [`image\gpu\glProgramUniform3fv`](../../docs/core_catalog/bindings/image.lm2#L80285)
- [`image\gpu\glProgramUniform3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80286)
- [`image\gpu\glProgramUniform3i`](../../docs/core_catalog/bindings/image.lm2#L80287)
- [`image\gpu\glProgramUniform3i64ARB`](../../docs/core_catalog/bindings/image.lm2#L80288)
- [`image\gpu\glProgramUniform3i64NV`](../../docs/core_catalog/bindings/image.lm2#L80289)
- [`image\gpu\glProgramUniform3i64vARB`](../../docs/core_catalog/bindings/image.lm2#L80290)
- [`image\gpu\glProgramUniform3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L80291)
- [`image\gpu\glProgramUniform3iEXT`](../../docs/core_catalog/bindings/image.lm2#L80292)
- [`image\gpu\glProgramUniform3iv`](../../docs/core_catalog/bindings/image.lm2#L80293)
- [`image\gpu\glProgramUniform3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L80294)
- [`image\gpu\glProgramUniform3ui`](../../docs/core_catalog/bindings/image.lm2#L80295)
- [`image\gpu\glProgramUniform3ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L80296)
- [`image\gpu\glProgramUniform3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L80297)
- [`image\gpu\glProgramUniform3ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L80298)
- [`image\gpu\glProgramUniform3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L80299)
- [`image\gpu\glProgramUniform3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L80300)
- [`image\gpu\glProgramUniform3uiv`](../../docs/core_catalog/bindings/image.lm2#L80301)
- [`image\gpu\glProgramUniform3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L80302)
- [`image\gpu\glProgramUniform4d`](../../docs/core_catalog/bindings/image.lm2#L80303)
- [`image\gpu\glProgramUniform4dEXT`](../../docs/core_catalog/bindings/image.lm2#L80304)
- [`image\gpu\glProgramUniform4dv`](../../docs/core_catalog/bindings/image.lm2#L80305)
- [`image\gpu\glProgramUniform4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L80306)
- [`image\gpu\glProgramUniform4f`](../../docs/core_catalog/bindings/image.lm2#L80307)
- [`image\gpu\glProgramUniform4fEXT`](../../docs/core_catalog/bindings/image.lm2#L80308)
- [`image\gpu\glProgramUniform4fv`](../../docs/core_catalog/bindings/image.lm2#L80309)
- [`image\gpu\glProgramUniform4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80310)
- [`image\gpu\glProgramUniform4i`](../../docs/core_catalog/bindings/image.lm2#L80311)
- [`image\gpu\glProgramUniform4i64ARB`](../../docs/core_catalog/bindings/image.lm2#L80312)
- [`image\gpu\glProgramUniform4i64NV`](../../docs/core_catalog/bindings/image.lm2#L80313)
- [`image\gpu\glProgramUniform4i64vARB`](../../docs/core_catalog/bindings/image.lm2#L80314)
- [`image\gpu\glProgramUniform4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L80315)
- [`image\gpu\glProgramUniform4iEXT`](../../docs/core_catalog/bindings/image.lm2#L80316)
- [`image\gpu\glProgramUniform4iv`](../../docs/core_catalog/bindings/image.lm2#L80317)
- [`image\gpu\glProgramUniform4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L80318)
- [`image\gpu\glProgramUniform4ui`](../../docs/core_catalog/bindings/image.lm2#L80319)
- [`image\gpu\glProgramUniform4ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L80320)
- [`image\gpu\glProgramUniform4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L80321)
- [`image\gpu\glProgramUniform4ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L80322)
- [`image\gpu\glProgramUniform4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L80323)
- [`image\gpu\glProgramUniform4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L80324)
- [`image\gpu\glProgramUniform4uiv`](../../docs/core_catalog/bindings/image.lm2#L80325)
- [`image\gpu\glProgramUniform4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L80326)
- [`image\gpu\glProgramUniformHandleui64ARB`](../../docs/core_catalog/bindings/image.lm2#L80327)
- [`image\gpu\glProgramUniformHandleui64IMG`](../../docs/core_catalog/bindings/image.lm2#L80328)
- [`image\gpu\glProgramUniformHandleui64NV`](../../docs/core_catalog/bindings/image.lm2#L80329)
- [`image\gpu\glProgramUniformHandleui64vARB`](../../docs/core_catalog/bindings/image.lm2#L80330)
- [`image\gpu\glProgramUniformHandleui64vIMG`](../../docs/core_catalog/bindings/image.lm2#L80331)
- [`image\gpu\glProgramUniformHandleui64vNV`](../../docs/core_catalog/bindings/image.lm2#L80332)
- [`image\gpu\glProgramUniformui64NV`](../../docs/core_catalog/bindings/image.lm2#L80369)
- [`image\gpu\glProgramUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L80370)
- [`image\gpu\glUniform1d`](../../docs/core_catalog/bindings/image.lm2#L80879)
- [`image\gpu\glUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L80880)
- [`image\gpu\glUniform1f`](../../docs/core_catalog/bindings/image.lm2#L80881)
- [`image\gpu\glUniform1fARB`](../../docs/core_catalog/bindings/image.lm2#L80882)
- [`image\gpu\glUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L80883)
- [`image\gpu\glUniform1fvARB`](../../docs/core_catalog/bindings/image.lm2#L80884)
- [`image\gpu\glUniform1i`](../../docs/core_catalog/bindings/image.lm2#L80885)
- [`image\gpu\glUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L80886)
- [`image\gpu\glUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L80887)
- [`image\gpu\glUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L80888)
- [`image\gpu\glUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L80889)
- [`image\gpu\glUniform1iARB`](../../docs/core_catalog/bindings/image.lm2#L80890)
- [`image\gpu\glUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L80891)
- [`image\gpu\glUniform1ivARB`](../../docs/core_catalog/bindings/image.lm2#L80892)
- [`image\gpu\glUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L80893)
- [`image\gpu\glUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L80894)
- [`image\gpu\glUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L80895)
- [`image\gpu\glUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L80896)
- [`image\gpu\glUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L80897)
- [`image\gpu\glUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L80898)
- [`image\gpu\glUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L80899)
- [`image\gpu\glUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L80900)
- [`image\gpu\glUniform2d`](../../docs/core_catalog/bindings/image.lm2#L80901)
- [`image\gpu\glUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L80902)
- [`image\gpu\glUniform2f`](../../docs/core_catalog/bindings/image.lm2#L80903)
- [`image\gpu\glUniform2fARB`](../../docs/core_catalog/bindings/image.lm2#L80904)
- [`image\gpu\glUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L80905)
- [`image\gpu\glUniform2fvARB`](../../docs/core_catalog/bindings/image.lm2#L80906)
- [`image\gpu\glUniform2i`](../../docs/core_catalog/bindings/image.lm2#L80907)
- [`image\gpu\glUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L80908)
- [`image\gpu\glUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L80909)
- [`image\gpu\glUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L80910)
- [`image\gpu\glUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L80911)
- [`image\gpu\glUniform2iARB`](../../docs/core_catalog/bindings/image.lm2#L80912)
- [`image\gpu\glUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L80913)
- [`image\gpu\glUniform2ivARB`](../../docs/core_catalog/bindings/image.lm2#L80914)
- [`image\gpu\glUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L80915)
- [`image\gpu\glUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L80916)
- [`image\gpu\glUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L80917)
- [`image\gpu\glUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L80918)
- [`image\gpu\glUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L80919)
- [`image\gpu\glUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L80920)
- [`image\gpu\glUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L80921)
- [`image\gpu\glUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L80922)
- [`image\gpu\glUniform3d`](../../docs/core_catalog/bindings/image.lm2#L80923)
- [`image\gpu\glUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L80924)
- [`image\gpu\glUniform3f`](../../docs/core_catalog/bindings/image.lm2#L80925)
- [`image\gpu\glUniform3fARB`](../../docs/core_catalog/bindings/image.lm2#L80926)
- [`image\gpu\glUniform3fv`](../../docs/core_catalog/bindings/image.lm2#L80927)
- [`image\gpu\glUniform3fvARB`](../../docs/core_catalog/bindings/image.lm2#L80928)
- [`image\gpu\glUniform3i`](../../docs/core_catalog/bindings/image.lm2#L80929)
- [`image\gpu\glUniform3i64ARB`](../../docs/core_catalog/bindings/image.lm2#L80930)
- [`image\gpu\glUniform3i64NV`](../../docs/core_catalog/bindings/image.lm2#L80931)
- [`image\gpu\glUniform3i64vARB`](../../docs/core_catalog/bindings/image.lm2#L80932)
- [`image\gpu\glUniform3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L80933)
- [`image\gpu\glUniform3iARB`](../../docs/core_catalog/bindings/image.lm2#L80934)
- [`image\gpu\glUniform3iv`](../../docs/core_catalog/bindings/image.lm2#L80935)
- [`image\gpu\glUniform3ivARB`](../../docs/core_catalog/bindings/image.lm2#L80936)
- [`image\gpu\glUniform3ui`](../../docs/core_catalog/bindings/image.lm2#L80937)
- [`image\gpu\glUniform3ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L80938)
- [`image\gpu\glUniform3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L80939)
- [`image\gpu\glUniform3ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L80940)
- [`image\gpu\glUniform3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L80941)
- [`image\gpu\glUniform3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L80942)
- [`image\gpu\glUniform3uiv`](../../docs/core_catalog/bindings/image.lm2#L80943)
- [`image\gpu\glUniform3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L80944)
- [`image\gpu\glUniform4d`](../../docs/core_catalog/bindings/image.lm2#L80945)
- [`image\gpu\glUniform4dv`](../../docs/core_catalog/bindings/image.lm2#L80946)
- [`image\gpu\glUniform4f`](../../docs/core_catalog/bindings/image.lm2#L80947)
- [`image\gpu\glUniform4fARB`](../../docs/core_catalog/bindings/image.lm2#L80948)
- [`image\gpu\glUniform4fv`](../../docs/core_catalog/bindings/image.lm2#L80949)
- [`image\gpu\glUniform4fvARB`](../../docs/core_catalog/bindings/image.lm2#L80950)
- [`image\gpu\glUniform4i`](../../docs/core_catalog/bindings/image.lm2#L80951)
- [`image\gpu\glUniform4i64ARB`](../../docs/core_catalog/bindings/image.lm2#L80952)
- [`image\gpu\glUniform4i64NV`](../../docs/core_catalog/bindings/image.lm2#L80953)
- [`image\gpu\glUniform4i64vARB`](../../docs/core_catalog/bindings/image.lm2#L80954)
- [`image\gpu\glUniform4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L80955)
- [`image\gpu\glUniform4iARB`](../../docs/core_catalog/bindings/image.lm2#L80956)
- [`image\gpu\glUniform4iv`](../../docs/core_catalog/bindings/image.lm2#L80957)
- [`image\gpu\glUniform4ivARB`](../../docs/core_catalog/bindings/image.lm2#L80958)
- [`image\gpu\glUniform4ui`](../../docs/core_catalog/bindings/image.lm2#L80959)
- [`image\gpu\glUniform4ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L80960)
- [`image\gpu\glUniform4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L80961)
- [`image\gpu\glUniform4ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L80962)
- [`image\gpu\glUniform4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L80963)
- [`image\gpu\glUniform4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L80964)
- [`image\gpu\glUniform4uiv`](../../docs/core_catalog/bindings/image.lm2#L80965)
- [`image\gpu\glUniform4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L80966)
- [`image\gpu\glUniformBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L80968)
- [`image\gpu\glUniformHandleui64ARB`](../../docs/core_catalog/bindings/image.lm2#L80969)
- [`image\gpu\glUniformHandleui64IMG`](../../docs/core_catalog/bindings/image.lm2#L80970)
- [`image\gpu\glUniformHandleui64NV`](../../docs/core_catalog/bindings/image.lm2#L80971)
- [`image\gpu\glUniformHandleui64vARB`](../../docs/core_catalog/bindings/image.lm2#L80972)
- [`image\gpu\glUniformHandleui64vIMG`](../../docs/core_catalog/bindings/image.lm2#L80973)
- [`image\gpu\glUniformHandleui64vNV`](../../docs/core_catalog/bindings/image.lm2#L80974)
- [`image\gpu\glUniformSubroutinesuiv`](../../docs/core_catalog/bindings/image.lm2#L81002)
- [`image\gpu\glUniformui64NV`](../../docs/core_catalog/bindings/image.lm2#L81003)
- [`image\gpu\glUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L81004)
- [`image\gpu\scb_apply_uniforms`](../../docs/core_catalog/bindings/image.lm2#L81557)
- [`image\gpu\sg_apply_uniforms`](../../docs/core_catalog/bindings/image.lm2#L81649)

<a id="family-shaders-program-storage"></a>
### Program loading and residency

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `shader`, `programs` | Shader, linked program or pipeline. Attach/Detach takes a program and shader; Use selects the program for subsequent commands. |
| `pEntryPoint`, `pConstantIndex`, `pConstantValue`, `numSpecializationConstants` | SPIR-V entry point and parallel specialization-constant ID/value arrays with count. |
| `n` | Object count/list capacity and output GPU-residency flags. |

- [`image\gpu\glRequestResidentProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L80476)
- [`image\gpu\glSpecializeShader`](../../docs/core_catalog/bindings/image.lm2#L80596)
- [`image\gpu\glSpecializeShaderARB`](../../docs/core_catalog/bindings/image.lm2#L80597)

<a id="family-shaders-program-params"></a>
### Extension-program parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target` | Program, parameter category/index, binding index or parameter-word index. |
| `limit` | Maximum number of vertices the program can produce. |

- [`image\gpu\glProgramVertexLimitNV`](../../docs/core_catalog/bindings/image.lm2#L80371)

<a id="family-shaders-components"></a>
### Value components and swizzles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `res`, `in` | Result register, source and component index to extract/insert. |
| `outX`, `outY`, `outZ`, `outW` | Source-component selectors for result X/Y/Z/W. |
| `index`, `swizzlex`, `swizzley`, `swizzlez`, `swizzlew` | Viewport index and permutation/signs of its four coordinates. |

- [`image\gpu\glSwizzleEXT`](../../docs/core_catalog/bindings/image.lm2#L80626)
- [`image\gpu\glViewportSwizzleNV`](../../docs/core_catalog/bindings/image.lm2#L81410)

<a id="family-shaders-variants"></a>
### Constants and variant inputs

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id`, `dst` | Constant or variant-input identifier. |
| `type`, `value`, `addr` | Component type and value array, or output storage for a data address. |
| `buffer`, `offset`, `stride` | Buffer, initial offset and record stride in bytes. |

- [`image\gpu\glSetFragmentShaderConstantATI`](../../docs/core_catalog/bindings/image.lm2#L80572)
- [`image\gpu\glSetInvariantEXT`](../../docs/core_catalog/bindings/image.lm2#L80573)
- [`image\gpu\glSetLocalConstantEXT`](../../docs/core_catalog/bindings/image.lm2#L80574)
- [`image\gpu\glVariantArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L81035)
- [`image\gpu\glVariantPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L81036)
- [`image\gpu\glVariantbvEXT`](../../docs/core_catalog/bindings/image.lm2#L81037)
- [`image\gpu\glVariantdvEXT`](../../docs/core_catalog/bindings/image.lm2#L81038)
- [`image\gpu\glVariantfvEXT`](../../docs/core_catalog/bindings/image.lm2#L81039)
- [`image\gpu\glVariantivEXT`](../../docs/core_catalog/bindings/image.lm2#L81040)
- [`image\gpu\glVariantsvEXT`](../../docs/core_catalog/bindings/image.lm2#L81041)
- [`image\gpu\glVariantubvEXT`](../../docs/core_catalog/bindings/image.lm2#L81042)
- [`image\gpu\glVariantuivEXT`](../../docs/core_catalog/bindings/image.lm2#L81043)
- [`image\gpu\glVariantusvEXT`](../../docs/core_catalog/bindings/image.lm2#L81044)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
