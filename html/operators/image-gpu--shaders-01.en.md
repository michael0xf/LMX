# Shaders, programs and uniforms — 1

Shaders, programs and uniforms — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-shaders"></a>
## Shaders, programs and uniforms

A shader describes one processing stage; a program combines stages. Uniforms carry small shared parameters such as scalars, vectors and matrices. Prepare the program, locate its parameters, then assign their values.

<a id="family-shaders-lifetime"></a>
### Creation and compilation

- `image\gpu\SDL_CreateGPUShader` — Creates a shader to be used when creating a graphics pipeline.
- `image\gpu\SDL_ReleaseGPUShader` — Frees the given shader as soon as it is safe to do so.
- `image\gpu\glCompileShader`
- `image\gpu\glCompileShaderARB`
- `image\gpu\glCompileShaderIncludeARB`
- `image\gpu\glCreateProgram`
- `image\gpu\glCreateProgramObjectARB`
- `image\gpu\glCreateProgramPipelines`
- `image\gpu\glCreateShader`
- `image\gpu\glCreateShaderObjectARB`
- `image\gpu\glCreateShaderProgramEXT`
- `image\gpu\glCreateShaderProgramv`
- `image\gpu\glCreateShaderProgramvEXT`
- `image\gpu\glDeleteFragmentShaderATI`
- `image\gpu\glDeleteNamedStringARB`
- `image\gpu\glDeleteObjectARB`
- `image\gpu\glDeleteProgram`
- `image\gpu\glDeleteProgramPipelines`
- `image\gpu\glDeleteProgramPipelinesEXT`
- `image\gpu\glDeleteProgramsARB`
- `image\gpu\glDeleteProgramsNV`
- `image\gpu\glDeleteShader`
- `image\gpu\glDeleteVertexShaderEXT`
- `image\gpu\glExtGetProgramBinarySourceQCOM`
- `image\gpu\glExtIsProgramBinaryQCOM`
- `image\gpu\glGetProgramBinary`
- `image\gpu\glGetProgramBinaryOES`
- `image\gpu\glGetProgramResourceIndex`
- `image\gpu\glGetProgramResourceLocation`
- `image\gpu\glGetProgramResourceLocationIndex`
- `image\gpu\glGetProgramResourceLocationIndexEXT`
- `image\gpu\glGetProgramResourceName`
- `image\gpu\glGetProgramResourcefvNV`
- `image\gpu\glGetProgramResourceiv`
- `image\gpu\glGetShaderSource`
- `image\gpu\glGetShaderSourceARB`
- `image\gpu\glGetTranslatedShaderSourceANGLE`
- `image\gpu\glMaxShaderCompilerThreadsARB`
- `image\gpu\glMaxShaderCompilerThreadsKHR`
- `image\gpu\glProgramBinary`
- `image\gpu\glProgramBinaryOES`

<a id="family-shaders-link"></a>
### Linking stages and selecting a program

- `image\gpu\SDL_SetGPURenderStateFragmentUniforms` — Set fragment shader uniform variables in a custom GPU render state.
- `image\gpu\glActiveProgramEXT`
- `image\gpu\glActiveShaderProgram`
- `image\gpu\glActiveShaderProgramEXT`
- `image\gpu\glAlphaFragmentOp1ATI`
- `image\gpu\glAlphaFragmentOp2ATI`
- `image\gpu\glAlphaFragmentOp3ATI`
- `image\gpu\glAttachObjectARB`
- `image\gpu\glAttachShader`
- `image\gpu\glBeginFragmentShaderATI`
- `image\gpu\glBeginVertexShaderEXT`
- `image\gpu\glBindFragDataLocation`
- `image\gpu\glBindFragDataLocationEXT`
- `image\gpu\glBindFragDataLocationIndexed`
- `image\gpu\glBindFragDataLocationIndexedEXT`
- `image\gpu\glBindFragmentShaderATI`
- `image\gpu\glBindParameterEXT`
- `image\gpu\glBindProgramARB`
- `image\gpu\glBindProgramNV`
- `image\gpu\glBindProgramPipeline`
- `image\gpu\glBindProgramPipelineEXT`
- `image\gpu\glBindVertexShaderEXT`
- `image\gpu\glColorFragmentOp1ATI`
- `image\gpu\glColorFragmentOp2ATI`
- `image\gpu\glColorFragmentOp3ATI`
- `image\gpu\glDetachObjectARB`
- `image\gpu\glDetachShader`
- `image\gpu\glEndFragmentShaderATI`
- `image\gpu\glEndVertexShaderEXT`
- `image\gpu\glGenVertexShadersEXT`
- `image\gpu\glGetActiveSubroutineName`
- `image\gpu\glGetActiveSubroutineUniformName`
- `image\gpu\glGetActiveSubroutineUniformiv`
- `image\gpu\glGetActiveUniform`
- `image\gpu\glGetActiveUniformARB`
- `image\gpu\glGetActiveUniformBlockName`
- `image\gpu\glGetActiveUniformBlockiv`
- `image\gpu\glGetActiveUniformName`
- `image\gpu\glGetActiveUniformsiv`
- `image\gpu\glGetAttachedShaders`
- `image\gpu\glLinkProgram`
- `image\gpu\glLinkProgramARB`
- `image\gpu\glProgramParameteri`
- `image\gpu\glProgramParameteriARB`
- `image\gpu\glProgramParameteriEXT`
- `image\gpu\glGetAttachedObjectsARB`

