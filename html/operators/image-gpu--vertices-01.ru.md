# Вершины и атрибуты — 1

Вершины и атрибуты — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\SDL_DrawGPUIndexedPrimitives`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45555) — Нарисовать данные с текущим графическим состоянием, индексным буфером и множественными экземплярами.
- [`image\gpu\SDL_DrawGPUIndexedPrimitivesIndirect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45572) — Нарисовать данные с текущим графическим состоянием, индексным буфером и параметрами из буфера.
- [`image\gpu\SDL_DrawGPUPrimitives`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45587) — Нарисовать данные с текущим графическим состоянием.
- [`image\gpu\SDL_DrawGPUPrimitivesIndirect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45603) — Нарисовать данные с текущим графическим состоянием и параметрами из буфера.
- [`image\gpu\glArrayElement`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61329)
- [`image\gpu\glArrayElementEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61341)
- [`image\gpu\glDrawElementsBaseVertex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69121)
- [`image\gpu\glDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69137)
- [`image\gpu\glDrawElementsBaseVertexOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69153)
- [`image\gpu\glDrawElementsInstancedBaseVertex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69265)
- [`image\gpu\glDrawElementsInstancedBaseVertexBaseInstance`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69282)
- [`image\gpu\glDrawElementsInstancedBaseVertexBaseInstanceEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69300)
- [`image\gpu\glDrawElementsInstancedBaseVertexEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69318)
- [`image\gpu\glDrawElementsInstancedBaseVertexOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69335)
- [`image\gpu\glDrawRangeElementsBaseVertex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69488)
- [`image\gpu\glDrawRangeElementsBaseVertexEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69506)
- [`image\gpu\glDrawRangeElementsBaseVertexOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69524)
- [`image\gpu\glMultiDrawElementsBaseVertex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83370)
- [`image\gpu\glMultiDrawElementsBaseVertexEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83387)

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

