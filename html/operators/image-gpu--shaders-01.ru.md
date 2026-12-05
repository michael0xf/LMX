# Шейдеры, программы и uniform — 1

Шейдеры, программы и uniform — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\SDL_CreateGPUShader`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44728) — Создать шейдер для графического конвейера.
- [`image\gpu\SDL_ReleaseGPUShader`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53011) — Освободить шейдер после завершения использующих его операций.
- [`image\gpu\glCompileShader`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65339)
- [`image\gpu\glCompileShaderARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65351)
- [`image\gpu\glCompileShaderIncludeARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65363)
- [`image\gpu\glCreateProgram`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67156)
- [`image\gpu\glCreateProgramObjectARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67167)
- [`image\gpu\glCreateProgramPipelines`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67178)
- [`image\gpu\glCreateShader`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67255)
- [`image\gpu\glCreateShaderObjectARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67267)
- [`image\gpu\glCreateShaderProgramEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67279)
- [`image\gpu\glCreateShaderProgramv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67292)
- [`image\gpu\glCreateShaderProgramvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67306)
- [`image\gpu\glDeleteFragmentShaderATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67763)
- [`image\gpu\glDeleteNamedStringARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67827)
- [`image\gpu\glDeleteObjectARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67854)
- [`image\gpu\glDeleteProgram`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67917)
- [`image\gpu\glDeleteProgramPipelines`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67929)
- [`image\gpu\glDeleteProgramPipelinesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67942)
- [`image\gpu\glDeleteProgramsARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67955)
- [`image\gpu\glDeleteProgramsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67968)
- [`image\gpu\glDeleteShader`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68085)
- [`image\gpu\glDeleteVertexShaderEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68225)
- [`image\gpu\glExtGetProgramBinarySourceQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70570)
- [`image\gpu\glExtIsProgramBinaryQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70679)
- [`image\gpu\glGetProgramBinary`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76317)
- [`image\gpu\glGetProgramBinaryOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76333)
- [`image\gpu\glGetProgramResourceIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76609)
- [`image\gpu\glGetProgramResourceLocation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76623)
- [`image\gpu\glGetProgramResourceLocationIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76637)
- [`image\gpu\glGetProgramResourceLocationIndexEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76651)
- [`image\gpu\glGetProgramResourceName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76665)
- [`image\gpu\glGetProgramResourcefvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76682)
- [`image\gpu\glGetProgramResourceiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76701)
- [`image\gpu\glGetShaderSource`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77308)
- [`image\gpu\glGetShaderSourceARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77323)
- [`image\gpu\glGetTranslatedShaderSourceANGLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78249)
- [`image\gpu\glMaxShaderCompilerThreadsARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82965)
- [`image\gpu\glMaxShaderCompilerThreadsKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82977)
- [`image\gpu\glProgramBinary`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88327)
- [`image\gpu\glProgramBinaryOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88342)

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

