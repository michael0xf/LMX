# Шейдеры, программы и uniform — 1

Шейдеры, программы и uniform — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2834) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-shaders"></a>
## Шейдеры, программы и uniform

Шейдер описывает одну стадию вычислений, программа объединяет стадии. Uniform передаёт небольшие общие параметры: числа, векторы и матрицы. Сначала подготовьте программу, затем получите нужные параметры и задайте их значения.

<a id="family-shaders-lifetime"></a>
### Создание и компиляция

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `shader`, `shaderObj`, `program`, `programs`, `pipelines`, `obj` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `type`, `shaderType`, `shadertype`, `createinfo` | Стадия shader и описание создаваемого объекта: исходный код/байткод, точка входа и ресурсы. |
| `source`, `string`, `strings`, `count`, `length`, `binary`, `binaryFormat` | Массив строк исходника и их длины либо бинарный код с длиной и форматом. count у ShaderSource — число строк, у ShaderBinary — число shader-объектов. |
| `n`, `id`, `index`, `name`, `namelen`, `path`, `programInterface`, `propCount`, `props`, `params`, `bufSize`, `maxLength` | Количество/номер объекта, имя ресурса и его длина либо интерфейс и список запрашиваемых свойств. bufSize/maxLength ограничивают выходной массив. |