- [`image\gpu\glArrayObjectATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61353)
- [`image\gpu\glBindAttribLocation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61675)
- [`image\gpu\glBindAttribLocationARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61689)
- [`image\gpu\glBindVertexArray`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62300)
- [`image\gpu\glBindVertexArrayAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62312)
- [`image\gpu\glBindVertexArrayOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62324)
- [`image\gpu\glBinormalPointerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62540)
- [`image\gpu\glColorPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65008)
- [`image\gpu\glColorPointerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65023)
- [`image\gpu\glColorPointerListIBM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65039)
- [`image\gpu\glColorPointervINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65055)
- [`image\gpu\glCreateVertexArrays`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67374)
- [`image\gpu\glDeleteVertexArrays`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68186)
- [`image\gpu\glDeleteVertexArraysAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68199)
- [`image\gpu\glDeleteVertexArraysOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68212)
- [`image\gpu\glDisableVertexArrayAttrib`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68591)
- [`image\gpu\glDisableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68604)
- [`image\gpu\glDisableVertexArrayEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68617)
- [`image\gpu\glDisableVertexAttribAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68630)
- [`image\gpu\glDisableVertexAttribArray`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68643)
- [`image\gpu\glDisableVertexAttribArrayARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68655)
- [`image\gpu\glEdgeFlagFormatNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69765)
- [`image\gpu\glEdgeFlagPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69777)
- [`image\gpu\glEdgeFlagPointerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69790)
- [`image\gpu\glEdgeFlagPointerListIBM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69804)
- [`image\gpu\glElementPointerAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69830)
- [`image\gpu\glElementPointerATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69843)
- [`image\gpu\glEnableVertexArrayAttrib`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69943)
- [`image\gpu\glEnableVertexArrayAttribEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69956)
- [`image\gpu\glEnableVertexArrayEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69969)
- [`image\gpu\glEnableVertexAttribAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69982)
- [`image\gpu\glEnableVertexAttribArray`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69995)
- [`image\gpu\glEnableVertexAttribArrayARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70007)
- [`image\gpu\glFogCoordPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71027)
- [`image\gpu\glFogCoordPointerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71041)
- [`image\gpu\glFogCoordPointerListIBM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71055)
- [`image\gpu\glGenVertexArrays`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72548)
- [`image\gpu\glGenVertexArraysAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72561)
- [`image\gpu\glGenVertexArraysOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72574)
- [`image\gpu\glGetActiveAttrib`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72676)
- [`image\gpu\glGetActiveAttribARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72694)
- [`image\gpu\glGetArrayObjectfvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72879)
- [`image\gpu\glGetArrayObjectivATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72893)
- [`image\gpu\glGetAttribLocation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72937)
- [`image\gpu\glGetAttribLocationARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72950)
- [`image\gpu\glGetMapAttribParameterfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74747)
- [`image\gpu\glGetMapAttribParameterivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74762)
- [`image\gpu\glGetPointerIndexedvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76238)
- [`image\gpu\glGetPointeri_vEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76252)
- [`image\gpu\glGetPointerv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76266)
- [`image\gpu\glGetPointervEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76279)
- [`image\gpu\glGetPointervKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L76292)
- [`image\gpu\glGetVertexArrayIndexed64iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78636)
- [`image\gpu\glGetVertexArrayIndexediv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78651)
- [`image\gpu\glGetVertexArrayIntegeri_vEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78666)
- [`image\gpu\glGetVertexArrayIntegervEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78681)
- [`image\gpu\glGetVertexArrayPointeri_vEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78695)
- [`image\gpu\glGetVertexArrayPointervEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78710)
- [`image\gpu\glGetVertexArrayiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78724)
- [`image\gpu\glGetVertexAttribArrayObjectfvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78738)
- [`image\gpu\glGetVertexAttribArrayObjectivATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78752)
- [`image\gpu\glGetVertexAttribIiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78766)
- [`image\gpu\glGetVertexAttribIivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78780)
- [`image\gpu\glGetVertexAttribIuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78794)
- [`image\gpu\glGetVertexAttribIuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78808)
- [`image\gpu\glGetVertexAttribLdv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78822)
- [`image\gpu\glGetVertexAttribLdvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78836)
- [`image\gpu\glGetVertexAttribLi64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78850)
- [`image\gpu\glGetVertexAttribLui64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78864)
- [`image\gpu\glGetVertexAttribLui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78878)
- [`image\gpu\glGetVertexAttribPointerv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78892)
- [`image\gpu\glGetVertexAttribPointervARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78906)
- [`image\gpu\glGetVertexAttribPointervNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78920)
- [`image\gpu\glGetVertexAttribdv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78934)
- [`image\gpu\glGetVertexAttribdvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78948)
- [`image\gpu\glGetVertexAttribdvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78962)
- [`image\gpu\glGetVertexAttribfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78976)
- [`image\gpu\glGetVertexAttribfvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L78990)
- [`image\gpu\glGetVertexAttribfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79004)
- [`image\gpu\glGetVertexAttribiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79018)
- [`image\gpu\glGetVertexAttribivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79032)
- [`image\gpu\glGetVertexAttribivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79046)
- [`image\gpu\glIndexFormatNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80168)
- [`image\gpu\glIndexPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80219)
- [`image\gpu\glIndexPointerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80233)
- [`image\gpu\glIndexPointerListIBM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80248)
- [`image\gpu\glInterleavedArrays`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80458)
- [`image\gpu\glIsVertexArray`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81222)
- [`image\gpu\glIsVertexArrayAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81234)
- [`image\gpu\glIsVertexArrayOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81246)
- [`image\gpu\glIsVertexAttribEnabledAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81258)
- [`image\gpu\glLockArraysEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81809)
- [`image\gpu\glMatrixIndexPointerARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82571)
- [`image\gpu\glNormalFormatNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86594)
- [`image\gpu\glNormalPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86633)
- [`image\gpu\glNormalPointerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86647)
- [`image\gpu\glNormalPointerListIBM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86662)
- [`image\gpu\glNormalPointervINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86677)
- [`image\gpu\glReplacementCodePointerSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92271)
- [`image\gpu\glReplacementCodeuiSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92443)
- [`image\gpu\glSecondaryColorPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93752)
- [`image\gpu\glSecondaryColorPointerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93767)
- [`image\gpu\glSecondaryColorPointerListIBM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93782)
- [`image\gpu\glTangent3bEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94727)
- [`image\gpu\glTangent3bvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94741)
- [`image\gpu\glTangent3dEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94753)
- [`image\gpu\glTangent3dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94767)
- [`image\gpu\glTangent3fEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94779)
- [`image\gpu\glTangent3fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94793)
- [`image\gpu\glTangent3iEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94805)
- [`image\gpu\glTangent3ivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94819)
- [`image\gpu\glTangent3sEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94831)
- [`image\gpu\glTangent3svEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94845)
- [`image\gpu\glTangentPointerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94857)
- [`image\gpu\glUnlockArraysEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100364)
- [`image\gpu\glVertexArrayAttribBinding`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101428)
- [`image\gpu\glVertexArrayAttribFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101442)
- [`image\gpu\glVertexArrayAttribIFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101459)
- [`image\gpu\glVertexArrayAttribLFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101475)
- [`image\gpu\glVertexArrayBindingDivisor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101507)
- [`image\gpu\glVertexArrayColorOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101521)
- [`image\gpu\glVertexArrayEdgeFlagOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101538)
- [`image\gpu\glVertexArrayFogCoordOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101566)
- [`image\gpu\glVertexArrayIndexOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101582)
- [`image\gpu\glVertexArrayNormalOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101616)
- [`image\gpu\glVertexArrayParameteriAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101632)
- [`image\gpu\glVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101645)
- [`image\gpu\glVertexArrayRangeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101658)
- [`image\gpu\glVertexArraySecondaryColorOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101671)
- [`image\gpu\glVertexArrayVertexAttribBindingEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101705)
- [`image\gpu\glVertexArrayVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101719)
- [`image\gpu\glVertexArrayVertexAttribFormatEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101733)
- [`image\gpu\glVertexArrayVertexAttribIFormatEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101750)
- [`image\gpu\glVertexArrayVertexAttribIOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101766)
- [`image\gpu\glVertexArrayVertexAttribLFormatEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101784)
- [`image\gpu\glVertexArrayVertexAttribLOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101800)
- [`image\gpu\glVertexArrayVertexAttribOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101818)
- [`image\gpu\glVertexArrayVertexBindingDivisorEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101837)
- [`image\gpu\glVertexArrayVertexOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101884)

<a id="family-vertices-attributes"></a>
### Значения атрибутов вершины

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс атрибута вершины. |
| `x` | Компоненты атрибута либо массив компонентов. Число компонентов задано именем метода. |
| `points`, `size`, `stride`, `order`, `u1`, `u2`, `v1`, `v2`, `uorder`, `vorder`, `ustride`, `vstride` | Контрольные точки evaluator: размер компоненты, шаги в элементах, число точек и параметрические границы. |

- [`image\gpu\glMapVertexAttrib1dAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82389)
- [`image\gpu\glMapVertexAttrib1fAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82407)
- [`image\gpu\glMapVertexAttrib2dAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82425)
- [`image\gpu\glMapVertexAttrib2fAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82447)
- [`image\gpu\glVertexAttrib1d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101901)
- [`image\gpu\glVertexAttrib1dARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101914)
- [`image\gpu\glVertexAttrib1dNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101927)

