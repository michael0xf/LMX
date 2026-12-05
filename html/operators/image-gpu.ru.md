# Графика и GPU

Графика и GPU — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L62738) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2834) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Устройства, контексты и поверхности — 1](image-gpu--context-01.ru.md) | 300 |
| [Устройства, контексты и поверхности — 2](image-gpu--context-02.ru.md) | 20 |
| [Буферы и передача данных](image-gpu--buffers.ru.md) | 160 |
| [Текстуры, изображения и sampler — 1](image-gpu--textures-01.ru.md) | 300 |
| [Текстуры, изображения и sampler — 2](image-gpu--textures-02.ru.md) | 301 |
| [Текстуры, изображения и sampler — 3](image-gpu--textures-03.ru.md) | 63 |
| [Шейдеры, программы и uniform — 1](image-gpu--shaders-01.ru.md) | 301 |
| [Шейдеры, программы и uniform — 2](image-gpu--shaders-02.ru.md) | 259 |
| [Вершины и атрибуты — 1](image-gpu--vertices-01.ru.md) | 324 |
| [Вершины и атрибуты — 2](image-gpu--vertices-02.ru.md) | 284 |
| [Кадровые буферы и render targets](image-gpu--framebuffers.ru.md) | 157 |
| [Координаты и преобразования](image-gpu--transforms.ru.md) | 150 |
| [Цвет, глубина и raster state — 1](image-gpu--raster-state-01.ru.md) | 283 |
| [Цвет, глубина и raster state — 2](image-gpu--raster-state-02.ru.md) | 62 |
| [Рисование и dispatch — 1](image-gpu--drawing-01.ru.md) | 249 |
| [Рисование и dispatch — 2](image-gpu--drawing-02.ru.md) | 37 |
| [Команды и графические pipeline](image-gpu--commands.ru.md) | 114 |
| [Обработка пикселей и свёртки](image-gpu--image-processing.ru.md) | 113 |
| [Синхронизация GPU](image-gpu--synchronization.ru.md) | 87 |
| [Запросы состояния и результатов](image-gpu--queries.ru.md) | 164 |
| [Диагностика и сведения о реализации](image-gpu--diagnostics.ru.md) | 61 |

## Содержание

