# Вершины и атрибуты — 1

Вершины и атрибуты — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L70158) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L3117) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-vertices"></a>
## Вершины и атрибуты

Атрибуты связывают данные вершины с входами шейдера. Для массива задаются число компонентов, тип, шаг между вершинами и смещение; индексный буфер позволяет использовать одну вершину в нескольких примитивах.

Треугольник использует три вершины с двумя координатами в каждой. Описание атрибута связывает пары из position с соответствующим входом шейдера.

```lmx
Vertices:
    [3][2]float: position [[-1.0 -1.0] [1.0 -1.0] [0.0 1.0]]
```

<a id="family-vertices-drawing"></a>
### Рисование примитивов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mode`, `render_pass` | Вид примитива либо графический проход SDL. |
| `count`, `num_vertices`, `num_indices`, `first_vertex`, `first_index` | Число вершин/индексов и начальная позиция в соответствующем массиве. |
| `indices`, `type`, `buffer`, `offset` | Массив индексов и их тип либо буфер команд со смещением в байтах. При element-buffer indices задаёт байтовое смещение. |
| `instancecount`, `num_instances`, `first_instance`, `baseinstance` | Число экземпляров и номер первого экземпляра. |
| `basevertex`, `vertex_offset`, `start`, `end`, `i` | Смещение, прибавляемое к индексу вершины; start/end ограничивают диапазон индексов, i выбирает одну запись массива. |
| `draw_count`, `drawcount` | Количество отдельных команд рисования. |

