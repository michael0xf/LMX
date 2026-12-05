# Shaders, programs and uniforms — 1

Shaders, programs and uniforms — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L3117) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\CreateGPUShader`](../../docs/core_catalog/bindings/image.lm2#L77949) — Creates a shader to be used when creating a graphics pipeline.
- [`image\gpu\ReleaseGPUShader`](../../docs/core_catalog/bindings/image.lm2#L78044) — Frees the given shader as soon as it is safe to do so.
- [`image\gpu\glCompileShader`](../../docs/core_catalog/bindings/image.lm2#L78584)
- [`image\gpu\glCompileShaderARB`](../../docs/core_catalog/bindings/image.lm2#L78585)
- [`image\gpu\glCompileShaderIncludeARB`](../../docs/core_catalog/bindings/image.lm2#L78586)
- [`image\gpu\glCreateProgram`](../../docs/core_catalog/bindings/image.lm2#L78687)
- [`image\gpu\glCreateProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L78688)
- [`image\gpu\glCreateProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L78689)
- [`image\gpu\glCreateShader`](../../docs/core_catalog/bindings/image.lm2#L78695)
- [`image\gpu\glCreateShaderObjectARB`](../../docs/core_catalog/bindings/image.lm2#L78696)
- [`image\gpu\glCreateShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L78697)
- [`image\gpu\glCreateShaderProgramv`](../../docs/core_catalog/bindings/image.lm2#L78698)
- [`image\gpu\glCreateShaderProgramvEXT`](../../docs/core_catalog/bindings/image.lm2#L78699)
- [`image\gpu\glDeleteFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L78730)
- [`image\gpu\glDeleteNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L78735)
- [`image\gpu\glDeleteObjectARB`](../../docs/core_catalog/bindings/image.lm2#L78737)
- [`image\gpu\glDeleteProgram`](../../docs/core_catalog/bindings/image.lm2#L78742)
- [`image\gpu\glDeleteProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L78743)
- [`image\gpu\glDeleteProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L78744)
- [`image\gpu\glDeleteProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L78745)
- [`image\gpu\glDeleteProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L78746)
- [`image\gpu\glDeleteShader`](../../docs/core_catalog/bindings/image.lm2#L78755)
- [`image\gpu\glDeleteVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L78766)
- [`image\gpu\glExtGetProgramBinarySourceQCOM`](../../docs/core_catalog/bindings/image.lm2#L78938)
- [`image\gpu\glExtIsProgramBinaryQCOM`](../../docs/core_catalog/bindings/image.lm2#L78945)
- [`image\gpu\glGetProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L79342)
- [`image\gpu\glGetProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L79343)
- [`image\gpu\glGetProgramResourceIndex`](../../docs/core_catalog/bindings/image.lm2#L79362)
- [`image\gpu\glGetProgramResourceLocation`](../../docs/core_catalog/bindings/image.lm2#L79363)
- [`image\gpu\glGetProgramResourceLocationIndex`](../../docs/core_catalog/bindings/image.lm2#L79364)
- [`image\gpu\glGetProgramResourceLocationIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L79365)
- [`image\gpu\glGetProgramResourceName`](../../docs/core_catalog/bindings/image.lm2#L79366)
- [`image\gpu\glGetProgramResourcefvNV`](../../docs/core_catalog/bindings/image.lm2#L79367)
- [`image\gpu\glGetProgramResourceiv`](../../docs/core_catalog/bindings/image.lm2#L79368)
- [`image\gpu\glGetShaderSource`](../../docs/core_catalog/bindings/image.lm2#L79410)
- [`image\gpu\glGetShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L79411)
- [`image\gpu\glGetTranslatedShaderSourceANGLE`](../../docs/core_catalog/bindings/image.lm2#L79475)
- [`image\gpu\glMaxShaderCompilerThreadsARB`](../../docs/core_catalog/bindings/image.lm2#L79816)
- [`image\gpu\glMaxShaderCompilerThreadsKHR`](../../docs/core_catalog/bindings/image.lm2#L79817)
- [`image\gpu\glProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L80188)
- [`image\gpu\glProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L80189)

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

- [`image\gpu\SetGPURenderStateFragmentUniforms`](../../docs/core_catalog/bindings/image.lm2#L78078) — Set fragment shader uniform variables in a custom GPU render state.
- [`image\gpu\glActiveProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L78284)
- [`image\gpu\glActiveShaderProgram`](../../docs/core_catalog/bindings/image.lm2#L78285)
- [`image\gpu\glActiveShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L78286)
- [`image\gpu\glAlphaFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L78291)
- [`image\gpu\glAlphaFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L78292)
- [`image\gpu\glAlphaFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L78293)
- [`image\gpu\glAttachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L78309)
- [`image\gpu\glAttachShader`](../../docs/core_catalog/bindings/image.lm2#L78310)
- [`image\gpu\glBeginFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L78315)
- [`image\gpu\glBeginVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L78326)
- [`image\gpu\glBindFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L78342)
- [`image\gpu\glBindFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L78343)
- [`image\gpu\glBindFragDataLocationIndexed`](../../docs/core_catalog/bindings/image.lm2#L78344)
- [`image\gpu\glBindFragDataLocationIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L78345)
- [`image\gpu\glBindFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L78346)
- [`image\gpu\glBindParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L78355)
- [`image\gpu\glBindProgramARB`](../../docs/core_catalog/bindings/image.lm2#L78356)
- [`image\gpu\glBindProgramNV`](../../docs/core_catalog/bindings/image.lm2#L78357)
- [`image\gpu\glBindProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L78358)
- [`image\gpu\glBindProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L78359)
- [`image\gpu\glBindVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L78378)
- [`image\gpu\glColorFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L78549)
- [`image\gpu\glColorFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L78550)
- [`image\gpu\glColorFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L78551)
- [`image\gpu\glDetachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L78784)
- [`image\gpu\glDetachShader`](../../docs/core_catalog/bindings/image.lm2#L78785)
- [`image\gpu\glEndFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L78901)
- [`image\gpu\glEndVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L78914)
- [`image\gpu\glGenVertexShadersEXT`](../../docs/core_catalog/bindings/image.lm2#L79084)
- [`image\gpu\glGetActiveSubroutineName`](../../docs/core_catalog/bindings/image.lm2#L79093)
- [`image\gpu\glGetActiveSubroutineUniformName`](../../docs/core_catalog/bindings/image.lm2#L79094)
- [`image\gpu\glGetActiveSubroutineUniformiv`](../../docs/core_catalog/bindings/image.lm2#L79095)
- [`image\gpu\glGetActiveUniform`](../../docs/core_catalog/bindings/image.lm2#L79096)
- [`image\gpu\glGetActiveUniformARB`](../../docs/core_catalog/bindings/image.lm2#L79097)
- [`image\gpu\glGetActiveUniformBlockName`](../../docs/core_catalog/bindings/image.lm2#L79098)
- [`image\gpu\glGetActiveUniformBlockiv`](../../docs/core_catalog/bindings/image.lm2#L79099)
- [`image\gpu\glGetActiveUniformName`](../../docs/core_catalog/bindings/image.lm2#L79100)
- [`image\gpu\glGetActiveUniformsiv`](../../docs/core_catalog/bindings/image.lm2#L79101)
- [`image\gpu\glGetAttachedShaders`](../../docs/core_catalog/bindings/image.lm2#L79106)
- [`image\gpu\glLinkProgram`](../../docs/core_catalog/bindings/image.lm2#L79716)
- [`image\gpu\glLinkProgramARB`](../../docs/core_catalog/bindings/image.lm2#L79717)
- [`image\gpu\glProgramParameteri`](../../docs/core_catalog/bindings/image.lm2#L80223)
- [`image\gpu\glProgramParameteriARB`](../../docs/core_catalog/bindings/image.lm2#L80224)
- [`image\gpu\glProgramParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L80225)
- [`image\gpu\glGetAttachedObjectsARB`](../../docs/core_catalog/bindings/image.lm2#L79105)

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

- [`image\gpu\GetGPUShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L77989)
- [`image\gpu\glGetFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L79179)
- [`image\gpu\glGetFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L79180)
- [`image\gpu\glGetInvariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L79224)
- [`image\gpu\glGetInvariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L79225)
- [`image\gpu\glGetInvariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L79226)
- [`image\gpu\glGetLocalConstantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L79232)
- [`image\gpu\glGetLocalConstantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L79233)
- [`image\gpu\glGetLocalConstantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L79234)
- [`image\gpu\glGetNamedProgramLocalParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L79282)
- [`image\gpu\glGetNamedProgramLocalParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L79283)
- [`image\gpu\glGetNamedProgramLocalParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L79284)
- [`image\gpu\glGetNamedProgramLocalParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79285)
- [`image\gpu\glGetNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L79286)
- [`image\gpu\glGetNamedProgramivEXT`](../../docs/core_catalog/bindings/image.lm2#L79287)
- [`image\gpu\glGetNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L79290)
- [`image\gpu\glGetNamedStringivARB`](../../docs/core_catalog/bindings/image.lm2#L79291)
- [`image\gpu\glGetProgramEnvParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L79344)
- [`image\gpu\glGetProgramEnvParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L79345)
- [`image\gpu\glGetProgramEnvParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L79346)
- [`image\gpu\glGetProgramEnvParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L79347)
- [`image\gpu\glGetProgramInfoLog`](../../docs/core_catalog/bindings/image.lm2#L79348)
- [`image\gpu\glGetProgramInterfaceiv`](../../docs/core_catalog/bindings/image.lm2#L79349)
- [`image\gpu\glGetProgramLocalParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L79350)
- [`image\gpu\glGetProgramLocalParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L79351)
- [`image\gpu\glGetProgramLocalParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L79352)
- [`image\gpu\glGetProgramLocalParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L79353)
- [`image\gpu\glGetProgramNamedParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L79354)
- [`image\gpu\glGetProgramNamedParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L79355)
- [`image\gpu\glGetProgramParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L79356)
- [`image\gpu\glGetProgramParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L79357)
- [`image\gpu\glGetProgramPipelineInfoLog`](../../docs/core_catalog/bindings/image.lm2#L79358)
- [`image\gpu\glGetProgramPipelineInfoLogEXT`](../../docs/core_catalog/bindings/image.lm2#L79359)
- [`image\gpu\glGetProgramPipelineiv`](../../docs/core_catalog/bindings/image.lm2#L79360)
- [`image\gpu\glGetProgramPipelineivEXT`](../../docs/core_catalog/bindings/image.lm2#L79361)
- [`image\gpu\glGetProgramStageiv`](../../docs/core_catalog/bindings/image.lm2#L79369)
- [`image\gpu\glGetProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L79370)
- [`image\gpu\glGetProgramStringNV`](../../docs/core_catalog/bindings/image.lm2#L79371)
- [`image\gpu\glGetProgramSubroutineParameteruivNV`](../../docs/core_catalog/bindings/image.lm2#L79372)
- [`image\gpu\glGetProgramiv`](../../docs/core_catalog/bindings/image.lm2#L79373)
- [`image\gpu\glGetProgramivARB`](../../docs/core_catalog/bindings/image.lm2#L79374)
- [`image\gpu\glGetProgramivNV`](../../docs/core_catalog/bindings/image.lm2#L79375)
- [`image\gpu\glGetShaderInfoLog`](../../docs/core_catalog/bindings/image.lm2#L79408)
- [`image\gpu\glGetShaderPrecisionFormat`](../../docs/core_catalog/bindings/image.lm2#L79409)
- [`image\gpu\glGetShaderiv`](../../docs/core_catalog/bindings/image.lm2#L79412)
- [`image\gpu\glGetSubroutineIndex`](../../docs/core_catalog/bindings/image.lm2#L79419)
- [`image\gpu\glGetSubroutineUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L79420)
- [`image\gpu\glGetUniformBlockIndex`](../../docs/core_catalog/bindings/image.lm2#L79476)
- [`image\gpu\glGetUniformBufferSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L79477)
- [`image\gpu\glGetUniformIndices`](../../docs/core_catalog/bindings/image.lm2#L79478)
- [`image\gpu\glGetUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L79479)
- [`image\gpu\glGetUniformLocationARB`](../../docs/core_catalog/bindings/image.lm2#L79480)
- [`image\gpu\glGetUniformOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L79481)
- [`image\gpu\glGetUniformSubroutineuiv`](../../docs/core_catalog/bindings/image.lm2#L79482)
- [`image\gpu\glGetUniformdv`](../../docs/core_catalog/bindings/image.lm2#L79483)
- [`image\gpu\glGetUniformfv`](../../docs/core_catalog/bindings/image.lm2#L79484)
- [`image\gpu\glGetUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L79485)
- [`image\gpu\glGetUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L79486)
- [`image\gpu\glGetUniformi64vNV`](../../docs/core_catalog/bindings/image.lm2#L79487)
- [`image\gpu\glGetUniformiv`](../../docs/core_catalog/bindings/image.lm2#L79488)
- [`image\gpu\glGetUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L79489)
- [`image\gpu\glGetUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L79490)
- [`image\gpu\glGetUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L79491)
- [`image\gpu\glGetUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L79492)
- [`image\gpu\glGetUniformuivEXT`](../../docs/core_catalog/bindings/image.lm2#L79493)
- [`image\gpu\glGetVariantArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L79496)
- [`image\gpu\glGetVariantArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L79497)
- [`image\gpu\glGetVariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L79498)
- [`image\gpu\glGetVariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L79499)
- [`image\gpu\glGetVariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L79500)
- [`image\gpu\glGetVariantPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L79501)
- [`image\gpu\glGetnUniformdv`](../../docs/core_catalog/bindings/image.lm2#L79570)
- [`image\gpu\glGetnUniformdvARB`](../../docs/core_catalog/bindings/image.lm2#L79571)
- [`image\gpu\glGetnUniformfv`](../../docs/core_catalog/bindings/image.lm2#L79572)
- [`image\gpu\glGetnUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L79573)
- [`image\gpu\glGetnUniformfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79574)
- [`image\gpu\glGetnUniformfvKHR`](../../docs/core_catalog/bindings/image.lm2#L79575)
- [`image\gpu\glGetnUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L79576)
- [`image\gpu\glGetnUniformiv`](../../docs/core_catalog/bindings/image.lm2#L79577)
- [`image\gpu\glGetnUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L79578)
- [`image\gpu\glGetnUniformivEXT`](../../docs/core_catalog/bindings/image.lm2#L79579)
- [`image\gpu\glGetnUniformivKHR`](../../docs/core_catalog/bindings/image.lm2#L79580)
- [`image\gpu\glGetnUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L79581)
- [`image\gpu\glGetnUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L79582)
- [`image\gpu\glGetnUniformuivARB`](../../docs/core_catalog/bindings/image.lm2#L79583)
- [`image\gpu\glGetnUniformuivKHR`](../../docs/core_catalog/bindings/image.lm2#L79584)
- [`image\gpu\glIsNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L79663)
- [`image\gpu\glIsProgram`](../../docs/core_catalog/bindings/image.lm2#L79669)
- [`image\gpu\glIsProgramARB`](../../docs/core_catalog/bindings/image.lm2#L79670)
- [`image\gpu\glIsProgramNV`](../../docs/core_catalog/bindings/image.lm2#L79671)
- [`image\gpu\glIsProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L79672)
- [`image\gpu\glIsProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L79673)
- [`image\gpu\glIsShader`](../../docs/core_catalog/bindings/image.lm2#L79681)
- [`image\gpu\glIsVariantEnabledEXT`](../../docs/core_catalog/bindings/image.lm2#L79691)

<a id="family-shaders-uniform"></a>
### Scalar and vector uniforms

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `count`, `value` | Value array and scalar/vector record count: one Uniform3*v record contains three components. In UniformSubroutinesuiv, count is the number of subroutine indices. |
| `program`, `location` | Program and uniform location. Variants without program modify the current program. |
| `v0`, `v1`, `v2`, `x`, `y`, `z` | Individual scalar/vector components. |
| `command_buffer`, `slot_index`, `data`, `length` | Command buffer, uniform-block slot and supplied data block. length bounds copied data in bytes. |

- [`image\gpu\PushGPUComputeUniformData`](../../docs/core_catalog/bindings/image.lm2#L78034) — Pushes data to a uniform slot on the command buffer.
- [`image\gpu\PushGPUFragmentUniformData`](../../docs/core_catalog/bindings/image.lm2#L78036) — Pushes data to a fragment uniform slot on the command buffer.
- [`image\gpu\PushGPUVertexUniformData`](../../docs/core_catalog/bindings/image.lm2#L78037) — Pushes data to a vertex uniform slot on the command buffer.
- [`image\gpu\glProgramUniform1d`](../../docs/core_catalog/bindings/image.lm2#L80231)
- [`image\gpu\glProgramUniform1dEXT`](../../docs/core_catalog/bindings/image.lm2#L80232)
- [`image\gpu\glProgramUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L80233)
- [`image\gpu\glProgramUniform1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L80234)
- [`image\gpu\glProgramUniform1f`](../../docs/core_catalog/bindings/image.lm2#L80235)
- [`image\gpu\glProgramUniform1fEXT`](../../docs/core_catalog/bindings/image.lm2#L80236)
- [`image\gpu\glProgramUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L80237)
- [`image\gpu\glProgramUniform1fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80238)
- [`image\gpu\glProgramUniform1i`](../../docs/core_catalog/bindings/image.lm2#L80239)
- [`image\gpu\glProgramUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L80240)
- [`image\gpu\glProgramUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L80241)
- [`image\gpu\glProgramUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L80242)
- [`image\gpu\glProgramUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L80243)
- [`image\gpu\glProgramUniform1iEXT`](../../docs/core_catalog/bindings/image.lm2#L80244)
- [`image\gpu\glProgramUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L80245)
- [`image\gpu\glProgramUniform1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L80246)
- [`image\gpu\glProgramUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L80247)
- [`image\gpu\glProgramUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L80248)
- [`image\gpu\glProgramUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L80249)
- [`image\gpu\glProgramUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L80250)
- [`image\gpu\glProgramUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L80251)
- [`image\gpu\glProgramUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L80252)
- [`image\gpu\glProgramUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L80253)
- [`image\gpu\glProgramUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L80254)
- [`image\gpu\glProgramUniform2d`](../../docs/core_catalog/bindings/image.lm2#L80255)
- [`image\gpu\glProgramUniform2dEXT`](../../docs/core_catalog/bindings/image.lm2#L80256)
- [`image\gpu\glProgramUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L80257)
- [`image\gpu\glProgramUniform2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L80258)
- [`image\gpu\glProgramUniform2f`](../../docs/core_catalog/bindings/image.lm2#L80259)
- [`image\gpu\glProgramUniform2fEXT`](../../docs/core_catalog/bindings/image.lm2#L80260)
- [`image\gpu\glProgramUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L80261)
- [`image\gpu\glProgramUniform2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80262)
- [`image\gpu\glProgramUniform2i`](../../docs/core_catalog/bindings/image.lm2#L80263)
- [`image\gpu\glProgramUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L80264)
- [`image\gpu\glProgramUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L80265)
- [`image\gpu\glProgramUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L80266)
- [`image\gpu\glProgramUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L80267)
- [`image\gpu\glProgramUniform2iEXT`](../../docs/core_catalog/bindings/image.lm2#L80268)
- [`image\gpu\glProgramUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L80269)
- [`image\gpu\glProgramUniform2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L80270)
- [`image\gpu\glProgramUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L80271)
- [`image\gpu\glProgramUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L80272)
- [`image\gpu\glProgramUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L80273)
- [`image\gpu\glProgramUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L80274)
- [`image\gpu\glProgramUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L80275)
- [`image\gpu\glProgramUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L80276)
- [`image\gpu\glProgramUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L80277)
- [`image\gpu\glProgramUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L80278)
- [`image\gpu\glProgramUniform3d`](../../docs/core_catalog/bindings/image.lm2#L80279)
- [`image\gpu\glProgramUniform3dEXT`](../../docs/core_catalog/bindings/image.lm2#L80280)
- [`image\gpu\glProgramUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L80281)
- [`image\gpu\glProgramUniform3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L80282)

<a id="family-shaders-program-storage"></a>
### Program loading and residency

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `shaders`, `program`, `programs`, `pipelines` | Shader, linked program or pipeline. Attach/Detach takes a program and shader; Use selects the program for subsequent commands. |
| `target`, `format`, `string`, `len`, `stringlen` | Program category/format and source text or bytes with length. |
| `n`, `numPrograms`, `maxPrograms`, `numShaders`, `maxShaders`, `residences` | Object count/list capacity and output GPU-residency flags. |
| `id`, `name`, `namelen`, `location`, `type`, `params`, `range`, `coeffs`, `components`, `genMode` | Parameter ID/name, result location and program value-generation parameters. |

- [`image\gpu\glAreProgramsResidentNV`](../../docs/core_catalog/bindings/image.lm2#L78300)
- [`image\gpu\glExecuteProgramNV`](../../docs/core_catalog/bindings/image.lm2#L78934)
- [`image\gpu\glExtGetProgramsQCOM`](../../docs/core_catalog/bindings/image.lm2#L78939)
- [`image\gpu\glExtGetShadersQCOM`](../../docs/core_catalog/bindings/image.lm2#L78941)
- [`image\gpu\glGenFragmentShadersATI`](../../docs/core_catalog/bindings/image.lm2#L79056)
- [`image\gpu\glGenProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L79064)
- [`image\gpu\glGenProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L79065)
- [`image\gpu\glGenProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L79066)
- [`image\gpu\glGenProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L79067)
- [`image\gpu\glLoadProgramNV`](../../docs/core_catalog/bindings/image.lm2#L79730)
- [`image\gpu\glNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L80038)
- [`image\gpu\glNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L80045)
- [`image\gpu\glProgramPathFragmentInputGenNV`](../../docs/core_catalog/bindings/image.lm2#L80228)
- [`image\gpu\glProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L80229)

<a id="family-shaders-program-params"></a>
### Extension-program parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `program`, `target`, `id`, `index`, `bindingIndex`, `wordIndex` | Program, parameter category/index, binding index or parameter-word index. |
| `x`, `y`, `z`, `w`, `v`, `params`, `count` | Value components or parameter array and record count. |
| `name`, `len` | Parameter name and name length. |

- [`image\gpu\glNamedProgramLocalParameter4dEXT`](../../docs/core_catalog/bindings/image.lm2#L80027)
- [`image\gpu\glNamedProgramLocalParameter4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L80028)
- [`image\gpu\glNamedProgramLocalParameter4fEXT`](../../docs/core_catalog/bindings/image.lm2#L80029)
- [`image\gpu\glNamedProgramLocalParameter4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80030)
- [`image\gpu\glNamedProgramLocalParameterI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L80031)
- [`image\gpu\glNamedProgramLocalParameterI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L80032)
- [`image\gpu\glNamedProgramLocalParameterI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L80033)
- [`image\gpu\glNamedProgramLocalParameterI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L80034)
- [`image\gpu\glNamedProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80035)
- [`image\gpu\glNamedProgramLocalParametersI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L80036)
- [`image\gpu\glNamedProgramLocalParametersI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L80037)
- [`image\gpu\glProgramBufferParametersIivNV`](../../docs/core_catalog/bindings/image.lm2#L80190)
- [`image\gpu\glProgramBufferParametersIuivNV`](../../docs/core_catalog/bindings/image.lm2#L80191)
- [`image\gpu\glProgramBufferParametersfvNV`](../../docs/core_catalog/bindings/image.lm2#L80192)
- [`image\gpu\glProgramEnvParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L80193)
- [`image\gpu\glProgramEnvParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L80194)
- [`image\gpu\glProgramEnvParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L80195)
- [`image\gpu\glProgramEnvParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L80196)
- [`image\gpu\glProgramEnvParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L80197)
- [`image\gpu\glProgramEnvParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L80198)
- [`image\gpu\glProgramEnvParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L80199)
- [`image\gpu\glProgramEnvParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L80200)
- [`image\gpu\glProgramEnvParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80201)
- [`image\gpu\glProgramEnvParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L80202)
- [`image\gpu\glProgramEnvParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L80203)
- [`image\gpu\glProgramLocalParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L80204)
- [`image\gpu\glProgramLocalParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L80205)
- [`image\gpu\glProgramLocalParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L80206)
- [`image\gpu\glProgramLocalParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L80207)
- [`image\gpu\glProgramLocalParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L80208)
- [`image\gpu\glProgramLocalParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L80209)
- [`image\gpu\glProgramLocalParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L80210)
- [`image\gpu\glProgramLocalParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L80211)
- [`image\gpu\glProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80212)
- [`image\gpu\glProgramLocalParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L80213)
- [`image\gpu\glProgramLocalParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L80214)
- [`image\gpu\glProgramNamedParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L80215)
- [`image\gpu\glProgramNamedParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L80216)
- [`image\gpu\glProgramNamedParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L80217)
- [`image\gpu\glProgramNamedParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L80218)
- [`image\gpu\glProgramParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L80219)
- [`image\gpu\glProgramParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L80220)
- [`image\gpu\glProgramParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L80221)
- [`image\gpu\glProgramParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L80222)
- [`image\gpu\glProgramParameters4dvNV`](../../docs/core_catalog/bindings/image.lm2#L80226)
- [`image\gpu\glProgramParameters4fvNV`](../../docs/core_catalog/bindings/image.lm2#L80227)
- [`image\gpu\glProgramSubroutineParametersuivNV`](../../docs/core_catalog/bindings/image.lm2#L80230)

<a id="family-shaders-components"></a>
### Value components and swizzles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `res`, `src`, `num` | Result register, source and component index to extract/insert. |

- [`image\gpu\glExtractComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L78947)
- [`image\gpu\glInsertComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L79629)

<a id="family-shaders-variants"></a>
### Constants and variant inputs

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `id` | Constant or variant-input identifier. |

- [`image\gpu\glDisableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L78793)
- [`image\gpu\glEnableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L78886)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