- [`image\gpu\SDL_SetGPURenderStateFragmentUniforms`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54384) — Задать переменные uniform фрагментного шейдера в пользовательском состоянии рендеринга GPU.
- [`image\gpu\glActiveProgramEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61066)
- [`image\gpu\glActiveShaderProgram`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61078)
- [`image\gpu\glActiveShaderProgramEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61091)
- [`image\gpu\glAlphaFragmentOp1ATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61153)
- [`image\gpu\glAlphaFragmentOp2ATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61170)
- [`image\gpu\glAlphaFragmentOp3ATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61190)
- [`image\gpu\glAttachObjectARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61440)
- [`image\gpu\glAttachShader`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61453)
- [`image\gpu\glBeginFragmentShaderATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61516)
- [`image\gpu\glBeginVertexShaderEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61652)
- [`image\gpu\glBindFragDataLocation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61881)
- [`image\gpu\glBindFragDataLocationEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61895)
- [`image\gpu\glBindFragDataLocationIndexed`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61909)
- [`image\gpu\glBindFragDataLocationIndexedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61924)
- [`image\gpu\glBindFragmentShaderATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61939)
- [`image\gpu\glBindParameterEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62067)
- [`image\gpu\glBindProgramARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62079)
- [`image\gpu\glBindProgramNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62092)
- [`image\gpu\glBindProgramPipeline`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62105)
- [`image\gpu\glBindProgramPipelineEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62117)
- [`image\gpu\glBindVertexShaderEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62367)
- [`image\gpu\glColorFragmentOp1ATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64801)
- [`image\gpu\glColorFragmentOp2ATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64819)
- [`image\gpu\glColorFragmentOp3ATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64840)
- [`image\gpu\glDetachObjectARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68464)
- [`image\gpu\glDetachShader`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68477)
- [`image\gpu\glEndFragmentShaderATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70115)
- [`image\gpu\glEndVertexShaderEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70266)
- [`image\gpu\glGenVertexShadersEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72587)
- [`image\gpu\glGetActiveSubroutineName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72712)
- [`image\gpu\glGetActiveSubroutineUniformName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72729)
- [`image\gpu\glGetActiveSubroutineUniformiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72746)
- [`image\gpu\glGetActiveUniform`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72762)
- [`image\gpu\glGetActiveUniformARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72780)
- [`image\gpu\glGetActiveUniformBlockName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72798)
- [`image\gpu\glGetActiveUniformBlockiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72814)
- [`image\gpu\glGetActiveUniformName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72829)
- [`image\gpu\glGetActiveUniformsiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72845)
- [`image\gpu\glGetAttachedShaders`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72922)
- [`image\gpu\glLinkProgram`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81553)
- [`image\gpu\glLinkProgramARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81565)
- [`image\gpu\glProgramParameteri`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88871)
- [`image\gpu\glProgramParameteriARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88885)
- [`image\gpu\glProgramParameteriEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88899)
- [`image\gpu\glGetAttachedObjectsARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72907)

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