- [`image\gpu\CreateGPUShader`](../../docs/core_catalog/bindings/image.lm2#L27314) — Создать шейдер для графического конвейера.
- [`image\gpu\ReleaseGPUShader`](../../docs/core_catalog/bindings/image.lm2#L27373) — Освободить шейдер после завершения использующих его операций.
- [`image\gpu\glCompileShader`](../../docs/core_catalog/bindings/image.lm2#L31427)
- [`image\gpu\glCompileShaderARB`](../../docs/core_catalog/bindings/image.lm2#L31447)
- [`image\gpu\glCompileShaderIncludeARB`](../../docs/core_catalog/bindings/image.lm2#L12299)
- [`image\gpu\glCreateProgram`](../../docs/core_catalog/bindings/image.lm2#L24612)
- [`image\gpu\glCreateProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L24617)
- [`image\gpu\glCreateProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L4966)
- [`image\gpu\glCreateShader`](../../docs/core_catalog/bindings/image.lm2#L32266)
- [`image\gpu\glCreateShaderObjectARB`](../../docs/core_catalog/bindings/image.lm2#L31457)
- [`image\gpu\glCreateShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L16760)
- [`image\gpu\glCreateShaderProgramv`](../../docs/core_catalog/bindings/image.lm2#L11815)
- [`image\gpu\glCreateShaderProgramvEXT`](../../docs/core_catalog/bindings/image.lm2#L11820)
- [`image\gpu\glDeleteFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L29958)
- [`image\gpu\glDeleteNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L5171)
- [`image\gpu\glDeleteObjectARB`](../../docs/core_catalog/bindings/image.lm2#L30661)
- [`image\gpu\glDeleteProgram`](../../docs/core_catalog/bindings/image.lm2#L31079)
- [`image\gpu\glDeleteProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L4971)
- [`image\gpu\glDeleteProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L4976)
- [`image\gpu\glDeleteProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L5008)
- [`image\gpu\glDeleteProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L5013)
- [`image\gpu\glDeleteShader`](../../docs/core_catalog/bindings/image.lm2#L31432)
- [`image\gpu\glDeleteVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L29963)
- [`image\gpu\glExtGetProgramBinarySourceQCOM`](../../docs/core_catalog/bindings/image.lm2#L22101)
- [`image\gpu\glExtIsProgramBinaryQCOM`](../../docs/core_catalog/bindings/image.lm2#L31084)
- [`image\gpu\glGetProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L12037)
- [`image\gpu\glGetProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L12042)
- [`image\gpu\glGetProgramResourceIndex`](../../docs/core_catalog/bindings/image.lm2#L20831)
- [`image\gpu\glGetProgramResourceLocation`](../../docs/core_catalog/bindings/image.lm2#L20836)
- [`image\gpu\glGetProgramResourceLocationIndex`](../../docs/core_catalog/bindings/image.lm2#L20841)
- [`image\gpu\glGetProgramResourceLocationIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L20846)
- [`image\gpu\glGetProgramResourceName`](../../docs/core_catalog/bindings/image.lm2#L22868)
- [`image\gpu\glGetProgramResourcefvNV`](../../docs/core_catalog/bindings/image.lm2#L22825)
- [`image\gpu\glGetProgramResourceiv`](../../docs/core_catalog/bindings/image.lm2#L22830)
- [`image\gpu\glGetShaderSource`](../../docs/core_catalog/bindings/image.lm2#L12281)
- [`image\gpu\glGetShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L12172)
- [`image\gpu\glGetTranslatedShaderSourceANGLE`](../../docs/core_catalog/bindings/image.lm2#L12286)
- [`image\gpu\glMaxShaderCompilerThreadsARB`](../../docs/core_catalog/bindings/image.lm2#L29584)
- [`image\gpu\glMaxShaderCompilerThreadsKHR`](../../docs/core_catalog/bindings/image.lm2#L29589)
- [`image\gpu\glProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L21960)
- [`image\gpu\glProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L21965)

<a id="family-shaders-link"></a>
### Связывание стадий и выбор программы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `size`, `type` | Выходы GetActiveUniform/ARB: число значений uniform и GLSL-тип одного значения; например, один vec3 имеет size = 1. |
| `shader`, `shaders`, `program`, `programObj`, `pipeline`, `obj`, `containerObj`, `attachedObj` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `target`, `shadertype` | Маска стадий pipeline или тип подключаемой стадии/ресурса. |
| `uniformBlockIndex`, `uniformBlockName` | Индекс/имя блока параметров и номер привязки его буфера. Uniform- и storage-блоки имеют отдельные привязки. |
| `uniformIndex`, `uniformIndices`, `uniformName`, `uniformCount`, `index`, `count` | Индексы/имена параметров и число проверяемых параметров или присоединённых shader-объектов. |
| `op`, `arg1`, `arg2`, `arg3`, `arg1Rep`, `arg2Rep`, `arg3Rep`, `arg1Mod`, `arg2Mod`, `arg3Mod` | Операция расширения shader-assembly и идентификаторы её операндов; Rep выбирает компонент, Mod — преобразование операнда. |
| `dst`, `dstMask`, `dstMod`, `color`, `colorNumber`, `slot_index` | Регистр результата и маска/модификатор записи, номер цветовой константы либо слот ресурса. |
| `data`, `state`, `value`, `values`, `pname`, `params`, `id`, `name`, `length`, `range`, `bufSize`, `maxCount`, `maxLength` | Данные параметра/состояния и выходные сведения о программе. length/size/range описывают результат; bufSize/maxCount/maxLength ограничивают выходную память. |

- [`image\gpu\SetGPURenderStateFragmentUniforms`](../../docs/core_catalog/bindings/image.lm2#L7753) — Задать переменные uniform фрагментного шейдера в пользовательском состоянии рендеринга GPU.
- [`image\gpu\glActiveProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L31074)
- [`image\gpu\glActiveShaderProgram`](../../docs/core_catalog/bindings/image.lm2#L30997)
- [`image\gpu\glActiveShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L31002)
- [`image\gpu\glAlphaFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L30761)
- [`image\gpu\glAlphaFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L30800)
- [`image\gpu\glAlphaFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L30782)
- [`image\gpu\glAttachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L29574)
- [`image\gpu\glAttachShader`](../../docs/core_catalog/bindings/image.lm2#L31140)
- [`image\gpu\glBeginFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L24592)
- [`image\gpu\glBeginVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L24597)
- [`image\gpu\glBindFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L20778)
- [`image\gpu\glBindFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L20783)
- [`image\gpu\glBindFragDataLocationIndexed`](../../docs/core_catalog/bindings/image.lm2#L23469)
- [`image\gpu\glBindFragDataLocationIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23474)
- [`image\gpu\glBindFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L29948)
- [`image\gpu\glBindParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L32405)
- [`image\gpu\glBindProgramARB`](../../docs/core_catalog/bindings/image.lm2#L31972)
- [`image\gpu\glBindProgramNV`](../../docs/core_catalog/bindings/image.lm2#L31755)
- [`image\gpu\glBindProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L30961)
- [`image\gpu\glBindProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L30966)
- [`image\gpu\glBindVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L29953)
- [`image\gpu\glColorFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L30746)
- [`image\gpu\glColorFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L30730)
- [`image\gpu\glColorFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L30711)
- [`image\gpu\glDetachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L29563)
- [`image\gpu\glDetachShader`](../../docs/core_catalog/bindings/image.lm2#L31145)
- [`image\gpu\glEndFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L24647)
- [`image\gpu\glEndVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L24677)
- [`image\gpu\glGenVertexShadersEXT`](../../docs/core_catalog/bindings/image.lm2#L31220)
- [`image\gpu\glGetActiveSubroutineName`](../../docs/core_catalog/bindings/image.lm2#L22883)
- [`image\gpu\glGetActiveSubroutineUniformName`](../../docs/core_catalog/bindings/image.lm2#L22888)
- [`image\gpu\glGetActiveSubroutineUniformiv`](../../docs/core_catalog/bindings/image.lm2#L24370)
- [`image\gpu\glGetActiveUniform`](../../docs/core_catalog/bindings/image.lm2#L18900)
- [`image\gpu\glGetActiveUniformARB`](../../docs/core_catalog/bindings/image.lm2#L18879)
- [`image\gpu\glGetActiveUniformBlockName`](../../docs/core_catalog/bindings/image.lm2#L18784)
- [`image\gpu\glGetActiveUniformBlockiv`](../../docs/core_catalog/bindings/image.lm2#L23587)
- [`image\gpu\glGetActiveUniformName`](../../docs/core_catalog/bindings/image.lm2#L18798)
- [`image\gpu\glGetActiveUniformsiv`](../../docs/core_catalog/bindings/image.lm2#L12385)
- [`image\gpu\glGetAttachedShaders`](../../docs/core_catalog/bindings/image.lm2#L12216)
- [`image\gpu\glLinkProgram`](../../docs/core_catalog/bindings/image.lm2#L31099)
- [`image\gpu\glLinkProgramARB`](../../docs/core_catalog/bindings/image.lm2#L31119)
- [`image\gpu\glProgramParameteri`](../../docs/core_catalog/bindings/image.lm2#L17401)
- [`image\gpu\glProgramParameteriARB`](../../docs/core_catalog/bindings/image.lm2#L17406)
- [`image\gpu\glProgramParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L17411)
- [`image\gpu\glGetAttachedObjectsARB`](../../docs/core_catalog/bindings/image.lm2#L12084)

<a id="family-shaders-query"></a>
### Поиск параметров и сведения о программе

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `shader`, `program`, `programObj`, `pipeline` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `name`, `namelen`, `uniformBlockName`, `uniformNames`, `uniformIndices`, `uniformCount`, `location`, `index`, `id` | Имя параметра/блока, индекс или location. При пакетном запросе передаются массив имён/индексов и количество. |
| `programInterface`, `pname`, `cap`, `target`, `shadertype`, `precisiontype` | Интерфейс программы, выбранное свойство/возможность и тип точности, для которых запрашиваются сведения. |
| `bufSize`, `length`, `len`, `stringlen`, `infoLog`, `string`, `data`, `param`, `params`, `value`, `values`, `range`, `precision` | Выходные данные запроса: журнал, строка, значение, диапазон и точность. bufSize задаёт ёмкость буфера, length/stringlen возвращает фактическую длину. |

- [`image\gpu\GetGPUShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L27244)
- [`image\gpu\glGetFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L16258)
- [`image\gpu\glGetFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L16263)
- [`image\gpu\glGetInvariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L20345)
- [`image\gpu\glGetInvariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L20350)
- [`image\gpu\glGetInvariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L20355)
- [`image\gpu\glGetLocalConstantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L20360)
- [`image\gpu\glGetLocalConstantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L20365)
- [`image\gpu\glGetLocalConstantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L20370)
- [`image\gpu\glGetNamedProgramLocalParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L23513)
- [`image\gpu\glGetNamedProgramLocalParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L23518)
- [`image\gpu\glGetNamedProgramLocalParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L23523)
- [`image\gpu\glGetNamedProgramLocalParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L23528)
- [`image\gpu\glGetNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L23574)
- [`image\gpu\glGetNamedProgramivEXT`](../../docs/core_catalog/bindings/image.lm2#L23561)
- [`image\gpu\glGetNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L5331)
- [`image\gpu\glGetNamedStringivARB`](../../docs/core_catalog/bindings/image.lm2#L5517)
- [`image\gpu\glGetProgramEnvParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L21191)
- [`image\gpu\glGetProgramEnvParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L21196)
- [`image\gpu\glGetProgramEnvParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L21201)
- [`image\gpu\glGetProgramEnvParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L21206)
- [`image\gpu\glGetProgramInfoLog`](../../docs/core_catalog/bindings/image.lm2#L12203)
- [`image\gpu\glGetProgramInterfaceiv`](../../docs/core_catalog/bindings/image.lm2#L23487)
- [`image\gpu\glGetProgramLocalParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L21211)
- [`image\gpu\glGetProgramLocalParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L21216)
- [`image\gpu\glGetProgramLocalParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L21221)
- [`image\gpu\glGetProgramLocalParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L21226)
- [`image\gpu\glGetProgramNamedParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L12123)
- [`image\gpu\glGetProgramNamedParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L12128)
- [`image\gpu\glGetProgramParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L23734)
- [`image\gpu\glGetProgramParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L23739)
- [`image\gpu\glGetProgramPipelineInfoLog`](../../docs/core_catalog/bindings/image.lm2#L12185)
- [`image\gpu\glGetProgramPipelineInfoLogEXT`](../../docs/core_catalog/bindings/image.lm2#L12190)
- [`image\gpu\glGetProgramPipelineiv`](../../docs/core_catalog/bindings/image.lm2#L20705)
- [`image\gpu\glGetProgramPipelineivEXT`](../../docs/core_catalog/bindings/image.lm2#L20710)
- [`image\gpu\glGetProgramStageiv`](../../docs/core_catalog/bindings/image.lm2#L23500)
- [`image\gpu\glGetProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L21707)
- [`image\gpu\glGetProgramStringNV`](../../docs/core_catalog/bindings/image.lm2#L20316)
- [`image\gpu\glGetProgramSubroutineParameteruivNV`](../../docs/core_catalog/bindings/image.lm2#L21179)
- [`image\gpu\glGetProgramiv`](../../docs/core_catalog/bindings/image.lm2#L20819)
- [`image\gpu\glGetProgramivARB`](../../docs/core_catalog/bindings/image.lm2#L21515)
- [`image\gpu\glGetProgramivNV`](../../docs/core_catalog/bindings/image.lm2#L20244)
- [`image\gpu\glGetShaderInfoLog`](../../docs/core_catalog/bindings/image.lm2#L12268)
- [`image\gpu\glGetShaderPrecisionFormat`](../../docs/core_catalog/bindings/image.lm2#L22114)
- [`image\gpu\glGetShaderiv`](../../docs/core_catalog/bindings/image.lm2#L21049)
- [`image\gpu\glGetSubroutineIndex`](../../docs/core_catalog/bindings/image.lm2#L20858)
- [`image\gpu\glGetSubroutineUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L20863)
- [`image\gpu\glGetUniformBlockIndex`](../../docs/core_catalog/bindings/image.lm2#L16284)
- [`image\gpu\glGetUniformBufferSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L8937)
- [`image\gpu\glGetUniformIndices`](../../docs/core_catalog/bindings/image.lm2#L12229)
- [`image\gpu\glGetUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L16268)
- [`image\gpu\glGetUniformLocationARB`](../../docs/core_catalog/bindings/image.lm2#L16227)
- [`image\gpu\glGetUniformOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L8942)
- [`image\gpu\glGetUniformSubroutineuiv`](../../docs/core_catalog/bindings/image.lm2#L11692)
- [`image\gpu\glGetUniformdv`](../../docs/core_catalog/bindings/image.lm2#L11628)
- [`image\gpu\glGetUniformfv`](../../docs/core_catalog/bindings/image.lm2#L11633)
- [`image\gpu\glGetUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L11611)
- [`image\gpu\glGetUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L11638)
- [`image\gpu\glGetUniformi64vNV`](../../docs/core_catalog/bindings/image.lm2#L11643)
- [`image\gpu\glGetUniformiv`](../../docs/core_catalog/bindings/image.lm2#L11648)
- [`image\gpu\glGetUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L11616)
- [`image\gpu\glGetUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L11653)
- [`image\gpu\glGetUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L11658)
- [`image\gpu\glGetUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L11663)
- [`image\gpu\glGetUniformuivEXT`](../../docs/core_catalog/bindings/image.lm2#L11668)
- [`image\gpu\glGetVariantArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L20299)
- [`image\gpu\glGetVariantArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L20304)
- [`image\gpu\glGetVariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L20375)
- [`image\gpu\glGetVariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L20380)
- [`image\gpu\glGetVariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L20385)
- [`image\gpu\glGetVariantPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L20390)
- [`image\gpu\glGetnUniformdv`](../../docs/core_catalog/bindings/image.lm2#L10322)
- [`image\gpu\glGetnUniformdvARB`](../../docs/core_catalog/bindings/image.lm2#L10327)
- [`image\gpu\glGetnUniformfv`](../../docs/core_catalog/bindings/image.lm2#L10332)
- [`image\gpu\glGetnUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L10337)
- [`image\gpu\glGetnUniformfvEXT`](../../docs/core_catalog/bindings/image.lm2#L10342)
- [`image\gpu\glGetnUniformfvKHR`](../../docs/core_catalog/bindings/image.lm2#L10347)
- [`image\gpu\glGetnUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L10352)
- [`image\gpu\glGetnUniformiv`](../../docs/core_catalog/bindings/image.lm2#L10357)
- [`image\gpu\glGetnUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L10362)
- [`image\gpu\glGetnUniformivEXT`](../../docs/core_catalog/bindings/image.lm2#L10367)
- [`image\gpu\glGetnUniformivKHR`](../../docs/core_catalog/bindings/image.lm2#L10372)
- [`image\gpu\glGetnUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L10377)
- [`image\gpu\glGetnUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L10382)
- [`image\gpu\glGetnUniformuivARB`](../../docs/core_catalog/bindings/image.lm2#L10387)
- [`image\gpu\glGetnUniformuivKHR`](../../docs/core_catalog/bindings/image.lm2#L10392)
- [`image\gpu\glIsNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L5176)
- [`image\gpu\glIsProgram`](../../docs/core_catalog/bindings/image.lm2#L31089)
- [`image\gpu\glIsProgramARB`](../../docs/core_catalog/bindings/image.lm2#L31094)
- [`image\gpu\glIsProgramNV`](../../docs/core_catalog/bindings/image.lm2#L29983)
- [`image\gpu\glIsProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L30971)
- [`image\gpu\glIsProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L30976)
- [`image\gpu\glIsShader`](../../docs/core_catalog/bindings/image.lm2#L31437)
- [`image\gpu\glIsVariantEnabledEXT`](../../docs/core_catalog/bindings/image.lm2#L30019)

<a id="family-shaders-uniform"></a>
### Скалярные и векторные uniform

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `count`, `value` | Массив значений и число scalar/vector-записей: один элемент Uniform3*v содержит три компонента. В UniformSubroutinesuiv count задаёт число индексов subroutine. |
| `program`, `location` | Программа и location uniform. Варианты без program изменяют текущую программу. |
| `v0`, `v1`, `v2`, `x`, `y`, `z` | Отдельные компоненты скалярного или векторного значения. |
| `command_buffer`, `slot_index`, `data`, `length` | Командный буфер, слот uniform-блока и передаваемый блок данных. length ограничивает копируемые данные в байтах. |

- [`image\gpu\PushGPUComputeUniformData`](../../docs/core_catalog/bindings/image.lm2#L7624) — Передать данные в слот uniform в буфере команд.
- [`image\gpu\PushGPUFragmentUniformData`](../../docs/core_catalog/bindings/image.lm2#L7629) — Передать данные в слот uniform фрагментного шейдера в буфере команд.
- [`image\gpu\PushGPUVertexUniformData`](../../docs/core_catalog/bindings/image.lm2#L7634) — Передать данные в слот uniform вершинного шейдера в буфере команд.
- [`image\gpu\glProgramUniform1d`](../../docs/core_catalog/bindings/image.lm2#L9063)
- [`image\gpu\glProgramUniform1dEXT`](../../docs/core_catalog/bindings/image.lm2#L9075)
- [`image\gpu\glProgramUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L10405)
- [`image\gpu\glProgramUniform1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L10410)
- [`image\gpu\glProgramUniform1f`](../../docs/core_catalog/bindings/image.lm2#L11025)
- [`image\gpu\glProgramUniform1fEXT`](../../docs/core_catalog/bindings/image.lm2#L11030)
- [`image\gpu\glProgramUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L10415)
- [`image\gpu\glProgramUniform1fvEXT`](../../docs/core_catalog/bindings/image.lm2#L10420)
- [`image\gpu\glProgramUniform1i`](../../docs/core_catalog/bindings/image.lm2#L9238)
- [`image\gpu\glProgramUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L11069)
- [`image\gpu\glProgramUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L11074)
- [`image\gpu\glProgramUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L10425)
- [`image\gpu\glProgramUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L10430)
- [`image\gpu\glProgramUniform1iEXT`](../../docs/core_catalog/bindings/image.lm2#L9243)
- [`image\gpu\glProgramUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L10435)
- [`image\gpu\glProgramUniform1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L10440)
- [`image\gpu\glProgramUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L12459)
- [`image\gpu\glProgramUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L11079)
- [`image\gpu\glProgramUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L11084)
- [`image\gpu\glProgramUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L10445)
- [`image\gpu\glProgramUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L10450)
- [`image\gpu\glProgramUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L12464)
- [`image\gpu\glProgramUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L10455)
- [`image\gpu\glProgramUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L10460)
- [`image\gpu\glProgramUniform2d`](../../docs/core_catalog/bindings/image.lm2#L9089)
- [`image\gpu\glProgramUniform2dEXT`](../../docs/core_catalog/bindings/image.lm2#L9102)
- [`image\gpu\glProgramUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L10465)
- [`image\gpu\glProgramUniform2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L10470)
- [`image\gpu\glProgramUniform2f`](../../docs/core_catalog/bindings/image.lm2#L11212)
- [`image\gpu\glProgramUniform2fEXT`](../../docs/core_catalog/bindings/image.lm2#L11217)
- [`image\gpu\glProgramUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L10475)
- [`image\gpu\glProgramUniform2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L10480)
- [`image\gpu\glProgramUniform2i`](../../docs/core_catalog/bindings/image.lm2#L9366)
- [`image\gpu\glProgramUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L11230)
- [`image\gpu\glProgramUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L11235)
- [`image\gpu\glProgramUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L10485)
- [`image\gpu\glProgramUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L10490)
- [`image\gpu\glProgramUniform2iEXT`](../../docs/core_catalog/bindings/image.lm2#L9371)
- [`image\gpu\glProgramUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L10495)
- [`image\gpu\glProgramUniform2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L10500)
- [`image\gpu\glProgramUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L13578)
- [`image\gpu\glProgramUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L11240)
- [`image\gpu\glProgramUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L11245)
- [`image\gpu\glProgramUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L10505)
- [`image\gpu\glProgramUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L10510)
- [`image\gpu\glProgramUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L13583)
- [`image\gpu\glProgramUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L10515)
- [`image\gpu\glProgramUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L10520)
- [`image\gpu\glProgramUniform3d`](../../docs/core_catalog/bindings/image.lm2#L9117)
- [`image\gpu\glProgramUniform3dEXT`](../../docs/core_catalog/bindings/image.lm2#L9131)
- [`image\gpu\glProgramUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L10525)
- [`image\gpu\glProgramUniform3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L10530)

<a id="family-shaders-program-storage"></a>
### Загрузка и размещение программы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `shaders`, `program`, `programs`, `pipelines` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `target`, `format`, `string`, `len`, `stringlen` | Категория/формат программы и её исходный текст или байты с длиной. |
| `n`, `numPrograms`, `maxPrograms`, `numShaders`, `maxShaders`, `residences` | Количество объектов/ёмкость списка и выходные признаки размещения в памяти GPU. |
| `id`, `name`, `namelen`, `location`, `type`, `params`, `range`, `coeffs`, `components`, `genMode` | Идентификатор/имя параметра, место результата и параметры генерации значений программы. |

- [`image\gpu\glAreProgramsResidentNV`](../../docs/core_catalog/bindings/image.lm2#L5383)
- [`image\gpu\glExecuteProgramNV`](../../docs/core_catalog/bindings/image.lm2#L21090)
- [`image\gpu\glExtGetProgramsQCOM`](../../docs/core_catalog/bindings/image.lm2#L7413)
- [`image\gpu\glExtGetShadersQCOM`](../../docs/core_catalog/bindings/image.lm2#L7454)
- [`image\gpu\glGenFragmentShadersATI`](../../docs/core_catalog/bindings/image.lm2#L31215)
- [`image\gpu\glGenProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L4981)
- [`image\gpu\glGenProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L4986)
- [`image\gpu\glGenProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L5018)
- [`image\gpu\glGenProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L5023)
- [`image\gpu\glLoadProgramNV`](../../docs/core_catalog/bindings/image.lm2#L18545)
- [`image\gpu\glNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L22702)
- [`image\gpu\glNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L11958)
- [`image\gpu\glProgramPathFragmentInputGenNV`](../../docs/core_catalog/bindings/image.lm2#L13116)
- [`image\gpu\glProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L18532)

<a id="family-shaders-program-params"></a>
### Параметры программ расширений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `program`, `target`, `id`, `index`, `bindingIndex`, `wordIndex` | Программа, категория/номер параметра, номер привязки или слова параметра. |
| `x`, `y`, `z`, `w`, `v`, `params`, `count` | Компоненты значения либо массив параметров и число записей. |
| `name`, `len` | Имя параметра и длина имени. |

- [`image\gpu\glNamedProgramLocalParameter4dEXT`](../../docs/core_catalog/bindings/image.lm2#L22324)
- [`image\gpu\glNamedProgramLocalParameter4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L23533)
- [`image\gpu\glNamedProgramLocalParameter4fEXT`](../../docs/core_catalog/bindings/image.lm2#L23331)
- [`image\gpu\glNamedProgramLocalParameter4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L23538)
- [`image\gpu\glNamedProgramLocalParameterI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L22532)
- [`image\gpu\glNamedProgramLocalParameterI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L23543)
- [`image\gpu\glNamedProgramLocalParameterI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L31173)
- [`image\gpu\glNamedProgramLocalParameterI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L23548)
- [`image\gpu\glNamedProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L22716)
- [`image\gpu\glNamedProgramLocalParametersI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L22721)
- [`image\gpu\glNamedProgramLocalParametersI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L22726)
- [`image\gpu\glProgramBufferParametersIivNV`](../../docs/core_catalog/bindings/image.lm2#L22740)
- [`image\gpu\glProgramBufferParametersIuivNV`](../../docs/core_catalog/bindings/image.lm2#L22745)
- [`image\gpu\glProgramBufferParametersfvNV`](../../docs/core_catalog/bindings/image.lm2#L22750)
- [`image\gpu\glProgramEnvParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L17224)
- [`image\gpu\glProgramEnvParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L21231)
- [`image\gpu\glProgramEnvParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L19846)
- [`image\gpu\glProgramEnvParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L21236)
- [`image\gpu\glProgramEnvParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L17607)
- [`image\gpu\glProgramEnvParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L21241)
- [`image\gpu\glProgramEnvParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L31913)
- [`image\gpu\glProgramEnvParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L21246)
- [`image\gpu\glProgramEnvParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L18558)
- [`image\gpu\glProgramEnvParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L18563)
- [`image\gpu\glProgramEnvParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L18568)
- [`image\gpu\glProgramLocalParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L17229)
- [`image\gpu\glProgramLocalParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L21251)
- [`image\gpu\glProgramLocalParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L19851)
- [`image\gpu\glProgramLocalParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L21256)
- [`image\gpu\glProgramLocalParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L17612)
- [`image\gpu\glProgramLocalParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L21261)
- [`image\gpu\glProgramLocalParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L31918)
- [`image\gpu\glProgramLocalParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L21266)
- [`image\gpu\glProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L18573)
- [`image\gpu\glProgramLocalParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L18578)
- [`image\gpu\glProgramLocalParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L18583)
- [`image\gpu\glProgramNamedParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L11886)
- [`image\gpu\glProgramNamedParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L12141)
- [`image\gpu\glProgramNamedParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L11991)
- [`image\gpu\glProgramNamedParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L12146)
- [`image\gpu\glProgramParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L17234)
- [`image\gpu\glProgramParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L21278)
- [`image\gpu\glProgramParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L19856)
- [`image\gpu\glProgramParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L21283)
- [`image\gpu\glProgramParameters4dvNV`](../../docs/core_catalog/bindings/image.lm2#L18596)
- [`image\gpu\glProgramParameters4fvNV`](../../docs/core_catalog/bindings/image.lm2#L18601)
- [`image\gpu\glProgramSubroutineParametersuivNV`](../../docs/core_catalog/bindings/image.lm2#L11704)

<a id="family-shaders-components"></a>
### Компоненты и перестановки значений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `res`, `src`, `num` | Регистр результата, источник и индекс извлекаемой/вставляемой компоненты. |

- [`image\gpu\glExtractComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L31347)
- [`image\gpu\glInsertComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L31352)

<a id="family-shaders-variants"></a>
### Константы и вариантные входы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id` | Идентификатор константы или variant-входа. |

- [`image\gpu\glDisableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L29968)
- [`image\gpu\glEnableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L29973)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
