# Шейдеры, программы и uniform — 2

Шейдеры, программы и uniform — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L62738) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2834) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `shader`, `shaderObj`, `shaders`, `shd` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `desc` | Стадия shader и описание создаваемого объекта: исходный код/байткод, точка входа и ресурсы. |
| `string`, `count`, `length`, `binary`, `binaryFormat` | Массив строк исходника и их длины либо бинарный код с длиной и форматом. count у ShaderSource — число строк, у ShaderBinary — число shader-объектов. |

- [`image\gpu\glReleaseShaderCompiler`](../../docs/core_catalog/bindings/image.lm2#L24832)
- [`image\gpu\glShaderBinary`](../../docs/core_catalog/bindings/image.lm2#L5532)
- [`image\gpu\glShaderSource`](../../docs/core_catalog/bindings/image.lm2#L12312)
- [`image\gpu\glShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L12255)
- [`image\gpu\sg_alloc_shader`](../../docs/core_catalog/bindings/image.lm2#L64382)
- [`image\gpu\sg_dealloc_shader`](../../docs/core_catalog/bindings/image.lm2#L65166)
- [`image\gpu\sg_destroy_shader`](../../docs/core_catalog/bindings/image.lm2#L65171)
- [`image\gpu\sg_fail_shader`](../../docs/core_catalog/bindings/image.lm2#L65176)
- [`image\gpu\sg_init_shader`](../../docs/core_catalog/bindings/image.lm2#L63873)
- [`image\gpu\sg_make_shader`](../../docs/core_catalog/bindings/image.lm2#L65463)
- [`image\gpu\sg_uninit_shader`](../../docs/core_catalog/bindings/image.lm2#L65206)

<a id="family-shaders-link"></a>
### Связывание стадий и выбор программы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `program`, `programObj`, `pipeline` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `stages`, `type` | Маска стадий pipeline или тип подключаемой стадии/ресурса. |
| `uniformBlockIndex`, `uniformBlockBinding`, `storageBlockIndex`, `storageBlockBinding` | Индекс/имя блока параметров и номер привязки его буфера. Uniform- и storage-блоки имеют отдельные привязки. |
| `op`, `arg1`, `arg2`, `arg3` | Операция расширения shader-assembly и идентификаторы её операндов; Rep выбирает компонент, Mod — преобразование операнда. |
| `res` | Регистр результата и маска/модификатор записи, номер цветовой константы либо слот ресурса. |

- [`image\gpu\glShaderOp1EXT`](../../docs/core_catalog/bindings/image.lm2#L30812)
- [`image\gpu\glShaderOp2EXT`](../../docs/core_catalog/bindings/image.lm2#L30825)
- [`image\gpu\glShaderOp3EXT`](../../docs/core_catalog/bindings/image.lm2#L30839)
- [`image\gpu\glShaderStorageBlockBinding`](../../docs/core_catalog/bindings/image.lm2#L31157)
- [`image\gpu\glUniformBlockBinding`](../../docs/core_catalog/bindings/image.lm2#L31185)
- [`image\gpu\glUseProgram`](../../docs/core_catalog/bindings/image.lm2#L31104)
- [`image\gpu\glUseProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L31124)
- [`image\gpu\glUseProgramStages`](../../docs/core_catalog/bindings/image.lm2#L31014)
- [`image\gpu\glUseProgramStagesEXT`](../../docs/core_catalog/bindings/image.lm2#L31019)
- [`image\gpu\glUseShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L32329)
- [`image\gpu\glValidateProgram`](../../docs/core_catalog/bindings/image.lm2#L31109)
- [`image\gpu\glValidateProgramARB`](../../docs/core_catalog/bindings/image.lm2#L31129)
- [`image\gpu\glValidateProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L30981)
- [`image\gpu\glValidateProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L30986)

<a id="family-shaders-matrix"></a>
### Матрицы uniform

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `transpose` | В OpenGL false читает компоненты по столбцам, true транспонирует вход по строкам. В OpenGL ES передаётся false. |
| `program`, `location` | Программа и location матрицы либо начала массива матриц. |
| `count`, `value` | Число матриц и их последовательные компоненты. В имени MatrixCxR C означает число столбцов, R — число строк. |

- [`image\gpu\glProgramUniformMatrix2dv`](../../docs/core_catalog/bindings/image.lm2#L10740)
- [`image\gpu\glProgramUniformMatrix2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L10745)
- [`image\gpu\glProgramUniformMatrix2fv`](../../docs/core_catalog/bindings/image.lm2#L10750)
- [`image\gpu\glProgramUniformMatrix2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L10755)
- [`image\gpu\glProgramUniformMatrix2x3dv`](../../docs/core_catalog/bindings/image.lm2#L10760)
- [`image\gpu\glProgramUniformMatrix2x3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L10765)
- [`image\gpu\glProgramUniformMatrix2x3fv`](../../docs/core_catalog/bindings/image.lm2#L10770)
- [`image\gpu\glProgramUniformMatrix2x3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L10775)
- [`image\gpu\glProgramUniformMatrix2x4dv`](../../docs/core_catalog/bindings/image.lm2#L10780)
- [`image\gpu\glProgramUniformMatrix2x4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L10785)
- [`image\gpu\glProgramUniformMatrix2x4fv`](../../docs/core_catalog/bindings/image.lm2#L10790)
- [`image\gpu\glProgramUniformMatrix2x4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L10795)
- [`image\gpu\glProgramUniformMatrix3dv`](../../docs/core_catalog/bindings/image.lm2#L10800)
- [`image\gpu\glProgramUniformMatrix3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L10805)
- [`image\gpu\glProgramUniformMatrix3fv`](../../docs/core_catalog/bindings/image.lm2#L10810)
- [`image\gpu\glProgramUniformMatrix3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L10815)
- [`image\gpu\glProgramUniformMatrix3x2dv`](../../docs/core_catalog/bindings/image.lm2#L10820)
- [`image\gpu\glProgramUniformMatrix3x2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L10825)
- [`image\gpu\glProgramUniformMatrix3x2fv`](../../docs/core_catalog/bindings/image.lm2#L10830)
- [`image\gpu\glProgramUniformMatrix3x2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L10835)
- [`image\gpu\glProgramUniformMatrix3x4dv`](../../docs/core_catalog/bindings/image.lm2#L10840)
- [`image\gpu\glProgramUniformMatrix3x4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L10845)
- [`image\gpu\glProgramUniformMatrix3x4fv`](../../docs/core_catalog/bindings/image.lm2#L10850)
- [`image\gpu\glProgramUniformMatrix3x4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L10855)
- [`image\gpu\glProgramUniformMatrix4dv`](../../docs/core_catalog/bindings/image.lm2#L10860)
- [`image\gpu\glProgramUniformMatrix4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L10865)
- [`image\gpu\glProgramUniformMatrix4fv`](../../docs/core_catalog/bindings/image.lm2#L10870)
- [`image\gpu\glProgramUniformMatrix4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L10875)
- [`image\gpu\glProgramUniformMatrix4x2dv`](../../docs/core_catalog/bindings/image.lm2#L10880)
- [`image\gpu\glProgramUniformMatrix4x2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L10885)
- [`image\gpu\glProgramUniformMatrix4x2fv`](../../docs/core_catalog/bindings/image.lm2#L10890)
- [`image\gpu\glProgramUniformMatrix4x2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L10895)
- [`image\gpu\glProgramUniformMatrix4x3dv`](../../docs/core_catalog/bindings/image.lm2#L10900)
- [`image\gpu\glProgramUniformMatrix4x3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L10905)
- [`image\gpu\glProgramUniformMatrix4x3fv`](../../docs/core_catalog/bindings/image.lm2#L10910)
- [`image\gpu\glProgramUniformMatrix4x3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L10915)
- [`image\gpu\glUniformMatrix2dv`](../../docs/core_catalog/bindings/image.lm2#L4164)
- [`image\gpu\glUniformMatrix2fv`](../../docs/core_catalog/bindings/image.lm2#L4169)
- [`image\gpu\glUniformMatrix2fvARB`](../../docs/core_catalog/bindings/image.lm2#L4174)
- [`image\gpu\glUniformMatrix2x3dv`](../../docs/core_catalog/bindings/image.lm2#L4179)
- [`image\gpu\glUniformMatrix2x3fv`](../../docs/core_catalog/bindings/image.lm2#L4184)
- [`image\gpu\glUniformMatrix2x3fvNV`](../../docs/core_catalog/bindings/image.lm2#L4189)
- [`image\gpu\glUniformMatrix2x4dv`](../../docs/core_catalog/bindings/image.lm2#L4194)
- [`image\gpu\glUniformMatrix2x4fv`](../../docs/core_catalog/bindings/image.lm2#L4199)
- [`image\gpu\glUniformMatrix2x4fvNV`](../../docs/core_catalog/bindings/image.lm2#L4204)
- [`image\gpu\glUniformMatrix3dv`](../../docs/core_catalog/bindings/image.lm2#L4209)
- [`image\gpu\glUniformMatrix3fv`](../../docs/core_catalog/bindings/image.lm2#L4214)
- [`image\gpu\glUniformMatrix3fvARB`](../../docs/core_catalog/bindings/image.lm2#L4219)
- [`image\gpu\glUniformMatrix3x2dv`](../../docs/core_catalog/bindings/image.lm2#L4224)
- [`image\gpu\glUniformMatrix3x2fv`](../../docs/core_catalog/bindings/image.lm2#L4229)
- [`image\gpu\glUniformMatrix3x2fvNV`](../../docs/core_catalog/bindings/image.lm2#L4234)
- [`image\gpu\glUniformMatrix3x4dv`](../../docs/core_catalog/bindings/image.lm2#L4239)
- [`image\gpu\glUniformMatrix3x4fv`](../../docs/core_catalog/bindings/image.lm2#L4244)
- [`image\gpu\glUniformMatrix3x4fvNV`](../../docs/core_catalog/bindings/image.lm2#L4249)
- [`image\gpu\glUniformMatrix4dv`](../../docs/core_catalog/bindings/image.lm2#L4254)
- [`image\gpu\glUniformMatrix4fv`](../../docs/core_catalog/bindings/image.lm2#L4259)
- [`image\gpu\glUniformMatrix4fvARB`](../../docs/core_catalog/bindings/image.lm2#L4264)
- [`image\gpu\glUniformMatrix4x2dv`](../../docs/core_catalog/bindings/image.lm2#L4269)
- [`image\gpu\glUniformMatrix4x2fv`](../../docs/core_catalog/bindings/image.lm2#L4274)
- [`image\gpu\glUniformMatrix4x2fvNV`](../../docs/core_catalog/bindings/image.lm2#L4279)
- [`image\gpu\glUniformMatrix4x3dv`](../../docs/core_catalog/bindings/image.lm2#L4284)
- [`image\gpu\glUniformMatrix4x3fv`](../../docs/core_catalog/bindings/image.lm2#L4289)
- [`image\gpu\glUniformMatrix4x3fvNV`](../../docs/core_catalog/bindings/image.lm2#L4294)

<a id="family-shaders-uniform"></a>
### Скалярные и векторные uniform

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `count`, `value`, `values` | Массив значений и число scalar/vector-записей: один элемент Uniform3*v содержит три компонента. В UniformSubroutinesuiv count задаёт число индексов subroutine. |
| `program`, `location` | Программа и location uniform. Варианты без program изменяют текущую программу. |
| `v0`, `v1`, `v2`, `v3`, `x`, `y`, `z`, `w` | Отдельные компоненты скалярного или векторного значения. |
| `cb`, `ub_slot`, `data`, `buffer` | Командный буфер, слот uniform-блока и передаваемый блок данных. length ограничивает копируемые данные в байтах. |
| `shadertype`, `indices` | Стадия shader и массив индексов subroutine для её uniform-позиций. |

- [`image\gpu\glProgramUniform3f`](../../docs/core_catalog/bindings/image.lm2#L11164)
- [`image\gpu\glProgramUniform3fEXT`](../../docs/core_catalog/bindings/image.lm2#L11169)
- [`image\gpu\glProgramUniform3fv`](../../docs/core_catalog/bindings/image.lm2#L10535)
- [`image\gpu\glProgramUniform3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L10540)
- [`image\gpu\glProgramUniform3i`](../../docs/core_catalog/bindings/image.lm2#L9487)
- [`image\gpu\glProgramUniform3i64ARB`](../../docs/core_catalog/bindings/image.lm2#L11183)
- [`image\gpu\glProgramUniform3i64NV`](../../docs/core_catalog/bindings/image.lm2#L11188)
- [`image\gpu\glProgramUniform3i64vARB`](../../docs/core_catalog/bindings/image.lm2#L10545)
- [`image\gpu\glProgramUniform3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L10550)
- [`image\gpu\glProgramUniform3iEXT`](../../docs/core_catalog/bindings/image.lm2#L9492)
- [`image\gpu\glProgramUniform3iv`](../../docs/core_catalog/bindings/image.lm2#L10555)
- [`image\gpu\glProgramUniform3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L10560)
- [`image\gpu\glProgramUniform3ui`](../../docs/core_catalog/bindings/image.lm2#L13678)
- [`image\gpu\glProgramUniform3ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L11193)
- [`image\gpu\glProgramUniform3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L11198)
- [`image\gpu\glProgramUniform3ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L10565)
- [`image\gpu\glProgramUniform3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L10570)
- [`image\gpu\glProgramUniform3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L13683)
- [`image\gpu\glProgramUniform3uiv`](../../docs/core_catalog/bindings/image.lm2#L10575)
- [`image\gpu\glProgramUniform3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L10580)
- [`image\gpu\glProgramUniform4d`](../../docs/core_catalog/bindings/image.lm2#L9147)
- [`image\gpu\glProgramUniform4dEXT`](../../docs/core_catalog/bindings/image.lm2#L9162)
- [`image\gpu\glProgramUniform4dv`](../../docs/core_catalog/bindings/image.lm2#L10585)
- [`image\gpu\glProgramUniform4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L10590)
- [`image\gpu\glProgramUniform4f`](../../docs/core_catalog/bindings/image.lm2#L11114)
- [`image\gpu\glProgramUniform4fEXT`](../../docs/core_catalog/bindings/image.lm2#L11119)
- [`image\gpu\glProgramUniform4fv`](../../docs/core_catalog/bindings/image.lm2#L10595)
- [`image\gpu\glProgramUniform4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L10600)
- [`image\gpu\glProgramUniform4i`](../../docs/core_catalog/bindings/image.lm2#L9560)
- [`image\gpu\glProgramUniform4i64ARB`](../../docs/core_catalog/bindings/image.lm2#L11134)
- [`image\gpu\glProgramUniform4i64NV`](../../docs/core_catalog/bindings/image.lm2#L11139)
- [`image\gpu\glProgramUniform4i64vARB`](../../docs/core_catalog/bindings/image.lm2#L10605)
- [`image\gpu\glProgramUniform4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L10610)
- [`image\gpu\glProgramUniform4iEXT`](../../docs/core_catalog/bindings/image.lm2#L9565)
- [`image\gpu\glProgramUniform4iv`](../../docs/core_catalog/bindings/image.lm2#L10615)
- [`image\gpu\glProgramUniform4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L10620)
- [`image\gpu\glProgramUniform4ui`](../../docs/core_catalog/bindings/image.lm2#L13699)
- [`image\gpu\glProgramUniform4ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L11144)
- [`image\gpu\glProgramUniform4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L11149)
- [`image\gpu\glProgramUniform4ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L10625)
- [`image\gpu\glProgramUniform4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L10630)
- [`image\gpu\glProgramUniform4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L13704)
- [`image\gpu\glProgramUniform4uiv`](../../docs/core_catalog/bindings/image.lm2#L10635)
- [`image\gpu\glProgramUniform4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L10640)
- [`image\gpu\glProgramUniformHandleui64ARB`](../../docs/core_catalog/bindings/image.lm2#L11042)
- [`image\gpu\glProgramUniformHandleui64IMG`](../../docs/core_catalog/bindings/image.lm2#L11047)
- [`image\gpu\glProgramUniformHandleui64NV`](../../docs/core_catalog/bindings/image.lm2#L11052)
- [`image\gpu\glProgramUniformHandleui64vARB`](../../docs/core_catalog/bindings/image.lm2#L10658)
- [`image\gpu\glProgramUniformHandleui64vIMG`](../../docs/core_catalog/bindings/image.lm2#L10663)
- [`image\gpu\glProgramUniformHandleui64vNV`](../../docs/core_catalog/bindings/image.lm2#L10668)
- [`image\gpu\glProgramUniformui64NV`](../../docs/core_catalog/bindings/image.lm2#L11057)
- [`image\gpu\glProgramUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L10645)
- [`image\gpu\glUniform1d`](../../docs/core_catalog/bindings/image.lm2#L3672)
- [`image\gpu\glUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L3877)
- [`image\gpu\glUniform1f`](../../docs/core_catalog/bindings/image.lm2#L4332)
- [`image\gpu\glUniform1fARB`](../../docs/core_catalog/bindings/image.lm2#L4337)
- [`image\gpu\glUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L3882)
- [`image\gpu\glUniform1fvARB`](../../docs/core_catalog/bindings/image.lm2#L3887)
- [`image\gpu\glUniform1i`](../../docs/core_catalog/bindings/image.lm2#L3319)
- [`image\gpu\glUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L4374)
- [`image\gpu\glUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L4379)
- [`image\gpu\glUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L3892)
- [`image\gpu\glUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L3897)
- [`image\gpu\glUniform1iARB`](../../docs/core_catalog/bindings/image.lm2#L3324)
- [`image\gpu\glUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L3902)
- [`image\gpu\glUniform1ivARB`](../../docs/core_catalog/bindings/image.lm2#L3907)
- [`image\gpu\glUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L5544)
- [`image\gpu\glUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L4384)
- [`image\gpu\glUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L4389)
- [`image\gpu\glUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L3912)
- [`image\gpu\glUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L3917)
- [`image\gpu\glUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L5549)
- [`image\gpu\glUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L3922)
- [`image\gpu\glUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L3927)
- [`image\gpu\glUniform2d`](../../docs/core_catalog/bindings/image.lm2#L3685)
- [`image\gpu\glUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L3932)
- [`image\gpu\glUniform2f`](../../docs/core_catalog/bindings/image.lm2#L4528)
- [`image\gpu\glUniform2fARB`](../../docs/core_catalog/bindings/image.lm2#L4533)
- [`image\gpu\glUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L3937)
- [`image\gpu\glUniform2fvARB`](../../docs/core_catalog/bindings/image.lm2#L3942)
- [`image\gpu\glUniform2i`](../../docs/core_catalog/bindings/image.lm2#L3336)
- [`image\gpu\glUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L4545)
- [`image\gpu\glUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L4550)
- [`image\gpu\glUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L3947)
- [`image\gpu\glUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L3952)
- [`image\gpu\glUniform2iARB`](../../docs/core_catalog/bindings/image.lm2#L3341)
- [`image\gpu\glUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L3957)
- [`image\gpu\glUniform2ivARB`](../../docs/core_catalog/bindings/image.lm2#L3962)
- [`image\gpu\glUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L5868)
- [`image\gpu\glUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L4555)
- [`image\gpu\glUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L4560)
- [`image\gpu\glUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L3967)
- [`image\gpu\glUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L3972)
- [`image\gpu\glUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L5873)
- [`image\gpu\glUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L3977)
- [`image\gpu\glUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L3982)
- [`image\gpu\glUniform3d`](../../docs/core_catalog/bindings/image.lm2#L3711)
- [`image\gpu\glUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L3987)
- [`image\gpu\glUniform3f`](../../docs/core_catalog/bindings/image.lm2#L4403)
- [`image\gpu\glUniform3fARB`](../../docs/core_catalog/bindings/image.lm2#L4408)
- [`image\gpu\glUniform3fv`](../../docs/core_catalog/bindings/image.lm2#L3992)
- [`image\gpu\glUniform3fvARB`](../../docs/core_catalog/bindings/image.lm2#L3997)
- [`image\gpu\glUniform3i`](../../docs/core_catalog/bindings/image.lm2#L3354)
- [`image\gpu\glUniform3i64ARB`](../../docs/core_catalog/bindings/image.lm2#L4421)
- [`image\gpu\glUniform3i64NV`](../../docs/core_catalog/bindings/image.lm2#L4426)
- [`image\gpu\glUniform3i64vARB`](../../docs/core_catalog/bindings/image.lm2#L4002)
- [`image\gpu\glUniform3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L4007)
- [`image\gpu\glUniform3iARB`](../../docs/core_catalog/bindings/image.lm2#L3359)
- [`image\gpu\glUniform3iv`](../../docs/core_catalog/bindings/image.lm2#L4012)
- [`image\gpu\glUniform3ivARB`](../../docs/core_catalog/bindings/image.lm2#L4017)
- [`image\gpu\glUniform3ui`](../../docs/core_catalog/bindings/image.lm2#L5887)
- [`image\gpu\glUniform3ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L4431)
- [`image\gpu\glUniform3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L4436)
- [`image\gpu\glUniform3ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L4022)
- [`image\gpu\glUniform3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L4027)
- [`image\gpu\glUniform3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L5892)
- [`image\gpu\glUniform3uiv`](../../docs/core_catalog/bindings/image.lm2#L4032)
- [`image\gpu\glUniform3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L4037)
- [`image\gpu\glUniform4d`](../../docs/core_catalog/bindings/image.lm2#L3726)
- [`image\gpu\glUniform4dv`](../../docs/core_catalog/bindings/image.lm2#L4042)
- [`image\gpu\glUniform4f`](../../docs/core_catalog/bindings/image.lm2#L4451)
- [`image\gpu\glUniform4fARB`](../../docs/core_catalog/bindings/image.lm2#L4456)
- [`image\gpu\glUniform4fv`](../../docs/core_catalog/bindings/image.lm2#L4047)
- [`image\gpu\glUniform4fvARB`](../../docs/core_catalog/bindings/image.lm2#L4052)
- [`image\gpu\glUniform4i`](../../docs/core_catalog/bindings/image.lm2#L3373)
- [`image\gpu\glUniform4i64ARB`](../../docs/core_catalog/bindings/image.lm2#L4470)
- [`image\gpu\glUniform4i64NV`](../../docs/core_catalog/bindings/image.lm2#L4475)
- [`image\gpu\glUniform4i64vARB`](../../docs/core_catalog/bindings/image.lm2#L4057)
- [`image\gpu\glUniform4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L4062)
- [`image\gpu\glUniform4iARB`](../../docs/core_catalog/bindings/image.lm2#L3378)
- [`image\gpu\glUniform4iv`](../../docs/core_catalog/bindings/image.lm2#L4067)
- [`image\gpu\glUniform4ivARB`](../../docs/core_catalog/bindings/image.lm2#L4072)
- [`image\gpu\glUniform4ui`](../../docs/core_catalog/bindings/image.lm2#L5907)
- [`image\gpu\glUniform4ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L4480)
- [`image\gpu\glUniform4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L4485)
- [`image\gpu\glUniform4ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L4077)
- [`image\gpu\glUniform4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L4082)
- [`image\gpu\glUniform4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L5912)
- [`image\gpu\glUniform4uiv`](../../docs/core_catalog/bindings/image.lm2#L4087)
- [`image\gpu\glUniform4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L4092)
- [`image\gpu\glUniformBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L12447)
- [`image\gpu\glUniformHandleui64ARB`](../../docs/core_catalog/bindings/image.lm2#L4348)
- [`image\gpu\glUniformHandleui64IMG`](../../docs/core_catalog/bindings/image.lm2#L4353)
- [`image\gpu\glUniformHandleui64NV`](../../docs/core_catalog/bindings/image.lm2#L4358)
- [`image\gpu\glUniformHandleui64vARB`](../../docs/core_catalog/bindings/image.lm2#L4097)
- [`image\gpu\glUniformHandleui64vIMG`](../../docs/core_catalog/bindings/image.lm2#L4102)
- [`image\gpu\glUniformHandleui64vNV`](../../docs/core_catalog/bindings/image.lm2#L4107)
- [`image\gpu\glUniformSubroutinesuiv`](../../docs/core_catalog/bindings/image.lm2#L11680)
- [`image\gpu\glUniformui64NV`](../../docs/core_catalog/bindings/image.lm2#L4363)
- [`image\gpu\glUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L4112)
- [`image\gpu\scb_apply_uniforms`](../../docs/core_catalog/bindings/image.lm2#L63756)
- [`image\gpu\sg_apply_uniforms`](../../docs/core_catalog/bindings/image.lm2#L63599)

<a id="family-shaders-program-storage"></a>
### Загрузка и размещение программы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `shader`, `programs` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `pEntryPoint`, `pConstantIndex`, `pConstantValue`, `numSpecializationConstants` | Точка входа SPIR-V и параллельные массивы номеров/значений констант специализации с их количеством. |
| `n` | Количество объектов/ёмкость списка и выходные признаки размещения в памяти GPU. |

- [`image\gpu\glRequestResidentProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L5028)
- [`image\gpu\glSpecializeShader`](../../docs/core_catalog/bindings/image.lm2#L17018)
- [`image\gpu\glSpecializeShaderARB`](../../docs/core_catalog/bindings/image.lm2#L17023)

<a id="family-shaders-program-params"></a>
### Параметры программ расширений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Программа, категория/номер параметра, номер привязки или слова параметра. |
| `limit` | Предельное число вершин, которое программа может сформировать. |

- [`image\gpu\glProgramVertexLimitNV`](../../docs/core_catalog/bindings/image.lm2#L8975)

<a id="family-shaders-components"></a>
### Компоненты и перестановки значений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `res`, `in` | Регистр результата, источник и индекс извлекаемой/вставляемой компоненты. |
| `outX`, `outY`, `outZ`, `outW` | Выбор компонентов источника для компонент результата X/Y/Z/W. |
| `index`, `swizzlex`, `swizzley`, `swizzlez`, `swizzlew` | Индекс viewport и перестановка/знаки его четырёх координат. |

- [`image\gpu\glSwizzleEXT`](../../docs/core_catalog/bindings/image.lm2#L31330)
- [`image\gpu\glViewportSwizzleNV`](../../docs/core_catalog/bindings/image.lm2#L30174)

<a id="family-shaders-variants"></a>
### Константы и вариантные входы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `dst` | Идентификатор константы или variant-входа. |
| `type`, `value`, `addr` | Тип компонента и массив значения либо выходное место адреса данных. |
| `buffer`, `offset`, `stride` | Буфер, начальное смещение и шаг между записями в байтах. |

- [`image\gpu\glSetFragmentShaderConstantATI`](../../docs/core_catalog/bindings/image.lm2#L15187)
- [`image\gpu\glSetInvariantEXT`](../../docs/core_catalog/bindings/image.lm2#L20328)
- [`image\gpu\glSetLocalConstantEXT`](../../docs/core_catalog/bindings/image.lm2#L20333)
- [`image\gpu\glVariantArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L19408)
- [`image\gpu\glVariantPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L23430)
- [`image\gpu\glVariantbvEXT`](../../docs/core_catalog/bindings/image.lm2#L15198)
- [`image\gpu\glVariantdvEXT`](../../docs/core_catalog/bindings/image.lm2#L15203)
- [`image\gpu\glVariantfvEXT`](../../docs/core_catalog/bindings/image.lm2#L15208)
- [`image\gpu\glVariantivEXT`](../../docs/core_catalog/bindings/image.lm2#L15213)
- [`image\gpu\glVariantsvEXT`](../../docs/core_catalog/bindings/image.lm2#L15218)
- [`image\gpu\glVariantubvEXT`](../../docs/core_catalog/bindings/image.lm2#L15223)
- [`image\gpu\glVariantuivEXT`](../../docs/core_catalog/bindings/image.lm2#L15228)
- [`image\gpu\glVariantusvEXT`](../../docs/core_catalog/bindings/image.lm2#L15233)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