<a id="family-shaders-query"></a>
### Parameter lookup and program information

- `image\gpu\SDL_GetGPUShaderFormats`
- `image\gpu\glGetFragDataLocation`
- `image\gpu\glGetFragDataLocationEXT`
- `image\gpu\glGetInvariantBooleanvEXT`
- `image\gpu\glGetInvariantFloatvEXT`
- `image\gpu\glGetInvariantIntegervEXT`
- `image\gpu\glGetLocalConstantBooleanvEXT`
- `image\gpu\glGetLocalConstantFloatvEXT`
- `image\gpu\glGetLocalConstantIntegervEXT`
- `image\gpu\glGetNamedProgramLocalParameterIivEXT`
- `image\gpu\glGetNamedProgramLocalParameterIuivEXT`
- `image\gpu\glGetNamedProgramLocalParameterdvEXT`
- `image\gpu\glGetNamedProgramLocalParameterfvEXT`
- `image\gpu\glGetNamedProgramStringEXT`
- `image\gpu\glGetNamedProgramivEXT`
- `image\gpu\glGetNamedStringARB`
- `image\gpu\glGetNamedStringivARB`
- `image\gpu\glGetProgramEnvParameterIivNV`
- `image\gpu\glGetProgramEnvParameterIuivNV`
- `image\gpu\glGetProgramEnvParameterdvARB`
- `image\gpu\glGetProgramEnvParameterfvARB`
- `image\gpu\glGetProgramInfoLog`
- `image\gpu\glGetProgramInterfaceiv`
- `image\gpu\glGetProgramLocalParameterIivNV`
- `image\gpu\glGetProgramLocalParameterIuivNV`
- `image\gpu\glGetProgramLocalParameterdvARB`
- `image\gpu\glGetProgramLocalParameterfvARB`
- `image\gpu\glGetProgramNamedParameterdvNV`
- `image\gpu\glGetProgramNamedParameterfvNV`
- `image\gpu\glGetProgramParameterdvNV`
- `image\gpu\glGetProgramParameterfvNV`
- `image\gpu\glGetProgramPipelineInfoLog`
- `image\gpu\glGetProgramPipelineInfoLogEXT`
- `image\gpu\glGetProgramPipelineiv`
- `image\gpu\glGetProgramPipelineivEXT`
- `image\gpu\glGetProgramStageiv`
- `image\gpu\glGetProgramStringARB`
- `image\gpu\glGetProgramStringNV`
- `image\gpu\glGetProgramSubroutineParameteruivNV`
- `image\gpu\glGetProgramiv`
- `image\gpu\glGetProgramivARB`
- `image\gpu\glGetProgramivNV`
- `image\gpu\glGetShaderInfoLog`
- `image\gpu\glGetShaderPrecisionFormat`
- `image\gpu\glGetShaderiv`
- `image\gpu\glGetSubroutineIndex`
- `image\gpu\glGetSubroutineUniformLocation`
- `image\gpu\glGetUniformBlockIndex`
- `image\gpu\glGetUniformBufferSizeEXT`
- `image\gpu\glGetUniformIndices`
- `image\gpu\glGetUniformLocation`
- `image\gpu\glGetUniformLocationARB`
- `image\gpu\glGetUniformOffsetEXT`
- `image\gpu\glGetUniformSubroutineuiv`
- `image\gpu\glGetUniformdv`
- `image\gpu\glGetUniformfv`
- `image\gpu\glGetUniformfvARB`
- `image\gpu\glGetUniformi64vARB`
- `image\gpu\glGetUniformi64vNV`
- `image\gpu\glGetUniformiv`
- `image\gpu\glGetUniformivARB`
- `image\gpu\glGetUniformui64vARB`
- `image\gpu\glGetUniformui64vNV`
- `image\gpu\glGetUniformuiv`
- `image\gpu\glGetUniformuivEXT`
- `image\gpu\glGetVariantArrayObjectfvATI`
- `image\gpu\glGetVariantArrayObjectivATI`
- `image\gpu\glGetVariantBooleanvEXT`
- `image\gpu\glGetVariantFloatvEXT`
- `image\gpu\glGetVariantIntegervEXT`
- `image\gpu\glGetVariantPointervEXT`
- `image\gpu\glGetnUniformdv`
- `image\gpu\glGetnUniformdvARB`
- `image\gpu\glGetnUniformfv`
- `image\gpu\glGetnUniformfvARB`
- `image\gpu\glGetnUniformfvEXT`
- `image\gpu\glGetnUniformfvKHR`
- `image\gpu\glGetnUniformi64vARB`
- `image\gpu\glGetnUniformiv`
- `image\gpu\glGetnUniformivARB`
- `image\gpu\glGetnUniformivEXT`
- `image\gpu\glGetnUniformivKHR`
- `image\gpu\glGetnUniformui64vARB`
- `image\gpu\glGetnUniformuiv`
- `image\gpu\glGetnUniformuivARB`
- `image\gpu\glGetnUniformuivKHR`
- `image\gpu\glIsNamedStringARB`
- `image\gpu\glIsProgram`
- `image\gpu\glIsProgramARB`
- `image\gpu\glIsProgramNV`
- `image\gpu\glIsProgramPipeline`
- `image\gpu\glIsProgramPipelineEXT`
- `image\gpu\glIsShader`
- `image\gpu\glIsVariantEnabledEXT`