- [`image\gpu\SDL_GetGPUShaderFormats`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47359)
- [`image\gpu\glGetFragDataLocation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73967)
- [`image\gpu\glGetFragDataLocationEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73980)
- [`image\gpu\glGetInvariantBooleanvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74593)
- [`image\gpu\glGetInvariantFloatvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74607)
- [`image\gpu\glGetInvariantIntegervEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74621)
- [`image\gpu\glGetLocalConstantBooleanvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74705)
- [`image\gpu\glGetLocalConstantFloatvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74719)
- [`image\gpu\glGetLocalConstantIntegervEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74733)
- [`image\gpu\glGetNamedProgramLocalParameterIivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75440)
- [`image\gpu\glGetNamedProgramLocalParameterIuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75455)
- [`image\gpu\glGetNamedProgramLocalParameterdvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75470)
- [`image\gpu\glGetNamedProgramLocalParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75485)
- [`image\gpu\glGetNamedProgramStringEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75500)
- [`image\gpu\glGetNamedProgramivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75515)
- [`image\gpu\glGetNamedStringARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75558)
- [`image\gpu\glGetNamedStringivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75574)
- [`image\gpu\glGetProgramEnvParameterIivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76349)
- [`image\gpu\glGetProgramEnvParameterIuivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76363)
- [`image\gpu\glGetProgramEnvParameterdvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76377)
- [`image\gpu\glGetProgramEnvParameterfvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76391)
- [`image\gpu\glGetProgramInfoLog`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76405)
- [`image\gpu\glGetProgramInterfaceiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76420)
- [`image\gpu\glGetProgramLocalParameterIivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76435)
- [`image\gpu\glGetProgramLocalParameterIuivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76449)
- [`image\gpu\glGetProgramLocalParameterdvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76463)
- [`image\gpu\glGetProgramLocalParameterfvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76477)
- [`image\gpu\glGetProgramNamedParameterdvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76491)
- [`image\gpu\glGetProgramNamedParameterfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76506)
- [`image\gpu\glGetProgramParameterdvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76521)
- [`image\gpu\glGetProgramParameterfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76536)
- [`image\gpu\glGetProgramPipelineInfoLog`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76551)
- [`image\gpu\glGetProgramPipelineInfoLogEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76566)
- [`image\gpu\glGetProgramPipelineiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76581)
- [`image\gpu\glGetProgramPipelineivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76595)
- [`image\gpu\glGetProgramStageiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76720)
- [`image\gpu\glGetProgramStringARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76735)
- [`image\gpu\glGetProgramStringNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76749)
- [`image\gpu\glGetProgramSubroutineParameteruivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76763)
- [`image\gpu\glGetProgramiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76777)
- [`image\gpu\glGetProgramivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76791)
- [`image\gpu\glGetProgramivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76805)
- [`image\gpu\glGetShaderInfoLog`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77278)
- [`image\gpu\glGetShaderPrecisionFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77293)
- [`image\gpu\glGetShaderiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77338)
- [`image\gpu\glGetSubroutineIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77431)
- [`image\gpu\glGetSubroutineUniformLocation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77445)
- [`image\gpu\glGetUniformBlockIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78264)
- [`image\gpu\glGetUniformBufferSizeEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78277)
- [`image\gpu\glGetUniformIndices`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78290)
- [`image\gpu\glGetUniformLocation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78305)
- [`image\gpu\glGetUniformLocationARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78318)
- [`image\gpu\glGetUniformOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78331)
- [`image\gpu\glGetUniformSubroutineuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78344)
- [`image\gpu\glGetUniformdv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78358)
- [`image\gpu\glGetUniformfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78372)
- [`image\gpu\glGetUniformfvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78386)
- [`image\gpu\glGetUniformi64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78400)
- [`image\gpu\glGetUniformi64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78414)
- [`image\gpu\glGetUniformiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78428)
- [`image\gpu\glGetUniformivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78442)
- [`image\gpu\glGetUniformui64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78456)
- [`image\gpu\glGetUniformui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78470)
- [`image\gpu\glGetUniformuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78484)
- [`image\gpu\glGetUniformuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78498)
- [`image\gpu\glGetVariantArrayObjectfvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78539)
- [`image\gpu\glGetVariantArrayObjectivATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78553)
- [`image\gpu\glGetVariantBooleanvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78567)
- [`image\gpu\glGetVariantFloatvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78581)
- [`image\gpu\glGetVariantIntegervEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78595)
- [`image\gpu\glGetVariantPointervEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78609)
- [`image\gpu\glGetnUniformdv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79621)
- [`image\gpu\glGetnUniformdvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79636)
- [`image\gpu\glGetnUniformfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79651)
- [`image\gpu\glGetnUniformfvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79666)
- [`image\gpu\glGetnUniformfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79681)
- [`image\gpu\glGetnUniformfvKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79696)
- [`image\gpu\glGetnUniformi64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79711)
- [`image\gpu\glGetnUniformiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79726)
- [`image\gpu\glGetnUniformivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79741)
- [`image\gpu\glGetnUniformivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79756)
- [`image\gpu\glGetnUniformivKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79771)
- [`image\gpu\glGetnUniformui64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79786)
- [`image\gpu\glGetnUniformuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79801)
- [`image\gpu\glGetnUniformuivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79816)
- [`image\gpu\glGetnUniformuivKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79831)
- [`image\gpu\glIsNamedStringARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80867)
- [`image\gpu\glIsProgram`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80945)
- [`image\gpu\glIsProgramARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80957)
- [`image\gpu\glIsProgramNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80969)
- [`image\gpu\glIsProgramPipeline`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80981)
- [`image\gpu\glIsProgramPipelineEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80993)
- [`image\gpu\glIsShader`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81089)
- [`image\gpu\glIsVariantEnabledEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81209)

<a id="family-shaders-uniform"></a>
### Скалярные и векторные uniform

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `count`, `value` | Массив значений и число scalar/vector-записей: один элемент Uniform3*v содержит три компонента. В UniformSubroutinesuiv count задаёт число индексов subroutine. |
| `program`, `location` | Программа и location uniform. Варианты без program изменяют текущую программу. |
| `v0`, `v1`, `v2`, `x`, `y`, `z` | Отдельные компоненты скалярного или векторного значения. |
| `command_buffer`, `slot_index`, `data`, `length` | Командный буфер, слот uniform-блока и передаваемый блок данных. length ограничивает копируемые данные в байтах. |

