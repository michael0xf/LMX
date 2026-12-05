# Шейдеры, программы и uniform — 2

Шейдеры, программы и uniform — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-shaders"></a>
## Шейдеры, программы и uniform

Шейдер описывает одну стадию вычислений, программа объединяет стадии. Uniform передаёт небольшие общие параметры: числа, векторы и матрицы. Сначала подготовьте программу, затем получите нужные параметры и задайте их значения.

Параметры кадра можно подготовить в обычной структуре LMX. Здесь заданы прозрачность и единичная матрица 4 × 4; передача в uniform использует соответствующую раскладку шейдера.

```lmx
FrameParameters:
    float: opacity 0.75
    [4][4]float: transform [[1.0 0.0 0.0 0.0] [0.0 1.0 0.0 0.0] [0.0 0.0 1.0 0.0] [0.0 0.0 0.0 1.0]]
```

<a id="family-shaders-lifetime"></a>
### Создание и компиляция

- `image\gpu\glReleaseShaderCompiler`
- `image\gpu\glShaderBinary`
- `image\gpu\glShaderSource`
- `image\gpu\glShaderSourceARB`
- `image\gpu\sg_alloc_shader`
- `image\gpu\sg_dealloc_shader`
- `image\gpu\sg_destroy_shader`
- `image\gpu\sg_fail_shader`
- `image\gpu\sg_init_shader`
- `image\gpu\sg_make_shader`
- `image\gpu\sg_uninit_shader`

<a id="family-shaders-link"></a>
### Связывание стадий и выбор программы

- `image\gpu\glShaderOp1EXT`
- `image\gpu\glShaderOp2EXT`
- `image\gpu\glShaderOp3EXT`
- `image\gpu\glShaderStorageBlockBinding`
- `image\gpu\glUniformBlockBinding`
- `image\gpu\glUseProgram`
- `image\gpu\glUseProgramObjectARB`
- `image\gpu\glUseProgramStages`
- `image\gpu\glUseProgramStagesEXT`
- `image\gpu\glUseShaderProgramEXT`
- `image\gpu\glValidateProgram`
- `image\gpu\glValidateProgramARB`
- `image\gpu\glValidateProgramPipeline`
- `image\gpu\glValidateProgramPipelineEXT`

<a id="family-shaders-matrix"></a>
### Матрицы uniform

- `image\gpu\glProgramUniformMatrix2dv`
- `image\gpu\glProgramUniformMatrix2dvEXT`
- `image\gpu\glProgramUniformMatrix2fv`
- `image\gpu\glProgramUniformMatrix2fvEXT`
- `image\gpu\glProgramUniformMatrix2x3dv`
- `image\gpu\glProgramUniformMatrix2x3dvEXT`
- `image\gpu\glProgramUniformMatrix2x3fv`
- `image\gpu\glProgramUniformMatrix2x3fvEXT`
- `image\gpu\glProgramUniformMatrix2x4dv`
- `image\gpu\glProgramUniformMatrix2x4dvEXT`
- `image\gpu\glProgramUniformMatrix2x4fv`
- `image\gpu\glProgramUniformMatrix2x4fvEXT`
- `image\gpu\glProgramUniformMatrix3dv`
- `image\gpu\glProgramUniformMatrix3dvEXT`
- `image\gpu\glProgramUniformMatrix3fv`
- `image\gpu\glProgramUniformMatrix3fvEXT`
- `image\gpu\glProgramUniformMatrix3x2dv`
- `image\gpu\glProgramUniformMatrix3x2dvEXT`
- `image\gpu\glProgramUniformMatrix3x2fv`
- `image\gpu\glProgramUniformMatrix3x2fvEXT`
- `image\gpu\glProgramUniformMatrix3x4dv`
- `image\gpu\glProgramUniformMatrix3x4dvEXT`
- `image\gpu\glProgramUniformMatrix3x4fv`
- `image\gpu\glProgramUniformMatrix3x4fvEXT`
- `image\gpu\glProgramUniformMatrix4dv`
- `image\gpu\glProgramUniformMatrix4dvEXT`
- `image\gpu\glProgramUniformMatrix4fv`
- `image\gpu\glProgramUniformMatrix4fvEXT`
- `image\gpu\glProgramUniformMatrix4x2dv`
- `image\gpu\glProgramUniformMatrix4x2dvEXT`
- `image\gpu\glProgramUniformMatrix4x2fv`
- `image\gpu\glProgramUniformMatrix4x2fvEXT`
- `image\gpu\glProgramUniformMatrix4x3dv`
- `image\gpu\glProgramUniformMatrix4x3dvEXT`
- `image\gpu\glProgramUniformMatrix4x3fv`
- `image\gpu\glProgramUniformMatrix4x3fvEXT`
- `image\gpu\glUniformMatrix2dv`
- `image\gpu\glUniformMatrix2fv`
- `image\gpu\glUniformMatrix2fvARB`
- `image\gpu\glUniformMatrix2x3dv`
- `image\gpu\glUniformMatrix2x3fv`
- `image\gpu\glUniformMatrix2x3fvNV`
- `image\gpu\glUniformMatrix2x4dv`
- `image\gpu\glUniformMatrix2x4fv`
- `image\gpu\glUniformMatrix2x4fvNV`
- `image\gpu\glUniformMatrix3dv`
- `image\gpu\glUniformMatrix3fv`
- `image\gpu\glUniformMatrix3fvARB`
- `image\gpu\glUniformMatrix3x2dv`
- `image\gpu\glUniformMatrix3x2fv`
- `image\gpu\glUniformMatrix3x2fvNV`
- `image\gpu\glUniformMatrix3x4dv`
- `image\gpu\glUniformMatrix3x4fv`
- `image\gpu\glUniformMatrix3x4fvNV`
- `image\gpu\glUniformMatrix4dv`
- `image\gpu\glUniformMatrix4fv`
- `image\gpu\glUniformMatrix4fvARB`
- `image\gpu\glUniformMatrix4x2dv`
- `image\gpu\glUniformMatrix4x2fv`
- `image\gpu\glUniformMatrix4x2fvNV`
- `image\gpu\glUniformMatrix4x3dv`
- `image\gpu\glUniformMatrix4x3fv`
- `image\gpu\glUniformMatrix4x3fvNV`