- [Загрузка ресурсов](#purpose-loading)
- [Геометрические примитивы](#purpose-geometry)
- [Запись результатов обработки вершин](#purpose-feedback)
- [Вычисление поверхностей и tessellation](#purpose-surfaces)
- [Совместное использование видеоресурсов](#purpose-interop)
- [Выбор объектов и идентификаторы](#purpose-selection)
- [Отладочный текст](#purpose-debug-text)
- [Время и счётчики кадров](#purpose-timing)
- [Параметры приложения](#purpose-arguments)

<a id="purpose-loading"></a>
## Загрузка ресурсов

Загрузка отделяет запрос ресурса от обработки поступивших данных. Настройте загрузчик, отправьте запрос, регулярно продвигайте его работу и сохраняйте принимающий буфер до завершения запроса.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `desc`, `request` | Описание загружаемого ресурса или запроса: источник, получатель и настройки загрузки. |
| `h`, `buffer` | Идентификатор запроса и буфер, предоставляемый загрузчику. Сохраняйте буфер до завершения запроса. |

- [`image\gpu\sfetch_bind_buffer`](../../docs/core_catalog/bindings/image.lm2#L64961)
- [`image\gpu\sfetch_cancel`](../../docs/core_catalog/bindings/image.lm2#L64930)
- [`image\gpu\sfetch_continue`](../../docs/core_catalog/bindings/image.lm2#L64935)
- [`image\gpu\sfetch_desc`](../../docs/core_catalog/bindings/image.lm2#L64352)
- [`image\gpu\sfetch_dowork`](../../docs/core_catalog/bindings/image.lm2#L65906)
- [`image\gpu\sfetch_handle_valid`](../../docs/core_catalog/bindings/image.lm2#L64940)
- [`image\gpu\sfetch_max_path`](../../docs/core_catalog/bindings/image.lm2#L65900)
- [`image\gpu\sfetch_max_userdata_bytes`](../../docs/core_catalog/bindings/image.lm2#L65902)
- [`image\gpu\sfetch_pause`](../../docs/core_catalog/bindings/image.lm2#L64945)
- [`image\gpu\sfetch_send`](../../docs/core_catalog/bindings/image.lm2#L65651)
- [`image\gpu\sfetch_setup`](../../docs/core_catalog/bindings/image.lm2#L65423)
- [`image\gpu\sfetch_shutdown`](../../docs/core_catalog/bindings/image.lm2#L65908)
- [`image\gpu\sfetch_unbind_buffer`](../../docs/core_catalog/bindings/image.lm2#L64950)
- [`image\gpu\sfetch_valid`](../../docs/core_catalog/bindings/image.lm2#L64357)

<a id="purpose-geometry"></a>
## Геометрические примитивы

Генераторы примитивов заполняют массивы вершин и индексов. Сначала определите необходимые размеры, затем передайте память для выбранной формы: плоскости, куба, сферы, цилиндра или тора.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `state`, `params` | Состояние построителя mesh и параметры создаваемой фигуры. |
| `rings`, `sides`, `slices`, `stacks`, `tiles` | Число сегментов по окружности, вертикали или сетке; определяет детализацию фигуры. |
| `r`, `g`, `b`, `a` | Компоненты цвета геометрии. |
| `m`, `components`, `vertex_size` | Матрица преобразования, набор компонентов вершины и размер одной записи вершины. |

- [`image\gpu\sshape_box_sizes`](../../docs/core_catalog/bindings/image.lm2#L64002)
- [`image\gpu\sshape_build_box`](../../docs/core_catalog/bindings/image.lm2#L65707)
- [`image\gpu\sshape_build_cylinder`](../../docs/core_catalog/bindings/image.lm2#L65712)
- [`image\gpu\sshape_build_plane`](../../docs/core_catalog/bindings/image.lm2#L65717)
- [`image\gpu\sshape_build_sphere`](../../docs/core_catalog/bindings/image.lm2#L65722)
- [`image\gpu\sshape_build_torus`](../../docs/core_catalog/bindings/image.lm2#L65727)
- [`image\gpu\sshape_color_3b`](../../docs/core_catalog/bindings/image.lm2#L65858)
- [`image\gpu\sshape_color_3f`](../../docs/core_catalog/bindings/image.lm2#L62908)
- [`image\gpu\sshape_color_4b`](../../docs/core_catalog/bindings/image.lm2#L65891)
- [`image\gpu\sshape_color_4f`](../../docs/core_catalog/bindings/image.lm2#L62931)
- [`image\gpu\sshape_color_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L65661)
- [`image\gpu\sshape_cylinder_sizes`](../../docs/core_catalog/bindings/image.lm2#L64032)
- [`image\gpu\sshape_element_range`](../../docs/core_catalog/bindings/image.lm2#L65666)
- [`image\gpu\sshape_index_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L65671)
- [`image\gpu\sshape_mat4`](../../docs/core_catalog/bindings/image.lm2#L64703)
- [`image\gpu\sshape_mat4_transpose`](../../docs/core_catalog/bindings/image.lm2#L64708)
- [`image\gpu\sshape_normal_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L65676)
- [`image\gpu\sshape_plane_sizes`](../../docs/core_catalog/bindings/image.lm2#L64007)
- [`image\gpu\sshape_position_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L65681)
- [`image\gpu\sshape_sphere_sizes`](../../docs/core_catalog/bindings/image.lm2#L64037)
- [`image\gpu\sshape_texcoord_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L65686)
- [`image\gpu\sshape_torus_sizes`](../../docs/core_catalog/bindings/image.lm2#L64020)
- [`image\gpu\sshape_vertex_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L65691)
- [`image\gpu\sshape_vertex_buffer_layout_state`](../../docs/core_catalog/bindings/image.lm2#L65696)
- [`image\gpu\sshape_vertex_size`](../../docs/core_catalog/bindings/image.lm2#L65373)

<a id="purpose-feedback"></a>
## Запись результатов обработки вершин

Transform feedback записывает выходы обработки вершин в буферы. Выберите сохраняемые значения и целевые буферы, задайте границы записи и используйте полученные данные в последующих командах.

<a id="family-feedback-primitive-feedback"></a>
### Буфер описания обработанных примитивов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buffer`, `size`, `n` | Выходной массив feedback и его ёмкость в элементах. Подготовьте его до включения режима feedback. |
| `type` | Состав записи feedback: координаты, цвет и другие возвращаемые компоненты. |

- [`image\gpu\glFeedbackBuffer`](../../docs/core_catalog/bindings/image.lm2#L5737)
- [`image\gpu\glFeedbackBufferxOES`](../../docs/core_catalog/bindings/image.lm2#L5713)

<a id="family-feedback-capture"></a>
### Управление записью результатов вершин

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `primitiveMode` | Вид записываемых примитивов при BeginTransformFeedback: точки, линии или треугольники. End/Pause/Resume работают с текущей записью без аргументов. |

- [`image\gpu\glBeginTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L31054)
- [`image\gpu\glBeginTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L31059)
- [`image\gpu\glBeginTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L31064)
- [`image\gpu\glEndTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L24662)
- [`image\gpu\glEndTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L24667)
- [`image\gpu\glEndTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L24672)
- [`image\gpu\glPauseTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L24777)
- [`image\gpu\glPauseTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L24782)
- [`image\gpu\glResumeTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L24852)
- [`image\gpu\glResumeTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L24857)

<a id="family-feedback-outputs"></a>
### Выбор выходов и целевых буферов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `size`, `length` | У Get*Varying size возвращает число элементов переменной, length — длину её имени. У TransformFeedbackBufferRange size задаёт длину подключаемого диапазона в байтах. |
| `program`, `xfb` | Программа с выходами вершинного этапа или объект transform feedback. |
| `varyings`, `name`, `attribs`, `locations`, `location`, `bufstreams`, `count` | Имена либо номера записываемых выходов и их количество. locations/attribs задают выбранные выходы, bufstreams — распределение по потокам. |
| `buffer`, `bufferMode`, `index`, `nbuffers` | Буфер назначения, режим совместного/раздельного хранения и индекс привязки. nbuffers — число описаний буферов. |
| `offset` | Смещение и длина диапазона буфера в байтах. Массивы offsets/sizes задают отдельный диапазон для каждого подключаемого буфера. |
| `bufSize`, `type` | Ёмкость буфера имени, фактическая длина имени и выходной тип запрашиваемой переменной. |

- [`image\gpu\glActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L16238)
- [`image\gpu\glGetActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L18905)
- [`image\gpu\glGetTransformFeedbackVarying`](../../docs/core_catalog/bindings/image.lm2#L18910)
- [`image\gpu\glGetTransformFeedbackVaryingEXT`](../../docs/core_catalog/bindings/image.lm2#L18915)
- [`image\gpu\glGetTransformFeedbackVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L20795)
- [`image\gpu\glGetVaryingLocationNV`](../../docs/core_catalog/bindings/image.lm2#L16273)
- [`image\gpu\glTransformFeedbackAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L5491)
- [`image\gpu\glTransformFeedbackBufferBase`](../../docs/core_catalog/bindings/image.lm2#L32583)
- [`image\gpu\glTransformFeedbackBufferRange`](../../docs/core_catalog/bindings/image.lm2#L23314)
- [`image\gpu\glTransformFeedbackStreamAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L5346)
- [`image\gpu\glTransformFeedbackVaryings`](../../docs/core_catalog/bindings/image.lm2#L12365)
- [`image\gpu\glTransformFeedbackVaryingsEXT`](../../docs/core_catalog/bindings/image.lm2#L12370)
- [`image\gpu\glTransformFeedbackVaryingsNV`](../../docs/core_catalog/bindings/image.lm2#L12352)

<a id="family-feedback-reuse"></a>
### Рисование записанных результатов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id` | Объект transform feedback с ранее записанными вершинами. |
| `mode`, `stream`, `instancecount` | Вид примитива, выбранный поток и число экземпляров рисования. |

- [`image\gpu\glDrawTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L30556)
- [`image\gpu\glDrawTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L30561)
- [`image\gpu\glDrawTransformFeedbackInstanced`](../../docs/core_catalog/bindings/image.lm2#L17372)
- [`image\gpu\glDrawTransformFeedbackInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L17377)
- [`image\gpu\glDrawTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L30566)
- [`image\gpu\glDrawTransformFeedbackStream`](../../docs/core_catalog/bindings/image.lm2#L30578)
- [`image\gpu\glDrawTransformFeedbackStreamInstanced`](../../docs/core_catalog/bindings/image.lm2#L22356)

<a id="family-feedback-objects"></a>
### Объекты transform feedback и их состояние

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `ids`, `xfb`, `n` | Объект transform feedback либо массив объектов и его длина. Создание заполняет массив идентификаторов, удаление читает его. |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `pname`, `param` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `index` | Индекс запрашиваемой привязки буфера. |

- [`image\gpu\glBindTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L31760)
- [`image\gpu\glBindTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L31765)
- [`image\gpu\glCreateTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L4847)
- [`image\gpu\glDeleteTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L4872)
- [`image\gpu\glDeleteTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L4877)
- [`image\gpu\glGenTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L4902)
- [`image\gpu\glGenTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L4907)
- [`image\gpu\glGetTransformFeedbacki64_v`](../../docs/core_catalog/bindings/image.lm2#L23990)
- [`image\gpu\glGetTransformFeedbacki_v`](../../docs/core_catalog/bindings/image.lm2#L23995)
- [`image\gpu\glGetTransformFeedbackiv`](../../docs/core_catalog/bindings/image.lm2#L21946)
- [`image\gpu\glIsTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L30003)
- [`image\gpu\glIsTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L30008)

<a id="purpose-surfaces"></a>
## Вычисление поверхностей и tessellation

Эти операции задают параметрические поверхности и параметры их разбиения. Контрольные точки описывают форму, а выбранный режим определяет получение примитивов для рисования.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ustride`, `vstride`, `packed` | В Map1/Map2 шаги задаются в элементах массива. У MapControlPointsNV ustride/vstride измеряются в байтах, packed выбирает плотное размещение контрольных точек. |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `points`, `coords`, `values` | Контрольные точки параметрической кривой/поверхности либо значения параметров patch. |
| `u`, `v`, `u1`, `u2`, `v1`, `v2`, `w1`, `w2` | Параметрические координаты и границы области по каждой оси. |
| `stride`, `wstride`, `order`, `uorder`, `vorder`, `worder` | Шаг между контрольными точками в элементах массива и число точек по соответствующей оси. |
| `i`, `j`, `i1`, `i2`, `j1`, `j2`, `un`, `vn`, `n`, `factor` | Индексы/границы сетки и её разбиение. factor задаёт коэффициент tessellation. |
| `mode`, `type`, `equation`, `mask`, `index`, `pname`, `param`, `params`, `value` | Режим вычисления, выбранный параметр поверхности/patch и его значение. equation задаёт коэффициенты плоскости отсечения; packed — упакованное значение. |

- [`image\gpu\glDeformSGIX`](../../docs/core_catalog/bindings/image.lm2#L30342)
- [`image\gpu\glDeformationMap3dSGIX`](../../docs/core_catalog/bindings/image.lm2#L8711)
- [`image\gpu\glDeformationMap3fSGIX`](../../docs/core_catalog/bindings/image.lm2#L14670)
- [`image\gpu\glEvalCoord1d`](../../docs/core_catalog/bindings/image.lm2#L3051)
- [`image\gpu\glEvalCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L28344)
- [`image\gpu\glEvalCoord1f`](../../docs/core_catalog/bindings/image.lm2#L26428)
- [`image\gpu\glEvalCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L28349)
- [`image\gpu\glEvalCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L26433)
- [`image\gpu\glEvalCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L27072)
- [`image\gpu\glEvalCoord2d`](../../docs/core_catalog/bindings/image.lm2#L3062)
- [`image\gpu\glEvalCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L28354)
- [`image\gpu\glEvalCoord2f`](../../docs/core_catalog/bindings/image.lm2#L26444)
- [`image\gpu\glEvalCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L28359)
- [`image\gpu\glEvalCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L26449)
- [`image\gpu\glEvalCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L27077)
- [`image\gpu\glEvalMapsNV`](../../docs/core_catalog/bindings/image.lm2#L31956)
- [`image\gpu\glEvalMesh1`](../../docs/core_catalog/bindings/image.lm2#L9214)
- [`image\gpu\glEvalMesh2`](../../docs/core_catalog/bindings/image.lm2#L9473)
- [`image\gpu\glEvalPoint1`](../../docs/core_catalog/bindings/image.lm2#L3277)
- [`image\gpu\glEvalPoint2`](../../docs/core_catalog/bindings/image.lm2#L3288)
- [`image\gpu\glEvaluateDepthValuesARB`](../../docs/core_catalog/bindings/image.lm2#L24682)
- [`image\gpu\glLoadIdentityDeformationMapSGIX`](../../docs/core_catalog/bindings/image.lm2#L30352)
- [`image\gpu\glMap1d`](../../docs/core_catalog/bindings/image.lm2#L8747)
- [`image\gpu\glMap1f`](../../docs/core_catalog/bindings/image.lm2#L14646)
- [`image\gpu\glMap1xOES`](../../docs/core_catalog/bindings/image.lm2#L14168)
- [`image\gpu\glMap2d`](../../docs/core_catalog/bindings/image.lm2#L8731)
- [`image\gpu\glMap2f`](../../docs/core_catalog/bindings/image.lm2#L14066)
- [`image\gpu\glMap2xOES`](../../docs/core_catalog/bindings/image.lm2#L14395)
- [`image\gpu\glMapGrid1d`](../../docs/core_catalog/bindings/image.lm2#L3697)
- [`image\gpu\glMapGrid1f`](../../docs/core_catalog/bindings/image.lm2#L4584)
- [`image\gpu\glMapGrid1xOES`](../../docs/core_catalog/bindings/image.lm2#L4572)
- [`image\gpu\glMapGrid2d`](../../docs/core_catalog/bindings/image.lm2#L3742)
- [`image\gpu\glMapGrid2f`](../../docs/core_catalog/bindings/image.lm2#L4515)
- [`image\gpu\glMapGrid2xOES`](../../docs/core_catalog/bindings/image.lm2#L4499)
- [`image\gpu\glMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L21620)
- [`image\gpu\glMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L21625)
- [`image\gpu\glPatchParameterfv`](../../docs/core_catalog/bindings/image.lm2#L16211)
- [`image\gpu\glPatchParameteri`](../../docs/core_catalog/bindings/image.lm2#L8916)
- [`image\gpu\glPatchParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L8921)
- [`image\gpu\glPatchParameteriOES`](../../docs/core_catalog/bindings/image.lm2#L8926)
- [`image\gpu\glReferencePlaneSGIX`](../../docs/core_catalog/bindings/image.lm2#L27453)
- [`image\gpu\glTessellationFactorAMD`](../../docs/core_catalog/bindings/image.lm2#L25516)
- [`image\gpu\glTessellationModeAMD`](../../docs/core_catalog/bindings/image.lm2#L30524)
- [`image\gpu\glMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L22599)
- [`image\gpu\glPNTrianglesfATI`](../../docs/core_catalog/bindings/image.lm2#L13850)
- [`image\gpu\glPNTrianglesiATI`](../../docs/core_catalog/bindings/image.lm2#L8860)

<a id="purpose-interop"></a>
## Совместное использование видеоресурсов

Совместное использование ресурсов связывает графический объект с памятью или изображением другой подсистемы. Владение, формат и синхронизация сохраняются на границе такого обмена.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `type`, `target0`, `target1`, `target2`, `target3`, `fill0`, `fill1`, `fill2`, `fill3`, `key0`, `key1` | type выбирает целый кадр либо пару полей. target0…target3 задаёт вид texture/renderbuffer; fill содержит цветовое изображение, key — изображение ключевого канала. |
| `minPresentTime`, `beginPresentTimeId`, `presentDurationId` | Самое раннее время показа в наносекундах и query для фактического начала показа/числа показов кадра. |
| `vdpDevice`, `device`, `getProcAddress` | Нативное видеоустройство и функция получения его точек входа. |
| `vdpSurface`, `surface`, `surfaces`, `numSurface`, `numSurfaces`, `access` | Видеоповерхности, их количество и разрешённый доступ при совместном использовании с GPU. |
| `target`, `texture`, `textureNames`, `numTextureNames` | Вид текстуры и идентификаторы текстур, соответствующих видеоповерхности. |
| `video_slot`, `video_capture_slot`, `stream` | Слот вывода/захвата и номер потока данных в этом слоте. |
| `capture_time`, `sequence_num` | Минимальное время показа, query для начала/длительности показа и выходные время/номер захваченного кадра. |
| `pname`, `params`, `values`, `count`, `length`, `offset`, `frame_region`, `isFrameStructure` | Выбранное свойство видеопотока, массив значений и его длина; offset задаёт положение данных, frame_region — область кадра, isFrameStructure — структуру видеокадра. |

- [`image\gpu\GDKResumeGPU`](../../docs/core_catalog/bindings/image.lm2#L27224) — Возобновить работу GPU на Xbox после события SDL_EVENT_WILL_ENTER_FOREGROUND.
- [`image\gpu\glBeginVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L32527)
- [`image\gpu\glBindVideoCaptureStreamBufferNV`](../../docs/core_catalog/bindings/image.lm2#L23182)
- [`image\gpu\glBindVideoCaptureStreamTextureNV`](../../docs/core_catalog/bindings/image.lm2#L32546)
- [`image\gpu\glEndVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L32532)
- [`image\gpu\glGetVideoCaptureStreamdvNV`](../../docs/core_catalog/bindings/image.lm2#L23952)
- [`image\gpu\glGetVideoCaptureStreamfvNV`](../../docs/core_catalog/bindings/image.lm2#L23957)
- [`image\gpu\glGetVideoCaptureStreamivNV`](../../docs/core_catalog/bindings/image.lm2#L23962)
- [`image\gpu\glGetVideoCaptureivNV`](../../docs/core_catalog/bindings/image.lm2#L21895)
- [`image\gpu\glLGPUInterlockNVX`](../../docs/core_catalog/bindings/image.lm2#L24762)
- [`image\gpu\glPresentFrameDualFillNV`](../../docs/core_catalog/bindings/image.lm2#L15175)
- [`image\gpu\glPresentFrameKeyedNV`](../../docs/core_catalog/bindings/image.lm2#L15152)
- [`image\gpu\glVDPAUFiniNV`](../../docs/core_catalog/bindings/image.lm2#L24887)
- [`image\gpu\glVDPAUGetSurfaceivNV`](../../docs/core_catalog/bindings/image.lm2#L7015)
- [`image\gpu\glVDPAUInitNV`](../../docs/core_catalog/bindings/image.lm2#L29036)
- [`image\gpu\glVDPAUIsSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L26329)
- [`image\gpu\glVDPAUMapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L5198)
- [`image\gpu\glVDPAURegisterOutputSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L8329)
- [`image\gpu\glVDPAURegisterVideoSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L8334)
- [`image\gpu\glVDPAURegisterVideoSurfaceWithPictureStructureNV`](../../docs/core_catalog/bindings/image.lm2#L8349)
- [`image\gpu\glVDPAUSurfaceAccessNV`](../../docs/core_catalog/bindings/image.lm2#L6989)
- [`image\gpu\glVDPAUUnmapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L5187)
- [`image\gpu\glVDPAUUnregisterSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L26334)
- [`image\gpu\glVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L16905)
- [`image\gpu\glVideoCaptureStreamParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L23967)
- [`image\gpu\glVideoCaptureStreamParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L23972)
- [`image\gpu\glVideoCaptureStreamParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L23977)

<a id="purpose-selection"></a>
## Выбор объектов и идентификаторы

Операции выбора связывают нарисованные объекты с числовыми именами. Имена и результат выбора позволяют определить, какие объекты попали в интересующую область.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buffer`, `size` | Выходной selection-буфер и его ёмкость в элементах. |
| `name`, `names`, `identifier`, `num`, `range` | Имя выбираемого объекта или диапазон создаваемых имён. |
| `mode`, `token`, `datatype`, `storagetype`, `components` | Режим selection/render либо описание генерируемого символа: тип данных, вид хранения и число компонентов. |

- [`image\gpu\glDeleteNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L20402)
- [`image\gpu\glGenNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L20407)
- [`image\gpu\glGenSymbolsEXT`](../../docs/core_catalog/bindings/image.lm2#L29602)
- [`image\gpu\glInitNames`](../../docs/core_catalog/bindings/image.lm2#L24757)
- [`image\gpu\glLoadName`](../../docs/core_catalog/bindings/image.lm2#L30608)
- [`image\gpu\glPassThrough`](../../docs/core_catalog/bindings/image.lm2#L26391)
- [`image\gpu\glPassThroughxOES`](../../docs/core_catalog/bindings/image.lm2#L26396)
- [`image\gpu\glPopName`](../../docs/core_catalog/bindings/image.lm2#L24817)
- [`image\gpu\glPushName`](../../docs/core_catalog/bindings/image.lm2#L30613)
- [`image\gpu\glRenderMode`](../../docs/core_catalog/bindings/image.lm2#L30514)
- [`image\gpu\glSelectBuffer`](../../docs/core_catalog/bindings/image.lm2#L5214)

<a id="purpose-debug-text"></a>
## Отладочный текст

Отладочный текст строится из символов выбранного шрифта и отправляется на рисование вместе с остальными командами. Можно отдельно задать цвет, положение курсора и размер текстового холста.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `desc`, `font_index`, `layer_id` | Контекст рисования текста, его настройки, номер шрифта и слой вывода. |
| `str`, `len`, `fmt`, `args`, `varargs`, `c` | Строка и её длина, формат с аргументами либо отдельный символ. |
| `x`, `y`, `dx`, `dy`, `w`, `h` | Положение текста, смещение курсора и размеры текстового холста. |
| `r`, `g`, `b`, `a`, `rgba` | Цвет текста отдельными компонентами или упакованным RGBA. |

- [`image\gpu\sdtx_canvas`](../../docs/core_catalog/bindings/image.lm2#L62973)
- [`image\gpu\sdtx_color1i`](../../docs/core_catalog/bindings/image.lm2#L65768)
- [`image\gpu\sdtx_color3b`](../../docs/core_catalog/bindings/image.lm2#L65848)
- [`image\gpu\sdtx_color3f`](../../docs/core_catalog/bindings/image.lm2#L62898)
- [`image\gpu\sdtx_color4b`](../../docs/core_catalog/bindings/image.lm2#L65871)
- [`image\gpu\sdtx_color4f`](../../docs/core_catalog/bindings/image.lm2#L62921)
- [`image\gpu\sdtx_context_draw`](../../docs/core_catalog/bindings/image.lm2#L64835)
- [`image\gpu\sdtx_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L63648)
- [`image\gpu\sdtx_crlf`](../../docs/core_catalog/bindings/image.lm2#L64282)
- [`image\gpu\sdtx_default_context`](../../docs/core_catalog/bindings/image.lm2#L64287)
- [`image\gpu\sdtx_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L64840)
- [`image\gpu\sdtx_draw`](../../docs/core_catalog/bindings/image.lm2#L64292)
- [`image\gpu\sdtx_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L63263)
- [`image\gpu\sdtx_font`](../../docs/core_catalog/bindings/image.lm2#L63228)
- [`image\gpu\sdtx_font_c64`](../../docs/core_catalog/bindings/image.lm2#L64297)
- [`image\gpu\sdtx_font_cpc`](../../docs/core_catalog/bindings/image.lm2#L64302)
- [`image\gpu\sdtx_font_kc853`](../../docs/core_catalog/bindings/image.lm2#L64307)
- [`image\gpu\sdtx_font_kc854`](../../docs/core_catalog/bindings/image.lm2#L64312)
- [`image\gpu\sdtx_font_oric`](../../docs/core_catalog/bindings/image.lm2#L64317)
- [`image\gpu\sdtx_font_z1013`](../../docs/core_catalog/bindings/image.lm2#L64322)
- [`image\gpu\sdtx_get_cleared_fmt_buffer`](../../docs/core_catalog/bindings/image.lm2#L64327)
- [`image\gpu\sdtx_get_context`](../../docs/core_catalog/bindings/image.lm2#L64332)
- [`image\gpu\sdtx_home`](../../docs/core_catalog/bindings/image.lm2#L64337)
- [`image\gpu\sdtx_layer`](../../docs/core_catalog/bindings/image.lm2#L63268)
- [`image\gpu\sdtx_make_context`](../../docs/core_catalog/bindings/image.lm2#L65403)
- [`image\gpu\sdtx_move`](../../docs/core_catalog/bindings/image.lm2#L62825)
- [`image\gpu\sdtx_move_x`](../../docs/core_catalog/bindings/image.lm2#L62814)
- [`image\gpu\sdtx_move_y`](../../docs/core_catalog/bindings/image.lm2#L62835)
- [`image\gpu\sdtx_origin`](../../docs/core_catalog/bindings/image.lm2#L62994)
- [`image\gpu\sdtx_pos`](../../docs/core_catalog/bindings/image.lm2#L62999)
- [`image\gpu\sdtx_pos_x`](../../docs/core_catalog/bindings/image.lm2#L62983)
- [`image\gpu\sdtx_pos_y`](../../docs/core_catalog/bindings/image.lm2#L63191)
- [`image\gpu\sdtx_printf`](../../docs/core_catalog/bindings/image.lm2#L63907)
- [`image\gpu\sdtx_putc`](../../docs/core_catalog/bindings/image.lm2#L62780)
- [`image\gpu\sdtx_putr`](../../docs/core_catalog/bindings/image.lm2#L63931)
- [`image\gpu\sdtx_puts`](../../docs/core_catalog/bindings/image.lm2#L65747)
- [`image\gpu\sdtx_set_context`](../../docs/core_catalog/bindings/image.lm2#L64845)
- [`image\gpu\sdtx_setup`](../../docs/core_catalog/bindings/image.lm2#L65408)
- [`image\gpu\sdtx_shutdown`](../../docs/core_catalog/bindings/image.lm2#L64342)
- [`image\gpu\sdtx_vprintf`](../../docs/core_catalog/bindings/image.lm2#L63961)

<a id="purpose-timing"></a>
## Время и счётчики кадров

Счётчики времени измеряют интервалы, а сведения о кадрах помогают связать их с циклом приложения. Сохраните два отсчёта одной шкалы и преобразуйте их разность в нужную единицу времени.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ticks`, `start_ticks`, `old_ticks`, `new_ticks`, `frame_ticks`, `last_time` | Значения таймера: начало/конец интервала, длительность кадра или сохранённый предыдущий момент. Разность ticks переводится в выбранные единицы соответствующим методом. |

- [`image\gpu\stm_diff`](../../docs/core_catalog/bindings/image.lm2#L65800)
- [`image\gpu\stm_laptime`](../../docs/core_catalog/bindings/image.lm2#L65605)
- [`image\gpu\stm_ms`](../../docs/core_catalog/bindings/image.lm2#L65820)
- [`image\gpu\stm_now`](../../docs/core_catalog/bindings/image.lm2#L64667)
- [`image\gpu\stm_ns`](../../docs/core_catalog/bindings/image.lm2#L65825)
- [`image\gpu\stm_round_to_common_refresh_rate`](../../docs/core_catalog/bindings/image.lm2#L65789)
- [`image\gpu\stm_sec`](../../docs/core_catalog/bindings/image.lm2#L65830)
- [`image\gpu\stm_setup`](../../docs/core_catalog/bindings/image.lm2#L64672)
- [`image\gpu\stm_since`](../../docs/core_catalog/bindings/image.lm2#L65810)
- [`image\gpu\stm_us`](../../docs/core_catalog/bindings/image.lm2#L65835)

<a id="purpose-arguments"></a>
## Параметры приложения

Аргументы приложения доступны как пары ключ–значение. После настройки разбора можно перечислять пары, проверять наличие ключа и получать его значение.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `desc` | Описание параметров запуска приложения. |
| `key`, `val`, `def`, `index` | Ключ параметра, искомое значение, значение по умолчанию и номер записи при перечислении. |

- [`image\gpu\sargs_boolean`](../../docs/core_catalog/bindings/image.lm2#L65558)
- [`image\gpu\sargs_equals`](../../docs/core_catalog/bindings/image.lm2#L65595)
- [`image\gpu\sargs_exists`](../../docs/core_catalog/bindings/image.lm2#L65563)
- [`image\gpu\sargs_find`](../../docs/core_catalog/bindings/image.lm2#L65568)
- [`image\gpu\sargs_isvalid`](../../docs/core_catalog/bindings/image.lm2#L64262)
- [`image\gpu\sargs_key_at`](../../docs/core_catalog/bindings/image.lm2#L63248)
- [`image\gpu\sargs_num_args`](../../docs/core_catalog/bindings/image.lm2#L64267)
- [`image\gpu\sargs_setup`](../../docs/core_catalog/bindings/image.lm2#L65388)
- [`image\gpu\sargs_shutdown`](../../docs/core_catalog/bindings/image.lm2#L64272)
- [`image\gpu\sargs_value`](../../docs/core_catalog/bindings/image.lm2#L65573)
- [`image\gpu\sargs_value_at`](../../docs/core_catalog/bindings/image.lm2#L63253)
- [`image\gpu\sargs_value_def`](../../docs/core_catalog/bindings/image.lm2#L65584)

<a id="example-capi_e48bd3f1f2923583"></a>
### Пример: `image\gpu\sargs_num_args`

Подсчёт двух переданных пар ключ/значение: alpha=1 и beta=2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\gpu\sokol\prepared\sargs_num_args(request := activeRequest)
```

Условия примера:

- Соберите и подключите `SOKOL_ARGS_IMPL`, инициализируйте один изолированный экземпляр `sargs` с `argc = 3` и `argv = ["lmx-test","alpha=1","beta=2"]`, затем завершите его после вызова.
- Для этого точного количества используйте нативную платформу либо веб-пример с пустой строкой запроса URL: дополнительные аргументы URL меняют результат.

В проверке примера ожидается: `2`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_sokol.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_sokol.help.lmx#L61)

[Все группы операторов](../operators.ru.md)