- [`image\gpu\SDL_PushGPUComputeUniformData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52412) — Передать данные в слот uniform в буфере команд.
- [`image\gpu\SDL_PushGPUFragmentUniformData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52440) — Передать данные в слот uniform фрагментного шейдера в буфере команд.
- [`image\gpu\SDL_PushGPUVertexUniformData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52455) — Передать данные в слот uniform вершинного шейдера в буфере команд.
- [`image\gpu\glProgramUniform1d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88988)
- [`image\gpu\glProgramUniform1dEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89002)
- [`image\gpu\glProgramUniform1dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89016)
- [`image\gpu\glProgramUniform1dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89031)
- [`image\gpu\glProgramUniform1f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89046)
- [`image\gpu\glProgramUniform1fEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89060)
- [`image\gpu\glProgramUniform1fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89074)
- [`image\gpu\glProgramUniform1fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89089)
- [`image\gpu\glProgramUniform1i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89104)
- [`image\gpu\glProgramUniform1i64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89118)
- [`image\gpu\glProgramUniform1i64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89132)
- [`image\gpu\glProgramUniform1i64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89146)
- [`image\gpu\glProgramUniform1i64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89161)
- [`image\gpu\glProgramUniform1iEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89176)
- [`image\gpu\glProgramUniform1iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89190)
- [`image\gpu\glProgramUniform1ivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89205)
- [`image\gpu\glProgramUniform1ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89220)
- [`image\gpu\glProgramUniform1ui64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89234)
- [`image\gpu\glProgramUniform1ui64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89248)
- [`image\gpu\glProgramUniform1ui64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89262)
- [`image\gpu\glProgramUniform1ui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89277)
- [`image\gpu\glProgramUniform1uiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89292)
- [`image\gpu\glProgramUniform1uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89306)
- [`image\gpu\glProgramUniform1uivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89321)
- [`image\gpu\glProgramUniform2d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89336)
- [`image\gpu\glProgramUniform2dEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89351)
- [`image\gpu\glProgramUniform2dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89366)
- [`image\gpu\glProgramUniform2dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89381)
- [`image\gpu\glProgramUniform2f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89396)
- [`image\gpu\glProgramUniform2fEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89411)
- [`image\gpu\glProgramUniform2fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89426)
- [`image\gpu\glProgramUniform2fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89441)
- [`image\gpu\glProgramUniform2i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89456)
- [`image\gpu\glProgramUniform2i64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89471)
- [`image\gpu\glProgramUniform2i64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89486)
- [`image\gpu\glProgramUniform2i64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89501)
- [`image\gpu\glProgramUniform2i64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89516)
- [`image\gpu\glProgramUniform2iEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89531)
- [`image\gpu\glProgramUniform2iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89546)
- [`image\gpu\glProgramUniform2ivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89561)
- [`image\gpu\glProgramUniform2ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89576)
- [`image\gpu\glProgramUniform2ui64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89591)
- [`image\gpu\glProgramUniform2ui64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89606)
- [`image\gpu\glProgramUniform2ui64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89621)
- [`image\gpu\glProgramUniform2ui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89636)
- [`image\gpu\glProgramUniform2uiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89651)
- [`image\gpu\glProgramUniform2uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89666)
- [`image\gpu\glProgramUniform2uivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89681)
- [`image\gpu\glProgramUniform3d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89696)
- [`image\gpu\glProgramUniform3dEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89712)
- [`image\gpu\glProgramUniform3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89728)
- [`image\gpu\glProgramUniform3dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L89743)

<a id="family-shaders-program-storage"></a>
### Загрузка и размещение программы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `shaders`, `program`, `programs`, `pipelines` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `target`, `format`, `string`, `len`, `stringlen` | Категория/формат программы и её исходный текст или байты с длиной. |
| `n`, `numPrograms`, `maxPrograms`, `numShaders`, `maxShaders`, `residences` | Количество объектов/ёмкость списка и выходные признаки размещения в памяти GPU. |
| `id`, `name`, `namelen`, `location`, `type`, `params`, `range`, `coeffs`, `components`, `genMode` | Идентификатор/имя параметра, место результата и параметры генерации значений программы. |

- [`image\gpu\glAreProgramsResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61287)
- [`image\gpu\glExecuteProgramNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70515)
- [`image\gpu\glExtGetProgramsQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70585)
- [`image\gpu\glExtGetShadersQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70613)
- [`image\gpu\glGenFragmentShadersATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72223)
- [`image\gpu\glGenProgramPipelines`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72325)
- [`image\gpu\glGenProgramPipelinesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72338)
- [`image\gpu\glGenProgramsARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72351)
- [`image\gpu\glGenProgramsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72364)
- [`image\gpu\glLoadProgramNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81734)
- [`image\gpu\glNamedProgramStringEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86227)
- [`image\gpu\glNamedStringARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86339)
- [`image\gpu\glProgramPathFragmentInputGenNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88943)
- [`image\gpu\glProgramStringARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88959)

