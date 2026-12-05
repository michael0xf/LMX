# Шейдеры, программы и uniform — 2

Шейдеры, программы и uniform — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L70158) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L3117) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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
### Связывание стадий и выбор программы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `program`, `programObj`, `pipeline` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `stages`, `type` | Маска стадий pipeline или тип подключаемой стадии/ресурса. |
| `uniformBlockIndex`, `uniformBlockBinding`, `storageBlockIndex`, `storageBlockBinding` | Индекс/имя блока параметров и номер привязки его буфера. Uniform- и storage-блоки имеют отдельные привязки. |
| `op`, `arg1`, `arg2`, `arg3` | Операция расширения shader-assembly и идентификаторы её операндов; Rep выбирает компонент, Mod — преобразование операнда. |
| `res` | Регистр результата и маска/модификатор записи, номер цветовой константы либо слот ресурса. |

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
### Матрицы uniform

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `transpose` | В OpenGL false читает компоненты по столбцам, true транспонирует вход по строкам. В OpenGL ES передаётся false. |
| `program`, `location` | Программа и location матрицы либо начала массива матриц. |
| `count`, `value` | Число матриц и их последовательные компоненты. В имени MatrixCxR C означает число столбцов, R — число строк. |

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
### Скалярные и векторные uniform

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `count`, `value`, `values` | Массив значений и число scalar/vector-записей: один элемент Uniform3*v содержит три компонента. В UniformSubroutinesuiv count задаёт число индексов subroutine. |
| `program`, `location` | Программа и location uniform. Варианты без program изменяют текущую программу. |
| `v0`, `v1`, `v2`, `v3`, `x`, `y`, `z`, `w` | Отдельные компоненты скалярного или векторного значения. |
| `cb`, `ub_slot`, `data`, `buffer` | Командный буфер, слот uniform-блока и передаваемый блок данных. length ограничивает копируемые данные в байтах. |
| `shadertype`, `indices` | Стадия shader и массив индексов subroutine для её uniform-позиций. |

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
### Загрузка и размещение программы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `shader`, `programs` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `pEntryPoint`, `pConstantIndex`, `pConstantValue`, `numSpecializationConstants` | Точка входа SPIR-V и параллельные массивы номеров/значений констант специализации с их количеством. |
| `n` | Количество объектов/ёмкость списка и выходные признаки размещения в памяти GPU. |

- [`image\gpu\glRequestResidentProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L80476)
- [`image\gpu\glSpecializeShader`](../../docs/core_catalog/bindings/image.lm2#L80596)
- [`image\gpu\glSpecializeShaderARB`](../../docs/core_catalog/bindings/image.lm2#L80597)

<a id="family-shaders-program-params"></a>
### Параметры программ расширений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Программа, категория/номер параметра, номер привязки или слова параметра. |
| `limit` | Предельное число вершин, которое программа может сформировать. |

- [`image\gpu\glProgramVertexLimitNV`](../../docs/core_catalog/bindings/image.lm2#L80371)

<a id="family-shaders-components"></a>
### Компоненты и перестановки значений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `res`, `in` | Регистр результата, источник и индекс извлекаемой/вставляемой компоненты. |
| `outX`, `outY`, `outZ`, `outW` | Выбор компонентов источника для компонент результата X/Y/Z/W. |
| `index`, `swizzlex`, `swizzley`, `swizzlez`, `swizzlew` | Индекс viewport и перестановка/знаки его четырёх координат. |

- [`image\gpu\glSwizzleEXT`](../../docs/core_catalog/bindings/image.lm2#L80626)
- [`image\gpu\glViewportSwizzleNV`](../../docs/core_catalog/bindings/image.lm2#L81410)

<a id="family-shaders-variants"></a>
### Константы и вариантные входы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `dst` | Идентификатор константы или variant-входа. |
| `type`, `value`, `addr` | Тип компонента и массив значения либо выходное место адреса данных. |
| `buffer`, `offset`, `stride` | Буфер, начальное смещение и шаг между записями в байтах. |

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

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