<a id="family-shaders-uniform"></a>
### Scalar and vector uniforms

- `image\gpu\SDL_PushGPUComputeUniformData` — Pushes data to a uniform slot on the command buffer.
- `image\gpu\SDL_PushGPUFragmentUniformData` — Pushes data to a fragment uniform slot on the command buffer.
- `image\gpu\SDL_PushGPUVertexUniformData` — Pushes data to a vertex uniform slot on the command buffer.
- `image\gpu\glProgramUniform1d`
- `image\gpu\glProgramUniform1dEXT`
- `image\gpu\glProgramUniform1dv`
- `image\gpu\glProgramUniform1dvEXT`
- `image\gpu\glProgramUniform1f`
- `image\gpu\glProgramUniform1fEXT`
- `image\gpu\glProgramUniform1fv`
- `image\gpu\glProgramUniform1fvEXT`
- `image\gpu\glProgramUniform1i`
- `image\gpu\glProgramUniform1i64ARB`
- `image\gpu\glProgramUniform1i64NV`
- `image\gpu\glProgramUniform1i64vARB`
- `image\gpu\glProgramUniform1i64vNV`
- `image\gpu\glProgramUniform1iEXT`
- `image\gpu\glProgramUniform1iv`
- `image\gpu\glProgramUniform1ivEXT`
- `image\gpu\glProgramUniform1ui`
- `image\gpu\glProgramUniform1ui64ARB`
- `image\gpu\glProgramUniform1ui64NV`
- `image\gpu\glProgramUniform1ui64vARB`
- `image\gpu\glProgramUniform1ui64vNV`
- `image\gpu\glProgramUniform1uiEXT`
- `image\gpu\glProgramUniform1uiv`
- `image\gpu\glProgramUniform1uivEXT`
- `image\gpu\glProgramUniform2d`
- `image\gpu\glProgramUniform2dEXT`
- `image\gpu\glProgramUniform2dv`
- `image\gpu\glProgramUniform2dvEXT`
- `image\gpu\glProgramUniform2f`
- `image\gpu\glProgramUniform2fEXT`
- `image\gpu\glProgramUniform2fv`
- `image\gpu\glProgramUniform2fvEXT`
- `image\gpu\glProgramUniform2i`
- `image\gpu\glProgramUniform2i64ARB`
- `image\gpu\glProgramUniform2i64NV`
- `image\gpu\glProgramUniform2i64vARB`
- `image\gpu\glProgramUniform2i64vNV`
- `image\gpu\glProgramUniform2iEXT`
- `image\gpu\glProgramUniform2iv`
- `image\gpu\glProgramUniform2ivEXT`
- `image\gpu\glProgramUniform2ui`
- `image\gpu\glProgramUniform2ui64ARB`
- `image\gpu\glProgramUniform2ui64NV`
- `image\gpu\glProgramUniform2ui64vARB`
- `image\gpu\glProgramUniform2ui64vNV`
- `image\gpu\glProgramUniform2uiEXT`
- `image\gpu\glProgramUniform2uiv`
- `image\gpu\glProgramUniform2uivEXT`
- `image\gpu\glProgramUniform3d`
- `image\gpu\glProgramUniform3dEXT`
- `image\gpu\glProgramUniform3dv`
- `image\gpu\glProgramUniform3dvEXT`