<a id="family-shaders-program-params"></a>
### Параметры программ расширений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `program`, `target`, `id`, `index`, `bindingIndex`, `wordIndex` | Программа, категория/номер параметра, номер привязки или слова параметра. |
| `x`, `y`, `z`, `w`, `v`, `params`, `count` | Компоненты значения либо массив параметров и число записей. |
| `name`, `len` | Имя параметра и длина имени. |

- [`image\gpu\glNamedProgramLocalParameter4dEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86047)
- [`image\gpu\glNamedProgramLocalParameter4dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86065)
- [`image\gpu\glNamedProgramLocalParameter4fEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86080)
- [`image\gpu\glNamedProgramLocalParameter4fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86098)
- [`image\gpu\glNamedProgramLocalParameterI4iEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86113)
- [`image\gpu\glNamedProgramLocalParameterI4ivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86131)
- [`image\gpu\glNamedProgramLocalParameterI4uiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86146)
- [`image\gpu\glNamedProgramLocalParameterI4uivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86164)
- [`image\gpu\glNamedProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86179)
- [`image\gpu\glNamedProgramLocalParametersI4ivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86195)
- [`image\gpu\glNamedProgramLocalParametersI4uivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86211)
- [`image\gpu\glProgramBufferParametersIivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88357)
- [`image\gpu\glProgramBufferParametersIuivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88373)
- [`image\gpu\glProgramBufferParametersfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88389)
- [`image\gpu\glProgramEnvParameter4dARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88405)
- [`image\gpu\glProgramEnvParameter4dvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88422)
- [`image\gpu\glProgramEnvParameter4fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88436)
- [`image\gpu\glProgramEnvParameter4fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88453)
- [`image\gpu\glProgramEnvParameterI4iNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88467)
- [`image\gpu\glProgramEnvParameterI4ivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88484)
- [`image\gpu\glProgramEnvParameterI4uiNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88498)
- [`image\gpu\glProgramEnvParameterI4uivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88515)
- [`image\gpu\glProgramEnvParameters4fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88529)
- [`image\gpu\glProgramEnvParametersI4ivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88544)
- [`image\gpu\glProgramEnvParametersI4uivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88559)
- [`image\gpu\glProgramLocalParameter4dARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88574)
- [`image\gpu\glProgramLocalParameter4dvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88591)
- [`image\gpu\glProgramLocalParameter4fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88605)
- [`image\gpu\glProgramLocalParameter4fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88622)
- [`image\gpu\glProgramLocalParameterI4iNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88636)
- [`image\gpu\glProgramLocalParameterI4ivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88653)
- [`image\gpu\glProgramLocalParameterI4uiNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88667)
- [`image\gpu\glProgramLocalParameterI4uivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88684)
- [`image\gpu\glProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88698)
- [`image\gpu\glProgramLocalParametersI4ivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88713)
- [`image\gpu\glProgramLocalParametersI4uivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88728)
- [`image\gpu\glProgramNamedParameter4dNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88743)
- [`image\gpu\glProgramNamedParameter4dvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88761)
- [`image\gpu\glProgramNamedParameter4fNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88776)
- [`image\gpu\glProgramNamedParameter4fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88794)
- [`image\gpu\glProgramParameter4dNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88809)
- [`image\gpu\glProgramParameter4dvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88826)
- [`image\gpu\glProgramParameter4fNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88840)
- [`image\gpu\glProgramParameter4fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88857)
- [`image\gpu\glProgramParameters4dvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88913)
- [`image\gpu\glProgramParameters4fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88928)
- [`image\gpu\glProgramSubroutineParametersuivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88974)

<a id="family-shaders-components"></a>
### Компоненты и перестановки значений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `res`, `src`, `num` | Регистр результата, источник и индекс извлекаемой/вставляемой компоненты. |

- [`image\gpu\glExtractComponentEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70705)
- [`image\gpu\glInsertComponentEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80418)

<a id="family-shaders-variants"></a>
### Константы и вариантные входы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id` | Идентификатор константы или variant-входа. |

- [`image\gpu\glDisableVariantClientStateEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68579)
- [`image\gpu\glEnableVariantClientStateEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69931)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