<a id="family-shaders-uniform"></a>
### Скалярные и векторные uniform

- `image\gpu\glProgramUniform3f`
- `image\gpu\glProgramUniform3fEXT`
- `image\gpu\glProgramUniform3fv`
- `image\gpu\glProgramUniform3fvEXT`
- `image\gpu\glProgramUniform3i`
- `image\gpu\glProgramUniform3i64ARB`
- `image\gpu\glProgramUniform3i64NV`
- `image\gpu\glProgramUniform3i64vARB`
- `image\gpu\glProgramUniform3i64vNV`
- `image\gpu\glProgramUniform3iEXT`
- `image\gpu\glProgramUniform3iv`
- `image\gpu\glProgramUniform3ivEXT`
- `image\gpu\glProgramUniform3ui`
- `image\gpu\glProgramUniform3ui64ARB`
- `image\gpu\glProgramUniform3ui64NV`
- `image\gpu\glProgramUniform3ui64vARB`
- `image\gpu\glProgramUniform3ui64vNV`
- `image\gpu\glProgramUniform3uiEXT`
- `image\gpu\glProgramUniform3uiv`
- `image\gpu\glProgramUniform3uivEXT`
- `image\gpu\glProgramUniform4d`
- `image\gpu\glProgramUniform4dEXT`
- `image\gpu\glProgramUniform4dv`
- `image\gpu\glProgramUniform4dvEXT`
- `image\gpu\glProgramUniform4f`
- `image\gpu\glProgramUniform4fEXT`
- `image\gpu\glProgramUniform4fv`
- `image\gpu\glProgramUniform4fvEXT`
- `image\gpu\glProgramUniform4i`
- `image\gpu\glProgramUniform4i64ARB`
- `image\gpu\glProgramUniform4i64NV`
- `image\gpu\glProgramUniform4i64vARB`
- `image\gpu\glProgramUniform4i64vNV`
- `image\gpu\glProgramUniform4iEXT`
- `image\gpu\glProgramUniform4iv`
- `image\gpu\glProgramUniform4ivEXT`
- `image\gpu\glProgramUniform4ui`
- `image\gpu\glProgramUniform4ui64ARB`
- `image\gpu\glProgramUniform4ui64NV`
- `image\gpu\glProgramUniform4ui64vARB`
- `image\gpu\glProgramUniform4ui64vNV`
- `image\gpu\glProgramUniform4uiEXT`
- `image\gpu\glProgramUniform4uiv`
- `image\gpu\glProgramUniform4uivEXT`
- `image\gpu\glProgramUniformHandleui64ARB`
- `image\gpu\glProgramUniformHandleui64IMG`
- `image\gpu\glProgramUniformHandleui64NV`
- `image\gpu\glProgramUniformHandleui64vARB`
- `image\gpu\glProgramUniformHandleui64vIMG`
- `image\gpu\glProgramUniformHandleui64vNV`
- `image\gpu\glProgramUniformui64NV`
- `image\gpu\glProgramUniformui64vNV`
- `image\gpu\glUniform1d`
- `image\gpu\glUniform1dv`
- `image\gpu\glUniform1f`
- `image\gpu\glUniform1fARB`
- `image\gpu\glUniform1fv`
- `image\gpu\glUniform1fvARB`
- `image\gpu\glUniform1i`
- `image\gpu\glUniform1i64ARB`
- `image\gpu\glUniform1i64NV`
- `image\gpu\glUniform1i64vARB`
- `image\gpu\glUniform1i64vNV`
- `image\gpu\glUniform1iARB`
- `image\gpu\glUniform1iv`
- `image\gpu\glUniform1ivARB`
- `image\gpu\glUniform1ui`
- `image\gpu\glUniform1ui64ARB`
- `image\gpu\glUniform1ui64NV`
- `image\gpu\glUniform1ui64vARB`
- `image\gpu\glUniform1ui64vNV`
- `image\gpu\glUniform1uiEXT`
- `image\gpu\glUniform1uiv`
- `image\gpu\glUniform1uivEXT`
- `image\gpu\glUniform2d`
- `image\gpu\glUniform2dv`
- `image\gpu\glUniform2f`
- `image\gpu\glUniform2fARB`
- `image\gpu\glUniform2fv`
- `image\gpu\glUniform2fvARB`
- `image\gpu\glUniform2i`
- `image\gpu\glUniform2i64ARB`
- `image\gpu\glUniform2i64NV`
- `image\gpu\glUniform2i64vARB`
- `image\gpu\glUniform2i64vNV`
- `image\gpu\glUniform2iARB`
- `image\gpu\glUniform2iv`
- `image\gpu\glUniform2ivARB`
- `image\gpu\glUniform2ui`
- `image\gpu\glUniform2ui64ARB`
- `image\gpu\glUniform2ui64NV`
- `image\gpu\glUniform2ui64vARB`
- `image\gpu\glUniform2ui64vNV`
- `image\gpu\glUniform2uiEXT`
- `image\gpu\glUniform2uiv`
- `image\gpu\glUniform2uivEXT`
- `image\gpu\glUniform3d`
- `image\gpu\glUniform3dv`
- `image\gpu\glUniform3f`
- `image\gpu\glUniform3fARB`
- `image\gpu\glUniform3fv`
- `image\gpu\glUniform3fvARB`
- `image\gpu\glUniform3i`
- `image\gpu\glUniform3i64ARB`
- `image\gpu\glUniform3i64NV`
- `image\gpu\glUniform3i64vARB`
- `image\gpu\glUniform3i64vNV`
- `image\gpu\glUniform3iARB`
- `image\gpu\glUniform3iv`
- `image\gpu\glUniform3ivARB`
- `image\gpu\glUniform3ui`
- `image\gpu\glUniform3ui64ARB`
- `image\gpu\glUniform3ui64NV`
- `image\gpu\glUniform3ui64vARB`
- `image\gpu\glUniform3ui64vNV`
- `image\gpu\glUniform3uiEXT`
- `image\gpu\glUniform3uiv`
- `image\gpu\glUniform3uivEXT`
- `image\gpu\glUniform4d`
- `image\gpu\glUniform4dv`
- `image\gpu\glUniform4f`
- `image\gpu\glUniform4fARB`
- `image\gpu\glUniform4fv`
- `image\gpu\glUniform4fvARB`
- `image\gpu\glUniform4i`
- `image\gpu\glUniform4i64ARB`
- `image\gpu\glUniform4i64NV`
- `image\gpu\glUniform4i64vARB`
- `image\gpu\glUniform4i64vNV`
- `image\gpu\glUniform4iARB`
- `image\gpu\glUniform4iv`
- `image\gpu\glUniform4ivARB`
- `image\gpu\glUniform4ui`
- `image\gpu\glUniform4ui64ARB`
- `image\gpu\glUniform4ui64NV`
- `image\gpu\glUniform4ui64vARB`
- `image\gpu\glUniform4ui64vNV`
- `image\gpu\glUniform4uiEXT`
- `image\gpu\glUniform4uiv`
- `image\gpu\glUniform4uivEXT`
- `image\gpu\glUniformBufferEXT`
- `image\gpu\glUniformHandleui64ARB`
- `image\gpu\glUniformHandleui64IMG`
- `image\gpu\glUniformHandleui64NV`
- `image\gpu\glUniformHandleui64vARB`
- `image\gpu\glUniformHandleui64vIMG`
- `image\gpu\glUniformHandleui64vNV`
- `image\gpu\glUniformSubroutinesuiv`
- `image\gpu\glUniformui64NV`
- `image\gpu\glUniformui64vNV`
- `image\gpu\scb_apply_uniforms`
- `image\gpu\sg_apply_uniforms`

<a id="family-shaders-program-storage"></a>
### Загрузка и размещение программы

- `image\gpu\glRequestResidentProgramsNV`
- `image\gpu\glSpecializeShader`
- `image\gpu\glSpecializeShaderARB`

<a id="family-shaders-program-params"></a>
### Параметры программ расширений

- `image\gpu\glProgramVertexLimitNV`

<a id="family-shaders-components"></a>
### Компоненты и перестановки значений

- `image\gpu\glSwizzleEXT`
- `image\gpu\glViewportSwizzleNV`

<a id="family-shaders-variants"></a>
### Константы и вариантные входы

- `image\gpu\glSetFragmentShaderConstantATI`
- `image\gpu\glSetInvariantEXT`
- `image\gpu\glSetLocalConstantEXT`
- `image\gpu\glVariantArrayObjectATI`
- `image\gpu\glVariantPointerEXT`
- `image\gpu\glVariantbvEXT`
- `image\gpu\glVariantdvEXT`
- `image\gpu\glVariantfvEXT`
- `image\gpu\glVariantivEXT`
- `image\gpu\glVariantsvEXT`
- `image\gpu\glVariantubvEXT`
- `image\gpu\glVariantuivEXT`
- `image\gpu\glVariantusvEXT`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