<a id="family-shaders-program-storage"></a>
### Program loading and residency

- `image\gpu\glAreProgramsResidentNV`
- `image\gpu\glExecuteProgramNV`
- `image\gpu\glExtGetProgramsQCOM`
- `image\gpu\glExtGetShadersQCOM`
- `image\gpu\glGenFragmentShadersATI`
- `image\gpu\glGenProgramPipelines`
- `image\gpu\glGenProgramPipelinesEXT`
- `image\gpu\glGenProgramsARB`
- `image\gpu\glGenProgramsNV`
- `image\gpu\glLoadProgramNV`
- `image\gpu\glNamedProgramStringEXT`
- `image\gpu\glNamedStringARB`
- `image\gpu\glProgramPathFragmentInputGenNV`
- `image\gpu\glProgramStringARB`

<a id="family-shaders-program-params"></a>
### Extension-program parameters

- `image\gpu\glNamedProgramLocalParameter4dEXT`
- `image\gpu\glNamedProgramLocalParameter4dvEXT`
- `image\gpu\glNamedProgramLocalParameter4fEXT`
- `image\gpu\glNamedProgramLocalParameter4fvEXT`
- `image\gpu\glNamedProgramLocalParameterI4iEXT`
- `image\gpu\glNamedProgramLocalParameterI4ivEXT`
- `image\gpu\glNamedProgramLocalParameterI4uiEXT`
- `image\gpu\glNamedProgramLocalParameterI4uivEXT`
- `image\gpu\glNamedProgramLocalParameters4fvEXT`
- `image\gpu\glNamedProgramLocalParametersI4ivEXT`
- `image\gpu\glNamedProgramLocalParametersI4uivEXT`
- `image\gpu\glProgramBufferParametersIivNV`
- `image\gpu\glProgramBufferParametersIuivNV`
- `image\gpu\glProgramBufferParametersfvNV`
- `image\gpu\glProgramEnvParameter4dARB`
- `image\gpu\glProgramEnvParameter4dvARB`
- `image\gpu\glProgramEnvParameter4fARB`
- `image\gpu\glProgramEnvParameter4fvARB`
- `image\gpu\glProgramEnvParameterI4iNV`
- `image\gpu\glProgramEnvParameterI4ivNV`
- `image\gpu\glProgramEnvParameterI4uiNV`
- `image\gpu\glProgramEnvParameterI4uivNV`
- `image\gpu\glProgramEnvParameters4fvEXT`
- `image\gpu\glProgramEnvParametersI4ivNV`
- `image\gpu\glProgramEnvParametersI4uivNV`
- `image\gpu\glProgramLocalParameter4dARB`
- `image\gpu\glProgramLocalParameter4dvARB`
- `image\gpu\glProgramLocalParameter4fARB`
- `image\gpu\glProgramLocalParameter4fvARB`
- `image\gpu\glProgramLocalParameterI4iNV`
- `image\gpu\glProgramLocalParameterI4ivNV`
- `image\gpu\glProgramLocalParameterI4uiNV`
- `image\gpu\glProgramLocalParameterI4uivNV`
- `image\gpu\glProgramLocalParameters4fvEXT`
- `image\gpu\glProgramLocalParametersI4ivNV`
- `image\gpu\glProgramLocalParametersI4uivNV`
- `image\gpu\glProgramNamedParameter4dNV`
- `image\gpu\glProgramNamedParameter4dvNV`
- `image\gpu\glProgramNamedParameter4fNV`
- `image\gpu\glProgramNamedParameter4fvNV`
- `image\gpu\glProgramParameter4dNV`
- `image\gpu\glProgramParameter4dvNV`
- `image\gpu\glProgramParameter4fNV`
- `image\gpu\glProgramParameter4fvNV`
- `image\gpu\glProgramParameters4dvNV`
- `image\gpu\glProgramParameters4fvNV`
- `image\gpu\glProgramSubroutineParametersuivNV`

<a id="family-shaders-components"></a>
### Value components and swizzles

- `image\gpu\glExtractComponentEXT`
- `image\gpu\glInsertComponentEXT`

<a id="family-shaders-variants"></a>
### Constants and variant inputs

- `image\gpu\glDisableVariantClientStateEXT`
- `image\gpu\glEnableVariantClientStateEXT`

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