<a id="family-vertices-vertex"></a>
### Координаты вершин

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Координаты вершины отдельными компонентами или массивом; w — однородная координата. |
| `stream` | Номер вершинного потока расширения. |
| `nx`, `ny`, `nz`, `r`, `g`, `b`, `a`, `rc`, `c` | Нормаль и цвет в методах, передающих сразу несколько свойств вершины. |
| `mode`, `n` | Вид примитива, число/тип значений и параметры смешивания вершин; weight задаёт вес. |

- [`image\gpu\glClientActiveVertexStreamATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64000)
- [`image\gpu\glColor3fVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64197)
- [`image\gpu\glColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64214)
- [`image\gpu\glColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64490)
- [`image\gpu\glColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64511)
- [`image\gpu\glColor4ubVertex2fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64633)
- [`image\gpu\glColor4ubVertex2fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64650)
- [`image\gpu\glColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64663)
- [`image\gpu\glColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64681)
- [`image\gpu\glNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86448)
- [`image\gpu\glNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86465)
- [`image\gpu\glProvokingVertex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91157)
- [`image\gpu\glProvokingVertexEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91169)
- [`image\gpu\glReplacementCodeuiColor3fVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92309)
- [`image\gpu\glReplacementCodeuiColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92327)
- [`image\gpu\glReplacementCodeuiColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92341)
- [`image\gpu\glReplacementCodeuiColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92363)
- [`image\gpu\glReplacementCodeuiColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92378)
- [`image\gpu\glReplacementCodeuiColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92397)
- [`image\gpu\glReplacementCodeuiNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92411)
- [`image\gpu\glReplacementCodeuiNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92429)
- [`image\gpu\glReplacementCodeuiVertex3fSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92561)
- [`image\gpu\glReplacementCodeuiVertex3fvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92576)
- [`image\gpu\glVertex2bOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100885)
- [`image\gpu\glVertex2bvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100898)
- [`image\gpu\glVertex2d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100910)
- [`image\gpu\glVertex2dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100923)
- [`image\gpu\glVertex2f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100935)
- [`image\gpu\glVertex2fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100948)
- [`image\gpu\glVertex2hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100960)
- [`image\gpu\glVertex2hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100973)
- [`image\gpu\glVertex2i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100985)
- [`image\gpu\glVertex2iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100998)
- [`image\gpu\glVertex2s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101010)
- [`image\gpu\glVertex2sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101023)
- [`image\gpu\glVertex2xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101035)
- [`image\gpu\glVertex2xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101047)
- [`image\gpu\glVertex3bOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101059)
- [`image\gpu\glVertex3bvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101073)
- [`image\gpu\glVertex3d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101085)
- [`image\gpu\glVertex3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101099)
- [`image\gpu\glVertex3f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101111)
- [`image\gpu\glVertex3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101125)
- [`image\gpu\glVertex3hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101137)
- [`image\gpu\glVertex3hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101151)
- [`image\gpu\glVertex3i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101163)
- [`image\gpu\glVertex3iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101177)
- [`image\gpu\glVertex3s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101189)
- [`image\gpu\glVertex3sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101203)
- [`image\gpu\glVertex3xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101215)
- [`image\gpu\glVertex3xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101228)
- [`image\gpu\glVertex4bOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101240)
- [`image\gpu\glVertex4bvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101255)
- [`image\gpu\glVertex4d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101267)
- [`image\gpu\glVertex4dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101282)
- [`image\gpu\glVertex4f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101294)
- [`image\gpu\glVertex4fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101309)
- [`image\gpu\glVertex4hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101321)
- [`image\gpu\glVertex4hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101336)
- [`image\gpu\glVertex4i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101348)
- [`image\gpu\glVertex4iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101363)
- [`image\gpu\glVertex4s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101375)
- [`image\gpu\glVertex4sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101390)
- [`image\gpu\glVertex4xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101402)
- [`image\gpu\glVertex4xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101416)

<a id="family-vertices-directions"></a>
### Нормали и бинормали

**Аргументы**

Packed-формы `*P*ui` передают один `uint`, `*P*uiv` — его адрес; `type` задаёт упаковку.

| Параметры | Назначение и использование |
| --- | --- |
| `nx`, `ny`, `nz`, `bx`, `by`, `bz`, `v`, `coords` | Компоненты нормали/бинормали либо массив из трёх компонентов. |
| `stream`, `type` | Номер вершинного потока и представление компонентов. |

- [`image\gpu\glBinormal3bEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62410)
- [`image\gpu\glBinormal3bvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62424)
- [`image\gpu\glBinormal3dEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62436)
- [`image\gpu\glBinormal3dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62450)
- [`image\gpu\glBinormal3fEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62462)
- [`image\gpu\glBinormal3fvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62476)
- [`image\gpu\glBinormal3iEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62488)
- [`image\gpu\glBinormal3ivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62502)
- [`image\gpu\glBinormal3sEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62514)
- [`image\gpu\glBinormal3svEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62528)
- [`image\gpu\glNormal3b`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86382)
- [`image\gpu\glNormal3bv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86396)
- [`image\gpu\glNormal3d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86408)
- [`image\gpu\glNormal3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86422)
- [`image\gpu\glNormal3f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86434)
- [`image\gpu\glNormal3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86478)
- [`image\gpu\glNormal3hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86490)
- [`image\gpu\glNormal3hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86504)
- [`image\gpu\glNormal3i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86516)
- [`image\gpu\glNormal3iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86530)
- [`image\gpu\glNormal3s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86542)
- [`image\gpu\glNormal3sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86556)
- [`image\gpu\glNormal3xOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86568)
- [`image\gpu\glNormal3xvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86582)
- [`image\gpu\glNormalP3ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86607)
- [`image\gpu\glNormalP3uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86620)
- [`image\gpu\glNormalStream3bATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86690)
- [`image\gpu\glNormalStream3bvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86705)
- [`image\gpu\glNormalStream3dATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86718)
- [`image\gpu\glNormalStream3dvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86733)
- [`image\gpu\glNormalStream3fATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86746)
- [`image\gpu\glNormalStream3fvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86761)
- [`image\gpu\glNormalStream3iATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86774)
- [`image\gpu\glNormalStream3ivATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86789)
- [`image\gpu\glNormalStream3sATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86802)
- [`image\gpu\glNormalStream3svATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86817)