- [`image\gpu\DrawGPUIndexedPrimitives`](../../docs/core_catalog/bindings/image.lm2#L77967) — Нарисовать данные с текущим графическим состоянием, индексным буфером и множественными экземплярами.
- [`image\gpu\DrawGPUIndexedPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L77968) — Нарисовать данные с текущим графическим состоянием, индексным буфером и параметрами из буфера.
- [`image\gpu\DrawGPUPrimitives`](../../docs/core_catalog/bindings/image.lm2#L77969) — Нарисовать данные с текущим графическим состоянием.
- [`image\gpu\DrawGPUPrimitivesIndirect`](../../docs/core_catalog/bindings/image.lm2#L77970) — Нарисовать данные с текущим графическим состоянием и параметрами из буфера.
- [`image\gpu\glArrayElement`](../../docs/core_catalog/bindings/image.lm2#L78303)
- [`image\gpu\glArrayElementEXT`](../../docs/core_catalog/bindings/image.lm2#L78304)
- [`image\gpu\glDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L78832)
- [`image\gpu\glDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L78833)
- [`image\gpu\glDrawElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L78834)
- [`image\gpu\glDrawElementsInstancedBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L78841)
- [`image\gpu\glDrawElementsInstancedBaseVertexBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L78842)
- [`image\gpu\glDrawElementsInstancedBaseVertexBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L78843)
- [`image\gpu\glDrawElementsInstancedBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L78844)
- [`image\gpu\glDrawElementsInstancedBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L78845)
- [`image\gpu\glDrawRangeElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L78855)
- [`image\gpu\glDrawRangeElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L78856)
- [`image\gpu\glDrawRangeElementsBaseVertexOES`](../../docs/core_catalog/bindings/image.lm2#L78857)
- [`image\gpu\glMultiDrawElementsBaseVertex`](../../docs/core_catalog/bindings/image.lm2#L79846)
- [`image\gpu\glMultiDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L79847)

<a id="family-vertices-layout"></a>
### Массивы и раскладка атрибутов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `pointer`, `ptr`, `buffer`, `offset`, `relativeoffset`, `stride`, `ptrstride`, `type`, `size`, `normalized` | Для Pointer/Format size — число компонентов, type — их тип; шаги/смещения задаются в байтах, normalized управляет преобразованием целых в float. GetActiveAttrib/ARB вместо этого возвращает в size число значений GLSL-типа, а в type — этот тип: у одного vec3 size = 1. |
| `index`, `attribindex`, `bindingindex`, `vaobj` | Индекс атрибута, номер привязки vertex-buffer и объект vertex array. |
| `divisor` | Число экземпляров, после которого выбирается следующий элемент атрибута. Ноль означает смену для каждой вершины. |
| `array`, `arrays`, `n`, `count`, `first` | Выбор vertex array или массив объектов и его количество; first — первая изменяемая привязка. |
| `program`, `programObj`, `name`, `maxLength`, `length`, `pname`, `param`, `params`, `data`, `target`, `bufSize`, `format`, `code`, `v`, `tx`, `ty`, `tz` | Программа/имя атрибута и выходные сведения о раскладке. bufSize/maxLength ограничивают выходной буфер; tx/ty/tz задают коэффициенты формата tangent/binormal. |

- [`image\gpu\glArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L78305)
- [`image\gpu\glBindAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L78328)
- [`image\gpu\glBindAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L78329)
- [`image\gpu\glBindVertexArray`](../../docs/core_catalog/bindings/image.lm2#L78373)
- [`image\gpu\glBindVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78374)
- [`image\gpu\glBindVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L78375)
- [`image\gpu\glBinormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L78391)
- [`image\gpu\glColorPointer`](../../docs/core_catalog/bindings/image.lm2#L78562)
- [`image\gpu\glColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L78563)
- [`image\gpu\glColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L78564)
- [`image\gpu\glColorPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L78565)
- [`image\gpu\glCreateVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L78704)
- [`image\gpu\glDeleteVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L78763)
- [`image\gpu\glDeleteVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78764)
- [`image\gpu\glDeleteVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L78765)
- [`image\gpu\glDisableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L78794)
- [`image\gpu\glDisableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L78795)
- [`image\gpu\glDisableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L78796)
- [`image\gpu\glDisableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78797)
- [`image\gpu\glDisableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L78798)
- [`image\gpu\glDisableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L78799)
- [`image\gpu\glEdgeFlagFormatNV`](../../docs/core_catalog/bindings/image.lm2#L78873)
- [`image\gpu\glEdgeFlagPointer`](../../docs/core_catalog/bindings/image.lm2#L78874)
- [`image\gpu\glEdgeFlagPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L78875)
- [`image\gpu\glEdgeFlagPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L78876)
- [`image\gpu\glElementPointerAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78878)
- [`image\gpu\glElementPointerATI`](../../docs/core_catalog/bindings/image.lm2#L78879)
- [`image\gpu\glEnableVertexArrayAttrib`](../../docs/core_catalog/bindings/image.lm2#L78887)
- [`image\gpu\glEnableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L78888)
- [`image\gpu\glEnableVertexArrayEXT`](../../docs/core_catalog/bindings/image.lm2#L78889)
- [`image\gpu\glEnableVertexAttribAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78890)
- [`image\gpu\glEnableVertexAttribArray`](../../docs/core_catalog/bindings/image.lm2#L78891)
- [`image\gpu\glEnableVertexAttribArrayARB`](../../docs/core_catalog/bindings/image.lm2#L78892)
- [`image\gpu\glFogCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L78972)
- [`image\gpu\glFogCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L78973)
- [`image\gpu\glFogCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L78974)
- [`image\gpu\glGenVertexArrays`](../../docs/core_catalog/bindings/image.lm2#L79081)
- [`image\gpu\glGenVertexArraysAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79082)
- [`image\gpu\glGenVertexArraysOES`](../../docs/core_catalog/bindings/image.lm2#L79083)
- [`image\gpu\glGetActiveAttrib`](../../docs/core_catalog/bindings/image.lm2#L79091)
- [`image\gpu\glGetActiveAttribARB`](../../docs/core_catalog/bindings/image.lm2#L79092)
- [`image\gpu\glGetArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L79103)
- [`image\gpu\glGetArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L79104)
- [`image\gpu\glGetAttribLocation`](../../docs/core_catalog/bindings/image.lm2#L79107)
- [`image\gpu\glGetAttribLocationARB`](../../docs/core_catalog/bindings/image.lm2#L79108)
- [`image\gpu\glGetMapAttribParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L79235)
- [`image\gpu\glGetMapAttribParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L79236)
- [`image\gpu\glGetPointerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L79336)
- [`image\gpu\glGetPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L79337)
- [`image\gpu\glGetPointerv`](../../docs/core_catalog/bindings/image.lm2#L79338)
- [`image\gpu\glGetPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L79339)
- [`image\gpu\glGetPointervKHR`](../../docs/core_catalog/bindings/image.lm2#L79340)
- [`image\gpu\glGetVertexArrayIndexed64iv`](../../docs/core_catalog/bindings/image.lm2#L79503)
- [`image\gpu\glGetVertexArrayIndexediv`](../../docs/core_catalog/bindings/image.lm2#L79504)
- [`image\gpu\glGetVertexArrayIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L79505)
- [`image\gpu\glGetVertexArrayIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L79506)
- [`image\gpu\glGetVertexArrayPointeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L79507)
- [`image\gpu\glGetVertexArrayPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L79508)
- [`image\gpu\glGetVertexArrayiv`](../../docs/core_catalog/bindings/image.lm2#L79509)
- [`image\gpu\glGetVertexAttribArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L79510)
- [`image\gpu\glGetVertexAttribArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L79511)
- [`image\gpu\glGetVertexAttribIiv`](../../docs/core_catalog/bindings/image.lm2#L79512)
- [`image\gpu\glGetVertexAttribIivEXT`](../../docs/core_catalog/bindings/image.lm2#L79513)
- [`image\gpu\glGetVertexAttribIuiv`](../../docs/core_catalog/bindings/image.lm2#L79514)
- [`image\gpu\glGetVertexAttribIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L79515)
- [`image\gpu\glGetVertexAttribLdv`](../../docs/core_catalog/bindings/image.lm2#L79516)
- [`image\gpu\glGetVertexAttribLdvEXT`](../../docs/core_catalog/bindings/image.lm2#L79517)
- [`image\gpu\glGetVertexAttribLi64vNV`](../../docs/core_catalog/bindings/image.lm2#L79518)
- [`image\gpu\glGetVertexAttribLui64vARB`](../../docs/core_catalog/bindings/image.lm2#L79519)
- [`image\gpu\glGetVertexAttribLui64vNV`](../../docs/core_catalog/bindings/image.lm2#L79520)
- [`image\gpu\glGetVertexAttribPointerv`](../../docs/core_catalog/bindings/image.lm2#L79521)
- [`image\gpu\glGetVertexAttribPointervARB`](../../docs/core_catalog/bindings/image.lm2#L79522)
- [`image\gpu\glGetVertexAttribPointervNV`](../../docs/core_catalog/bindings/image.lm2#L79523)
- [`image\gpu\glGetVertexAttribdv`](../../docs/core_catalog/bindings/image.lm2#L79524)
- [`image\gpu\glGetVertexAttribdvARB`](../../docs/core_catalog/bindings/image.lm2#L79525)
- [`image\gpu\glGetVertexAttribdvNV`](../../docs/core_catalog/bindings/image.lm2#L79526)
- [`image\gpu\glGetVertexAttribfv`](../../docs/core_catalog/bindings/image.lm2#L79527)
- [`image\gpu\glGetVertexAttribfvARB`](../../docs/core_catalog/bindings/image.lm2#L79528)
- [`image\gpu\glGetVertexAttribfvNV`](../../docs/core_catalog/bindings/image.lm2#L79529)
- [`image\gpu\glGetVertexAttribiv`](../../docs/core_catalog/bindings/image.lm2#L79530)
- [`image\gpu\glGetVertexAttribivARB`](../../docs/core_catalog/bindings/image.lm2#L79531)
- [`image\gpu\glGetVertexAttribivNV`](../../docs/core_catalog/bindings/image.lm2#L79532)
- [`image\gpu\glIndexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L79609)
- [`image\gpu\glIndexPointer`](../../docs/core_catalog/bindings/image.lm2#L79613)
- [`image\gpu\glIndexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L79614)
- [`image\gpu\glIndexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L79615)
- [`image\gpu\glInterleavedArrays`](../../docs/core_catalog/bindings/image.lm2#L79632)
- [`image\gpu\glIsVertexArray`](../../docs/core_catalog/bindings/image.lm2#L79692)
- [`image\gpu\glIsVertexArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79693)
- [`image\gpu\glIsVertexArrayOES`](../../docs/core_catalog/bindings/image.lm2#L79694)
- [`image\gpu\glIsVertexAttribEnabledAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79695)
- [`image\gpu\glLockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L79736)
- [`image\gpu\glMatrixIndexPointerARB`](../../docs/core_catalog/bindings/image.lm2#L79787)
- [`image\gpu\glNormalFormatNV`](../../docs/core_catalog/bindings/image.lm2#L80064)
- [`image\gpu\glNormalPointer`](../../docs/core_catalog/bindings/image.lm2#L80067)
- [`image\gpu\glNormalPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L80068)
- [`image\gpu\glNormalPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L80069)
- [`image\gpu\glNormalPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L80070)
- [`image\gpu\glReplacementCodePointerSUN`](../../docs/core_catalog/bindings/image.lm2#L80453)
- [`image\gpu\glReplacementCodeuiSUN`](../../docs/core_catalog/bindings/image.lm2#L80464)
- [`image\gpu\glSecondaryColorPointer`](../../docs/core_catalog/bindings/image.lm2#L80561)
- [`image\gpu\glSecondaryColorPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L80562)
- [`image\gpu\glSecondaryColorPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L80563)
- [`image\gpu\glTangent3bEXT`](../../docs/core_catalog/bindings/image.lm2#L80629)
- [`image\gpu\glTangent3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L80630)
- [`image\gpu\glTangent3dEXT`](../../docs/core_catalog/bindings/image.lm2#L80631)
- [`image\gpu\glTangent3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L80632)
- [`image\gpu\glTangent3fEXT`](../../docs/core_catalog/bindings/image.lm2#L80633)
- [`image\gpu\glTangent3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L80634)
- [`image\gpu\glTangent3iEXT`](../../docs/core_catalog/bindings/image.lm2#L80635)
- [`image\gpu\glTangent3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L80636)
- [`image\gpu\glTangent3sEXT`](../../docs/core_catalog/bindings/image.lm2#L80637)
- [`image\gpu\glTangent3svEXT`](../../docs/core_catalog/bindings/image.lm2#L80638)
- [`image\gpu\glTangentPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L80639)
- [`image\gpu\glUnlockArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L81005)
- [`image\gpu\glVertexArrayAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L81087)
- [`image\gpu\glVertexArrayAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L81088)
- [`image\gpu\glVertexArrayAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L81089)
- [`image\gpu\glVertexArrayAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L81090)
- [`image\gpu\glVertexArrayBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L81092)
- [`image\gpu\glVertexArrayColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L81093)
- [`image\gpu\glVertexArrayEdgeFlagOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L81094)
- [`image\gpu\glVertexArrayFogCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L81096)
- [`image\gpu\glVertexArrayIndexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L81097)
- [`image\gpu\glVertexArrayNormalOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L81099)
- [`image\gpu\glVertexArrayParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L81100)
- [`image\gpu\glVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L81101)
- [`image\gpu\glVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L81102)
- [`image\gpu\glVertexArraySecondaryColorOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L81103)
- [`image\gpu\glVertexArrayVertexAttribBindingEXT`](../../docs/core_catalog/bindings/image.lm2#L81105)
- [`image\gpu\glVertexArrayVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L81106)
- [`image\gpu\glVertexArrayVertexAttribFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L81107)
- [`image\gpu\glVertexArrayVertexAttribIFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L81108)
- [`image\gpu\glVertexArrayVertexAttribIOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L81109)
- [`image\gpu\glVertexArrayVertexAttribLFormatEXT`](../../docs/core_catalog/bindings/image.lm2#L81110)
- [`image\gpu\glVertexArrayVertexAttribLOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L81111)
- [`image\gpu\glVertexArrayVertexAttribOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L81112)
- [`image\gpu\glVertexArrayVertexBindingDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L81113)
- [`image\gpu\glVertexArrayVertexOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L81116)

<a id="family-vertices-attributes"></a>
### Значения атрибутов вершины

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс атрибута вершины. |
| `x` | Компоненты атрибута либо массив компонентов. Число компонентов задано именем метода. |
| `points`, `size`, `stride`, `order`, `u1`, `u2`, `v1`, `v2`, `uorder`, `vorder`, `ustride`, `vstride` | Контрольные точки evaluator: размер компоненты, шаги в элементах, число точек и параметрические границы. |

- [`image\gpu\glMapVertexAttrib1dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79776)
- [`image\gpu\glMapVertexAttrib1fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79777)
- [`image\gpu\glMapVertexAttrib2dAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79778)
- [`image\gpu\glMapVertexAttrib2fAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79779)
- [`image\gpu\glVertexAttrib1d`](../../docs/core_catalog/bindings/image.lm2#L81117)
- [`image\gpu\glVertexAttrib1dARB`](../../docs/core_catalog/bindings/image.lm2#L81118)
- [`image\gpu\glVertexAttrib1dNV`](../../docs/core_catalog/bindings/image.lm2#L81119)

<a id="family-vertices-vertex"></a>
### Координаты вершин

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Координаты вершины отдельными компонентами или массивом; w — однородная координата. |
| `stream` | Номер вершинного потока расширения. |
| `nx`, `ny`, `nz`, `r`, `g`, `b`, `a`, `rc`, `c` | Нормаль и цвет в методах, передающих сразу несколько свойств вершины. |
| `mode`, `n` | Вид примитива, число/тип значений и параметры смешивания вершин; weight задаёт вес. |

- [`image\gpu\glClientActiveVertexStreamATI`](../../docs/core_catalog/bindings/image.lm2#L78490)
- [`image\gpu\glColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L78505)
- [`image\gpu\glColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L78506)
- [`image\gpu\glColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L78527)
- [`image\gpu\glColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L78528)
- [`image\gpu\glColor4ubVertex2fSUN`](../../docs/core_catalog/bindings/image.lm2#L78537)
- [`image\gpu\glColor4ubVertex2fvSUN`](../../docs/core_catalog/bindings/image.lm2#L78538)
- [`image\gpu\glColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L78539)
- [`image\gpu\glColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L78540)
- [`image\gpu\glNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L80053)
- [`image\gpu\glNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L80054)
- [`image\gpu\glProvokingVertex`](../../docs/core_catalog/bindings/image.lm2#L80372)
- [`image\gpu\glProvokingVertexEXT`](../../docs/core_catalog/bindings/image.lm2#L80373)
- [`image\gpu\glReplacementCodeuiColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L80456)
- [`image\gpu\glReplacementCodeuiColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L80457)
- [`image\gpu\glReplacementCodeuiColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L80458)
- [`image\gpu\glReplacementCodeuiColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L80459)
- [`image\gpu\glReplacementCodeuiColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L80460)
- [`image\gpu\glReplacementCodeuiColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L80461)
- [`image\gpu\glReplacementCodeuiNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L80462)
- [`image\gpu\glReplacementCodeuiNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L80463)
- [`image\gpu\glReplacementCodeuiVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L80471)
- [`image\gpu\glReplacementCodeuiVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L80472)
- [`image\gpu\glVertex2bOES`](../../docs/core_catalog/bindings/image.lm2#L81045)
- [`image\gpu\glVertex2bvOES`](../../docs/core_catalog/bindings/image.lm2#L81046)
- [`image\gpu\glVertex2d`](../../docs/core_catalog/bindings/image.lm2#L81047)
- [`image\gpu\glVertex2dv`](../../docs/core_catalog/bindings/image.lm2#L81048)
- [`image\gpu\glVertex2f`](../../docs/core_catalog/bindings/image.lm2#L81049)
- [`image\gpu\glVertex2fv`](../../docs/core_catalog/bindings/image.lm2#L81050)
- [`image\gpu\glVertex2hNV`](../../docs/core_catalog/bindings/image.lm2#L81051)
- [`image\gpu\glVertex2hvNV`](../../docs/core_catalog/bindings/image.lm2#L81052)
- [`image\gpu\glVertex2i`](../../docs/core_catalog/bindings/image.lm2#L81053)
- [`image\gpu\glVertex2iv`](../../docs/core_catalog/bindings/image.lm2#L81054)
- [`image\gpu\glVertex2s`](../../docs/core_catalog/bindings/image.lm2#L81055)
- [`image\gpu\glVertex2sv`](../../docs/core_catalog/bindings/image.lm2#L81056)
- [`image\gpu\glVertex2xOES`](../../docs/core_catalog/bindings/image.lm2#L81057)
- [`image\gpu\glVertex2xvOES`](../../docs/core_catalog/bindings/image.lm2#L81058)
- [`image\gpu\glVertex3bOES`](../../docs/core_catalog/bindings/image.lm2#L81059)
- [`image\gpu\glVertex3bvOES`](../../docs/core_catalog/bindings/image.lm2#L81060)
- [`image\gpu\glVertex3d`](../../docs/core_catalog/bindings/image.lm2#L81061)
- [`image\gpu\glVertex3dv`](../../docs/core_catalog/bindings/image.lm2#L81062)
- [`image\gpu\glVertex3f`](../../docs/core_catalog/bindings/image.lm2#L81063)
- [`image\gpu\glVertex3fv`](../../docs/core_catalog/bindings/image.lm2#L81064)
- [`image\gpu\glVertex3hNV`](../../docs/core_catalog/bindings/image.lm2#L81065)
- [`image\gpu\glVertex3hvNV`](../../docs/core_catalog/bindings/image.lm2#L81066)
- [`image\gpu\glVertex3i`](../../docs/core_catalog/bindings/image.lm2#L81067)
- [`image\gpu\glVertex3iv`](../../docs/core_catalog/bindings/image.lm2#L81068)
- [`image\gpu\glVertex3s`](../../docs/core_catalog/bindings/image.lm2#L81069)
- [`image\gpu\glVertex3sv`](../../docs/core_catalog/bindings/image.lm2#L81070)
- [`image\gpu\glVertex3xOES`](../../docs/core_catalog/bindings/image.lm2#L81071)
- [`image\gpu\glVertex3xvOES`](../../docs/core_catalog/bindings/image.lm2#L81072)
- [`image\gpu\glVertex4bOES`](../../docs/core_catalog/bindings/image.lm2#L81073)
- [`image\gpu\glVertex4bvOES`](../../docs/core_catalog/bindings/image.lm2#L81074)
- [`image\gpu\glVertex4d`](../../docs/core_catalog/bindings/image.lm2#L81075)
- [`image\gpu\glVertex4dv`](../../docs/core_catalog/bindings/image.lm2#L81076)
- [`image\gpu\glVertex4f`](../../docs/core_catalog/bindings/image.lm2#L81077)
- [`image\gpu\glVertex4fv`](../../docs/core_catalog/bindings/image.lm2#L81078)
- [`image\gpu\glVertex4hNV`](../../docs/core_catalog/bindings/image.lm2#L81079)
- [`image\gpu\glVertex4hvNV`](../../docs/core_catalog/bindings/image.lm2#L81080)
- [`image\gpu\glVertex4i`](../../docs/core_catalog/bindings/image.lm2#L81081)
- [`image\gpu\glVertex4iv`](../../docs/core_catalog/bindings/image.lm2#L81082)
- [`image\gpu\glVertex4s`](../../docs/core_catalog/bindings/image.lm2#L81083)
- [`image\gpu\glVertex4sv`](../../docs/core_catalog/bindings/image.lm2#L81084)
- [`image\gpu\glVertex4xOES`](../../docs/core_catalog/bindings/image.lm2#L81085)
- [`image\gpu\glVertex4xvOES`](../../docs/core_catalog/bindings/image.lm2#L81086)

<a id="family-vertices-directions"></a>
### Нормали и бинормали

**Аргументы**

Packed-формы `*P*ui` передают один `uint`, `*P*uiv` — его адрес; `type` задаёт упаковку.

| Параметры | Назначение и использование |
| --- | --- |
| `nx`, `ny`, `nz`, `bx`, `by`, `bz`, `v`, `coords` | Компоненты нормали/бинормали либо массив из трёх компонентов. |
| `stream`, `type` | Номер вершинного потока и представление компонентов. |

- [`image\gpu\glBinormal3bEXT`](../../docs/core_catalog/bindings/image.lm2#L78381)
- [`image\gpu\glBinormal3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L78382)
- [`image\gpu\glBinormal3dEXT`](../../docs/core_catalog/bindings/image.lm2#L78383)
- [`image\gpu\glBinormal3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L78384)
- [`image\gpu\glBinormal3fEXT`](../../docs/core_catalog/bindings/image.lm2#L78385)
- [`image\gpu\glBinormal3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L78386)
- [`image\gpu\glBinormal3iEXT`](../../docs/core_catalog/bindings/image.lm2#L78387)
- [`image\gpu\glBinormal3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L78388)
- [`image\gpu\glBinormal3sEXT`](../../docs/core_catalog/bindings/image.lm2#L78389)
- [`image\gpu\glBinormal3svEXT`](../../docs/core_catalog/bindings/image.lm2#L78390)
- [`image\gpu\glNormal3b`](../../docs/core_catalog/bindings/image.lm2#L80048)
- [`image\gpu\glNormal3bv`](../../docs/core_catalog/bindings/image.lm2#L80049)
- [`image\gpu\glNormal3d`](../../docs/core_catalog/bindings/image.lm2#L80050)
- [`image\gpu\glNormal3dv`](../../docs/core_catalog/bindings/image.lm2#L80051)
- [`image\gpu\glNormal3f`](../../docs/core_catalog/bindings/image.lm2#L80052)
- [`image\gpu\glNormal3fv`](../../docs/core_catalog/bindings/image.lm2#L80055)
- [`image\gpu\glNormal3hNV`](../../docs/core_catalog/bindings/image.lm2#L80056)
- [`image\gpu\glNormal3hvNV`](../../docs/core_catalog/bindings/image.lm2#L80057)
- [`image\gpu\glNormal3i`](../../docs/core_catalog/bindings/image.lm2#L80058)
- [`image\gpu\glNormal3iv`](../../docs/core_catalog/bindings/image.lm2#L80059)
- [`image\gpu\glNormal3s`](../../docs/core_catalog/bindings/image.lm2#L80060)
- [`image\gpu\glNormal3sv`](../../docs/core_catalog/bindings/image.lm2#L80061)
- [`image\gpu\glNormal3xOES`](../../docs/core_catalog/bindings/image.lm2#L80062)
- [`image\gpu\glNormal3xvOES`](../../docs/core_catalog/bindings/image.lm2#L80063)
- [`image\gpu\glNormalP3ui`](../../docs/core_catalog/bindings/image.lm2#L80065)
- [`image\gpu\glNormalP3uiv`](../../docs/core_catalog/bindings/image.lm2#L80066)
- [`image\gpu\glNormalStream3bATI`](../../docs/core_catalog/bindings/image.lm2#L80071)
- [`image\gpu\glNormalStream3bvATI`](../../docs/core_catalog/bindings/image.lm2#L80072)
- [`image\gpu\glNormalStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L80073)
- [`image\gpu\glNormalStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L80074)
- [`image\gpu\glNormalStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L80075)
- [`image\gpu\glNormalStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L80076)
- [`image\gpu\glNormalStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L80077)
- [`image\gpu\glNormalStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L80078)
- [`image\gpu\glNormalStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L80079)
- [`image\gpu\glNormalStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L80080)

<a id="family-vertices-indices"></a>
### Индексы цвета

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c` | Индекс цвета текущей вершины. |
| `component`, `face`, `func`, `mask`, `mode`, `ref` | Выбираемые компоненты/сторона, функция сравнения индекса, маска и опорное значение. |

- [`image\gpu\glIndexFuncEXT`](../../docs/core_catalog/bindings/image.lm2#L79610)
- [`image\gpu\glIndexMask`](../../docs/core_catalog/bindings/image.lm2#L79611)
- [`image\gpu\glIndexMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L79612)
- [`image\gpu\glIndexd`](../../docs/core_catalog/bindings/image.lm2#L79616)
- [`image\gpu\glIndexdv`](../../docs/core_catalog/bindings/image.lm2#L79617)
- [`image\gpu\glIndexf`](../../docs/core_catalog/bindings/image.lm2#L79618)
- [`image\gpu\glIndexfv`](../../docs/core_catalog/bindings/image.lm2#L79619)
- [`image\gpu\glIndexi`](../../docs/core_catalog/bindings/image.lm2#L79620)
- [`image\gpu\glIndexiv`](../../docs/core_catalog/bindings/image.lm2#L79621)
- [`image\gpu\glIndexs`](../../docs/core_catalog/bindings/image.lm2#L79622)
- [`image\gpu\glIndexsv`](../../docs/core_catalog/bindings/image.lm2#L79623)
- [`image\gpu\glIndexub`](../../docs/core_catalog/bindings/image.lm2#L79624)
- [`image\gpu\glIndexubv`](../../docs/core_catalog/bindings/image.lm2#L79625)
- [`image\gpu\glIndexxOES`](../../docs/core_catalog/bindings/image.lm2#L79626)
- [`image\gpu\glIndexxvOES`](../../docs/core_catalog/bindings/image.lm2#L79627)

<a id="family-vertices-primitive"></a>
### Границы и перезапуск примитивов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Значение индекса, разделяющее примитивы при primitive restart. |
| `flag`, `code` | Признак границы ребра или битовый код подсказки cull. |
| `minX`, `minY`, `minZ`, `minW`, `maxX`, `maxY`, `maxZ`, `maxW` | Нижние и верхние границы объёма примитива в однородных координатах. |

- [`image\gpu\glEdgeFlag`](../../docs/core_catalog/bindings/image.lm2#L78872)
- [`image\gpu\glEdgeFlagv`](../../docs/core_catalog/bindings/image.lm2#L78877)
- [`image\gpu\glPrimitiveBoundingBoxARB`](../../docs/core_catalog/bindings/image.lm2#L80179)
- [`image\gpu\glPrimitiveBoundingBoxEXT`](../../docs/core_catalog/bindings/image.lm2#L80180)
- [`image\gpu\glPrimitiveBoundingBoxOES`](../../docs/core_catalog/bindings/image.lm2#L80181)
- [`image\gpu\glPrimitiveRestartIndex`](../../docs/core_catalog/bindings/image.lm2#L80182)
- [`image\gpu\glPrimitiveRestartIndexNV`](../../docs/core_catalog/bindings/image.lm2#L80183)
- [`image\gpu\glPrimitiveRestartNV`](../../docs/core_catalog/bindings/image.lm2#L80184)
- [`image\gpu\glReplacementCodeubSUN`](../../docs/core_catalog/bindings/image.lm2#L80454)
- [`image\gpu\glReplacementCodeubvSUN`](../../docs/core_catalog/bindings/image.lm2#L80455)
- [`image\gpu\glReplacementCodeuivSUN`](../../docs/core_catalog/bindings/image.lm2#L80473)
- [`image\gpu\glReplacementCodeusSUN`](../../docs/core_catalog/bindings/image.lm2#L80474)
- [`image\gpu\glReplacementCodeusvSUN`](../../docs/core_catalog/bindings/image.lm2#L80475)

<a id="family-vertices-saved-state"></a>
### Сохранение и восстановление атрибутов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mask` | Маска групп состояния, сохраняемых в стеке. Pop восстанавливает последнюю запись без аргументов. |

- [`image\gpu\glClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L78491)
- [`image\gpu\glPopAttrib`](../../docs/core_catalog/bindings/image.lm2#L80170)
- [`image\gpu\glPopClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L80171)
- [`image\gpu\glPushAttrib`](../../docs/core_catalog/bindings/image.lm2#L80374)
- [`image\gpu\glPushClientAttrib`](../../docs/core_catalog/bindings/image.lm2#L80375)
- [`image\gpu\glPushClientAttribDefaultEXT`](../../docs/core_catalog/bindings/image.lm2#L80376)

<a id="family-vertices-immediate"></a>
### Вершины с цветом и текстурными координатами

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z` | Положение вершины. |
| `u`, `v` | Текстурные координаты. |
| `r`, `g`, `b`, `a`, `rgba` | Цвет отдельными компонентами либо упакованным RGBA. |

- [`image\gpu\sgl_v2f`](../../docs/core_catalog/bindings/image.lm2#L81863)
- [`image\gpu\sgl_v2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L81864)
- [`image\gpu\sgl_v2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L81865)
- [`image\gpu\sgl_v2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L81866)
- [`image\gpu\sgl_v2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L81867)
- [`image\gpu\sgl_v2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L81868)
- [`image\gpu\sgl_v2f_t2f`](../../docs/core_catalog/bindings/image.lm2#L81869)
- [`image\gpu\sgl_v2f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L81870)
- [`image\gpu\sgl_v2f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L81871)
- [`image\gpu\sgl_v2f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L81872)
- [`image\gpu\sgl_v2f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L81873)
- [`image\gpu\sgl_v2f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L81874)
- [`image\gpu\sgl_v3f`](../../docs/core_catalog/bindings/image.lm2#L81875)
- [`image\gpu\sgl_v3f_c1i`](../../docs/core_catalog/bindings/image.lm2#L81876)
- [`image\gpu\sgl_v3f_c3b`](../../docs/core_catalog/bindings/image.lm2#L81877)
- [`image\gpu\sgl_v3f_c3f`](../../docs/core_catalog/bindings/image.lm2#L81878)
- [`image\gpu\sgl_v3f_c4b`](../../docs/core_catalog/bindings/image.lm2#L81879)
- [`image\gpu\sgl_v3f_c4f`](../../docs/core_catalog/bindings/image.lm2#L81880)
- [`image\gpu\sgl_v3f_t2f`](../../docs/core_catalog/bindings/image.lm2#L81881)
- [`image\gpu\sgl_v3f_t2f_c1i`](../../docs/core_catalog/bindings/image.lm2#L81882)
- [`image\gpu\sgl_v3f_t2f_c3b`](../../docs/core_catalog/bindings/image.lm2#L81883)
- [`image\gpu\sgl_v3f_t2f_c3f`](../../docs/core_catalog/bindings/image.lm2#L81884)
- [`image\gpu\sgl_v3f_t2f_c4b`](../../docs/core_catalog/bindings/image.lm2#L81885)
- [`image\gpu\sgl_v3f_t2f_c4f`](../../docs/core_catalog/bindings/image.lm2#L81886)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