<a id="family-vertices-indices"></a>
### Индексы цвета

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c` | Индекс цвета текущей вершины. |
| `component`, `face`, `func`, `mask`, `mode`, `ref` | Выбираемые компоненты/сторона, функция сравнения индекса, маска и опорное значение. |

- [`image\gpu\glIndexFuncEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80181)
- [`image\gpu\glIndexMask`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80194)
- [`image\gpu\glIndexMaterialEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80206)
- [`image\gpu\glIndexd`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80263)
- [`image\gpu\glIndexdv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80275)
- [`image\gpu\glIndexf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80287)
- [`image\gpu\glIndexfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80299)
- [`image\gpu\glIndexi`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80311)
- [`image\gpu\glIndexiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80323)
- [`image\gpu\glIndexs`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80335)
- [`image\gpu\glIndexsv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80347)
- [`image\gpu\glIndexub`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80359)
- [`image\gpu\glIndexubv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80371)
- [`image\gpu\glIndexxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80383)
- [`image\gpu\glIndexxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80395)

<a id="family-vertices-primitive"></a>
### Границы и перезапуск примитивов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Значение индекса, разделяющее примитивы при primitive restart. |
| `flag`, `code` | Признак границы ребра или битовый код подсказки cull. |
| `minX`, `minY`, `minZ`, `minW`, `maxX`, `maxY`, `maxZ`, `maxW` | Нижние и верхние границы объёма примитива в однородных координатах. |

- [`image\gpu\glEdgeFlag`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69753)
- [`image\gpu\glEdgeFlagv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69818)
- [`image\gpu\glPrimitiveBoundingBoxARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88193)
- [`image\gpu\glPrimitiveBoundingBoxEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88212)
- [`image\gpu\glPrimitiveBoundingBoxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88231)
- [`image\gpu\glPrimitiveRestartIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88250)
- [`image\gpu\glPrimitiveRestartIndexNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88262)
- [`image\gpu\glPrimitiveRestartNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88274)
- [`image\gpu\glReplacementCodeubSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92285)
- [`image\gpu\glReplacementCodeubvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92297)
- [`image\gpu\glReplacementCodeuivSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92589)
- [`image\gpu\glReplacementCodeusSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92601)
- [`image\gpu\glReplacementCodeusvSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92613)

<a id="family-vertices-saved-state"></a>
### Сохранение и восстановление атрибутов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mask` | Маска групп состояния, сохраняемых в стеке. Pop восстанавливает последнюю запись без аргументов. |

- [`image\gpu\glClientAttribDefaultEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64012)
- [`image\gpu\glPopAttrib`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88070)
- [`image\gpu\glPopClientAttrib`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88081)
- [`image\gpu\glPushAttrib`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91181)
- [`image\gpu\glPushClientAttrib`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91193)
- [`image\gpu\glPushClientAttribDefaultEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91205)

<a id="family-vertices-immediate"></a>
### Вершины с цветом и текстурными координатами

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z` | Положение вершины. |
| `u`, `v` | Текстурные координаты. |
| `r`, `g`, `b`, `a`, `rgba` | Цвет отдельными компонентами либо упакованным RGBA. |

- [`image\gpu\sgl_v2f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8572)
- [`image\gpu\sgl_v2f_c1i`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8585)
- [`image\gpu\sgl_v2f_c3b`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8599)
- [`image\gpu\sgl_v2f_c3f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8615)
- [`image\gpu\sgl_v2f_c4b`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8631)
- [`image\gpu\sgl_v2f_c4f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8648)
- [`image\gpu\sgl_v2f_t2f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8665)
- [`image\gpu\sgl_v2f_t2f_c1i`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8680)
- [`image\gpu\sgl_v2f_t2f_c3b`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8696)
- [`image\gpu\sgl_v2f_t2f_c3f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8714)
- [`image\gpu\sgl_v2f_t2f_c4b`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8732)
- [`image\gpu\sgl_v2f_t2f_c4f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8751)
- [`image\gpu\sgl_v3f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8770)
- [`image\gpu\sgl_v3f_c1i`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8784)
- [`image\gpu\sgl_v3f_c3b`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8799)
- [`image\gpu\sgl_v3f_c3f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8816)
- [`image\gpu\sgl_v3f_c4b`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8833)
- [`image\gpu\sgl_v3f_c4f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8851)
- [`image\gpu\sgl_v3f_t2f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8869)
- [`image\gpu\sgl_v3f_t2f_c1i`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8885)
- [`image\gpu\sgl_v3f_t2f_c3b`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8902)
- [`image\gpu\sgl_v3f_t2f_c3f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8921)
- [`image\gpu\sgl_v3f_t2f_c4b`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8940)
- [`image\gpu\sgl_v3f_t2f_c4f`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8960)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
