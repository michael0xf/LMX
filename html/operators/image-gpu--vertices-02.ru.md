# Вершины и атрибуты — 2

Вершины и атрибуты — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L3117) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-vertices"></a>
## Вершины и атрибуты

Атрибуты связывают данные вершины с входами шейдера. Для массива задаются число компонентов, тип, шаг между вершинами и смещение; индексный буфер позволяет использовать одну вершину в нескольких примитивах.

<a id="family-vertices-layout"></a>
### Массивы и раскладка атрибутов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `pointer`, `ptr`, `buffer`, `offset`, `relativeoffset`, `stride`, `ptrstride`, `type`, `size`, `fsize`, `normalized` | Массив атрибутов или буфер со смещением; size — число компонентов, type — их тип. offset/relativeoffset/stride измеряются в байтах. normalized включает нормализацию целочисленных компонентов при преобразовании в float. |
| `index`, `attribindex`, `bindingindex` | Индекс атрибута, номер привязки vertex-buffer и объект vertex array. |
| `divisor` | Число экземпляров, после которого выбирается следующий элемент атрибута. Ноль означает смену для каждой вершины. |
| `count` | Выбор vertex array или массив объектов и его количество; first — первая изменяемая привязка. |

- [`image\gpu\glVertexAttribArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L81223)
- [`image\gpu\glVertexAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L81224)
- [`image\gpu\glVertexAttribDivisor`](../../docs/core_catalog/bindings/image.lm2#L81225)
- [`image\gpu\glVertexAttribDivisorANGLE`](../../docs/core_catalog/bindings/image.lm2#L81226)
- [`image\gpu\glVertexAttribDivisorARB`](../../docs/core_catalog/bindings/image.lm2#L81227)
- [`image\gpu\glVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L81228)
- [`image\gpu\glVertexAttribDivisorNV`](../../docs/core_catalog/bindings/image.lm2#L81229)
- [`image\gpu\glVertexAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L81230)
- [`image\gpu\glVertexAttribFormatNV`](../../docs/core_catalog/bindings/image.lm2#L81231)
- [`image\gpu\glVertexAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L81272)
- [`image\gpu\glVertexAttribIFormatNV`](../../docs/core_catalog/bindings/image.lm2#L81273)
- [`image\gpu\glVertexAttribIPointer`](../../docs/core_catalog/bindings/image.lm2#L81274)
- [`image\gpu\glVertexAttribIPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L81275)
- [`image\gpu\glVertexAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L81310)
- [`image\gpu\glVertexAttribLFormatNV`](../../docs/core_catalog/bindings/image.lm2#L81311)
- [`image\gpu\glVertexAttribLPointer`](../../docs/core_catalog/bindings/image.lm2#L81312)
- [`image\gpu\glVertexAttribLPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L81313)
- [`image\gpu\glVertexAttribPointer`](../../docs/core_catalog/bindings/image.lm2#L81323)
- [`image\gpu\glVertexAttribPointerARB`](../../docs/core_catalog/bindings/image.lm2#L81324)
- [`image\gpu\glVertexAttribPointerNV`](../../docs/core_catalog/bindings/image.lm2#L81325)
- [`image\gpu\glVertexBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L81343)
- [`image\gpu\glVertexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L81347)
- [`image\gpu\glVertexPointer`](../../docs/core_catalog/bindings/image.lm2#L81354)
- [`image\gpu\glVertexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L81355)
- [`image\gpu\glVertexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L81356)
- [`image\gpu\glVertexPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L81357)
- [`image\gpu\glVertexWeightPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L81390)
- [`image\gpu\glWeightPointerARB`](../../docs/core_catalog/bindings/image.lm2#L81417)

<a id="family-vertices-integer"></a>
### Целочисленные атрибуты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс атрибута вершины. |
| `x`, `y`, `z`, `w`, `v` | Значение атрибута отдельными компонентами или массивом. Тип и число компонентов определяются именем метода. |

- [`image\gpu\glVertexAttribI1i`](../../docs/core_catalog/bindings/image.lm2#L81232)
- [`image\gpu\glVertexAttribI1iEXT`](../../docs/core_catalog/bindings/image.lm2#L81233)
- [`image\gpu\glVertexAttribI1iv`](../../docs/core_catalog/bindings/image.lm2#L81234)
- [`image\gpu\glVertexAttribI1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L81235)
- [`image\gpu\glVertexAttribI1ui`](../../docs/core_catalog/bindings/image.lm2#L81236)
- [`image\gpu\glVertexAttribI1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L81237)
- [`image\gpu\glVertexAttribI1uiv`](../../docs/core_catalog/bindings/image.lm2#L81238)
- [`image\gpu\glVertexAttribI1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L81239)
- [`image\gpu\glVertexAttribI2i`](../../docs/core_catalog/bindings/image.lm2#L81240)
- [`image\gpu\glVertexAttribI2iEXT`](../../docs/core_catalog/bindings/image.lm2#L81241)
- [`image\gpu\glVertexAttribI2iv`](../../docs/core_catalog/bindings/image.lm2#L81242)
- [`image\gpu\glVertexAttribI2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L81243)
- [`image\gpu\glVertexAttribI2ui`](../../docs/core_catalog/bindings/image.lm2#L81244)
- [`image\gpu\glVertexAttribI2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L81245)
- [`image\gpu\glVertexAttribI2uiv`](../../docs/core_catalog/bindings/image.lm2#L81246)
- [`image\gpu\glVertexAttribI2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L81247)
- [`image\gpu\glVertexAttribI3i`](../../docs/core_catalog/bindings/image.lm2#L81248)
- [`image\gpu\glVertexAttribI3iEXT`](../../docs/core_catalog/bindings/image.lm2#L81249)
- [`image\gpu\glVertexAttribI3iv`](../../docs/core_catalog/bindings/image.lm2#L81250)
- [`image\gpu\glVertexAttribI3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L81251)
- [`image\gpu\glVertexAttribI3ui`](../../docs/core_catalog/bindings/image.lm2#L81252)
- [`image\gpu\glVertexAttribI3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L81253)
- [`image\gpu\glVertexAttribI3uiv`](../../docs/core_catalog/bindings/image.lm2#L81254)
- [`image\gpu\glVertexAttribI3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L81255)
- [`image\gpu\glVertexAttribI4bv`](../../docs/core_catalog/bindings/image.lm2#L81256)
- [`image\gpu\glVertexAttribI4bvEXT`](../../docs/core_catalog/bindings/image.lm2#L81257)
- [`image\gpu\glVertexAttribI4i`](../../docs/core_catalog/bindings/image.lm2#L81258)
- [`image\gpu\glVertexAttribI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L81259)
- [`image\gpu\glVertexAttribI4iv`](../../docs/core_catalog/bindings/image.lm2#L81260)
- [`image\gpu\glVertexAttribI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L81261)
- [`image\gpu\glVertexAttribI4sv`](../../docs/core_catalog/bindings/image.lm2#L81262)
- [`image\gpu\glVertexAttribI4svEXT`](../../docs/core_catalog/bindings/image.lm2#L81263)
- [`image\gpu\glVertexAttribI4ubv`](../../docs/core_catalog/bindings/image.lm2#L81264)
- [`image\gpu\glVertexAttribI4ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L81265)
- [`image\gpu\glVertexAttribI4ui`](../../docs/core_catalog/bindings/image.lm2#L81266)
- [`image\gpu\glVertexAttribI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L81267)
- [`image\gpu\glVertexAttribI4uiv`](../../docs/core_catalog/bindings/image.lm2#L81268)
- [`image\gpu\glVertexAttribI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L81269)
- [`image\gpu\glVertexAttribI4usv`](../../docs/core_catalog/bindings/image.lm2#L81270)
- [`image\gpu\glVertexAttribI4usvEXT`](../../docs/core_catalog/bindings/image.lm2#L81271)

<a id="family-vertices-long"></a>
### 64-битные атрибуты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс атрибута вершины. |
| `x`, `y`, `z`, `w`, `v` | Значение атрибута отдельными компонентами или массивом. Тип и число компонентов определяются именем метода. |

- [`image\gpu\glVertexAttribL1d`](../../docs/core_catalog/bindings/image.lm2#L81276)
- [`image\gpu\glVertexAttribL1dEXT`](../../docs/core_catalog/bindings/image.lm2#L81277)
- [`image\gpu\glVertexAttribL1dv`](../../docs/core_catalog/bindings/image.lm2#L81278)
- [`image\gpu\glVertexAttribL1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L81279)
- [`image\gpu\glVertexAttribL1i64NV`](../../docs/core_catalog/bindings/image.lm2#L81280)
- [`image\gpu\glVertexAttribL1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L81281)
- [`image\gpu\glVertexAttribL1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L81282)
- [`image\gpu\glVertexAttribL1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L81283)
- [`image\gpu\glVertexAttribL1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L81284)
- [`image\gpu\glVertexAttribL1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L81285)
- [`image\gpu\glVertexAttribL2d`](../../docs/core_catalog/bindings/image.lm2#L81286)
- [`image\gpu\glVertexAttribL2dEXT`](../../docs/core_catalog/bindings/image.lm2#L81287)
- [`image\gpu\glVertexAttribL2dv`](../../docs/core_catalog/bindings/image.lm2#L81288)
- [`image\gpu\glVertexAttribL2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L81289)
- [`image\gpu\glVertexAttribL2i64NV`](../../docs/core_catalog/bindings/image.lm2#L81290)
- [`image\gpu\glVertexAttribL2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L81291)
- [`image\gpu\glVertexAttribL2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L81292)
- [`image\gpu\glVertexAttribL2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L81293)
- [`image\gpu\glVertexAttribL3d`](../../docs/core_catalog/bindings/image.lm2#L81294)
- [`image\gpu\glVertexAttribL3dEXT`](../../docs/core_catalog/bindings/image.lm2#L81295)
- [`image\gpu\glVertexAttribL3dv`](../../docs/core_catalog/bindings/image.lm2#L81296)
- [`image\gpu\glVertexAttribL3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L81297)
- [`image\gpu\glVertexAttribL3i64NV`](../../docs/core_catalog/bindings/image.lm2#L81298)
- [`image\gpu\glVertexAttribL3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L81299)
- [`image\gpu\glVertexAttribL3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L81300)
- [`image\gpu\glVertexAttribL3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L81301)
- [`image\gpu\glVertexAttribL4d`](../../docs/core_catalog/bindings/image.lm2#L81302)
- [`image\gpu\glVertexAttribL4dEXT`](../../docs/core_catalog/bindings/image.lm2#L81303)
- [`image\gpu\glVertexAttribL4dv`](../../docs/core_catalog/bindings/image.lm2#L81304)
- [`image\gpu\glVertexAttribL4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L81305)
- [`image\gpu\glVertexAttribL4i64NV`](../../docs/core_catalog/bindings/image.lm2#L81306)
- [`image\gpu\glVertexAttribL4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L81307)
- [`image\gpu\glVertexAttribL4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L81308)
- [`image\gpu\glVertexAttribL4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L81309)

<a id="family-vertices-attributes"></a>
### Значения атрибутов вершины

**Аргументы**

Packed-формы `*P*ui` передают один `uint`, `*P*uiv` — его адрес; `type` задаёт упаковку.

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс атрибута вершины. |
| `x`, `y`, `z`, `w`, `v`, `value` | Компоненты атрибута либо массив компонентов. Число компонентов задано именем метода. |
| `n`, `count`, `type`, `normalized` | Количество последовательных атрибутов, тип компонента и его нормализация при преобразовании. |
| `pname`, `param` | Селектор и выходное значение свойства атрибута. |

- [`image\gpu\glVertexAttrib1dv`](../../docs/core_catalog/bindings/image.lm2#L81120)
- [`image\gpu\glVertexAttrib1dvARB`](../../docs/core_catalog/bindings/image.lm2#L81121)
- [`image\gpu\glVertexAttrib1dvNV`](../../docs/core_catalog/bindings/image.lm2#L81122)
- [`image\gpu\glVertexAttrib1f`](../../docs/core_catalog/bindings/image.lm2#L81123)
- [`image\gpu\glVertexAttrib1fARB`](../../docs/core_catalog/bindings/image.lm2#L81124)
- [`image\gpu\glVertexAttrib1fNV`](../../docs/core_catalog/bindings/image.lm2#L81125)
- [`image\gpu\glVertexAttrib1fv`](../../docs/core_catalog/bindings/image.lm2#L81126)
- [`image\gpu\glVertexAttrib1fvARB`](../../docs/core_catalog/bindings/image.lm2#L81127)
- [`image\gpu\glVertexAttrib1fvNV`](../../docs/core_catalog/bindings/image.lm2#L81128)
- [`image\gpu\glVertexAttrib1hNV`](../../docs/core_catalog/bindings/image.lm2#L81129)
- [`image\gpu\glVertexAttrib1hvNV`](../../docs/core_catalog/bindings/image.lm2#L81130)
- [`image\gpu\glVertexAttrib1s`](../../docs/core_catalog/bindings/image.lm2#L81131)
- [`image\gpu\glVertexAttrib1sARB`](../../docs/core_catalog/bindings/image.lm2#L81132)
- [`image\gpu\glVertexAttrib1sNV`](../../docs/core_catalog/bindings/image.lm2#L81133)
- [`image\gpu\glVertexAttrib1sv`](../../docs/core_catalog/bindings/image.lm2#L81134)
- [`image\gpu\glVertexAttrib1svARB`](../../docs/core_catalog/bindings/image.lm2#L81135)
- [`image\gpu\glVertexAttrib1svNV`](../../docs/core_catalog/bindings/image.lm2#L81136)
- [`image\gpu\glVertexAttrib2d`](../../docs/core_catalog/bindings/image.lm2#L81137)
- [`image\gpu\glVertexAttrib2dARB`](../../docs/core_catalog/bindings/image.lm2#L81138)
- [`image\gpu\glVertexAttrib2dNV`](../../docs/core_catalog/bindings/image.lm2#L81139)
- [`image\gpu\glVertexAttrib2dv`](../../docs/core_catalog/bindings/image.lm2#L81140)
- [`image\gpu\glVertexAttrib2dvARB`](../../docs/core_catalog/bindings/image.lm2#L81141)
- [`image\gpu\glVertexAttrib2dvNV`](../../docs/core_catalog/bindings/image.lm2#L81142)
- [`image\gpu\glVertexAttrib2f`](../../docs/core_catalog/bindings/image.lm2#L81143)
- [`image\gpu\glVertexAttrib2fARB`](../../docs/core_catalog/bindings/image.lm2#L81144)
- [`image\gpu\glVertexAttrib2fNV`](../../docs/core_catalog/bindings/image.lm2#L81145)
- [`image\gpu\glVertexAttrib2fv`](../../docs/core_catalog/bindings/image.lm2#L81146)
- [`image\gpu\glVertexAttrib2fvARB`](../../docs/core_catalog/bindings/image.lm2#L81147)
- [`image\gpu\glVertexAttrib2fvNV`](../../docs/core_catalog/bindings/image.lm2#L81148)
- [`image\gpu\glVertexAttrib2hNV`](../../docs/core_catalog/bindings/image.lm2#L81149)
- [`image\gpu\glVertexAttrib2hvNV`](../../docs/core_catalog/bindings/image.lm2#L81150)
- [`image\gpu\glVertexAttrib2s`](../../docs/core_catalog/bindings/image.lm2#L81151)
- [`image\gpu\glVertexAttrib2sARB`](../../docs/core_catalog/bindings/image.lm2#L81152)
- [`image\gpu\glVertexAttrib2sNV`](../../docs/core_catalog/bindings/image.lm2#L81153)
- [`image\gpu\glVertexAttrib2sv`](../../docs/core_catalog/bindings/image.lm2#L81154)
- [`image\gpu\glVertexAttrib2svARB`](../../docs/core_catalog/bindings/image.lm2#L81155)
- [`image\gpu\glVertexAttrib2svNV`](../../docs/core_catalog/bindings/image.lm2#L81156)
- [`image\gpu\glVertexAttrib3d`](../../docs/core_catalog/bindings/image.lm2#L81157)
- [`image\gpu\glVertexAttrib3dARB`](../../docs/core_catalog/bindings/image.lm2#L81158)
- [`image\gpu\glVertexAttrib3dNV`](../../docs/core_catalog/bindings/image.lm2#L81159)
- [`image\gpu\glVertexAttrib3dv`](../../docs/core_catalog/bindings/image.lm2#L81160)
- [`image\gpu\glVertexAttrib3dvARB`](../../docs/core_catalog/bindings/image.lm2#L81161)
- [`image\gpu\glVertexAttrib3dvNV`](../../docs/core_catalog/bindings/image.lm2#L81162)
- [`image\gpu\glVertexAttrib3f`](../../docs/core_catalog/bindings/image.lm2#L81163)
- [`image\gpu\glVertexAttrib3fARB`](../../docs/core_catalog/bindings/image.lm2#L81164)
- [`image\gpu\glVertexAttrib3fNV`](../../docs/core_catalog/bindings/image.lm2#L81165)
- [`image\gpu\glVertexAttrib3fv`](../../docs/core_catalog/bindings/image.lm2#L81166)
- [`image\gpu\glVertexAttrib3fvARB`](../../docs/core_catalog/bindings/image.lm2#L81167)
- [`image\gpu\glVertexAttrib3fvNV`](../../docs/core_catalog/bindings/image.lm2#L81168)
- [`image\gpu\glVertexAttrib3hNV`](../../docs/core_catalog/bindings/image.lm2#L81169)
- [`image\gpu\glVertexAttrib3hvNV`](../../docs/core_catalog/bindings/image.lm2#L81170)
- [`image\gpu\glVertexAttrib3s`](../../docs/core_catalog/bindings/image.lm2#L81171)
- [`image\gpu\glVertexAttrib3sARB`](../../docs/core_catalog/bindings/image.lm2#L81172)
- [`image\gpu\glVertexAttrib3sNV`](../../docs/core_catalog/bindings/image.lm2#L81173)
- [`image\gpu\glVertexAttrib3sv`](../../docs/core_catalog/bindings/image.lm2#L81174)
- [`image\gpu\glVertexAttrib3svARB`](../../docs/core_catalog/bindings/image.lm2#L81175)
- [`image\gpu\glVertexAttrib3svNV`](../../docs/core_catalog/bindings/image.lm2#L81176)
- [`image\gpu\glVertexAttrib4Nbv`](../../docs/core_catalog/bindings/image.lm2#L81177)
- [`image\gpu\glVertexAttrib4NbvARB`](../../docs/core_catalog/bindings/image.lm2#L81178)
- [`image\gpu\glVertexAttrib4Niv`](../../docs/core_catalog/bindings/image.lm2#L81179)
- [`image\gpu\glVertexAttrib4NivARB`](../../docs/core_catalog/bindings/image.lm2#L81180)
- [`image\gpu\glVertexAttrib4Nsv`](../../docs/core_catalog/bindings/image.lm2#L81181)
- [`image\gpu\glVertexAttrib4NsvARB`](../../docs/core_catalog/bindings/image.lm2#L81182)
- [`image\gpu\glVertexAttrib4Nub`](../../docs/core_catalog/bindings/image.lm2#L81183)
- [`image\gpu\glVertexAttrib4NubARB`](../../docs/core_catalog/bindings/image.lm2#L81184)
- [`image\gpu\glVertexAttrib4Nubv`](../../docs/core_catalog/bindings/image.lm2#L81185)
- [`image\gpu\glVertexAttrib4NubvARB`](../../docs/core_catalog/bindings/image.lm2#L81186)
- [`image\gpu\glVertexAttrib4Nuiv`](../../docs/core_catalog/bindings/image.lm2#L81187)
- [`image\gpu\glVertexAttrib4NuivARB`](../../docs/core_catalog/bindings/image.lm2#L81188)
- [`image\gpu\glVertexAttrib4Nusv`](../../docs/core_catalog/bindings/image.lm2#L81189)
- [`image\gpu\glVertexAttrib4NusvARB`](../../docs/core_catalog/bindings/image.lm2#L81190)
- [`image\gpu\glVertexAttrib4bv`](../../docs/core_catalog/bindings/image.lm2#L81191)
- [`image\gpu\glVertexAttrib4bvARB`](../../docs/core_catalog/bindings/image.lm2#L81192)
- [`image\gpu\glVertexAttrib4d`](../../docs/core_catalog/bindings/image.lm2#L81193)
- [`image\gpu\glVertexAttrib4dARB`](../../docs/core_catalog/bindings/image.lm2#L81194)
- [`image\gpu\glVertexAttrib4dNV`](../../docs/core_catalog/bindings/image.lm2#L81195)
- [`image\gpu\glVertexAttrib4dv`](../../docs/core_catalog/bindings/image.lm2#L81196)
- [`image\gpu\glVertexAttrib4dvARB`](../../docs/core_catalog/bindings/image.lm2#L81197)
- [`image\gpu\glVertexAttrib4dvNV`](../../docs/core_catalog/bindings/image.lm2#L81198)
- [`image\gpu\glVertexAttrib4f`](../../docs/core_catalog/bindings/image.lm2#L81199)
- [`image\gpu\glVertexAttrib4fARB`](../../docs/core_catalog/bindings/image.lm2#L81200)
- [`image\gpu\glVertexAttrib4fNV`](../../docs/core_catalog/bindings/image.lm2#L81201)
- [`image\gpu\glVertexAttrib4fv`](../../docs/core_catalog/bindings/image.lm2#L81202)
- [`image\gpu\glVertexAttrib4fvARB`](../../docs/core_catalog/bindings/image.lm2#L81203)
- [`image\gpu\glVertexAttrib4fvNV`](../../docs/core_catalog/bindings/image.lm2#L81204)
- [`image\gpu\glVertexAttrib4hNV`](../../docs/core_catalog/bindings/image.lm2#L81205)
- [`image\gpu\glVertexAttrib4hvNV`](../../docs/core_catalog/bindings/image.lm2#L81206)
- [`image\gpu\glVertexAttrib4iv`](../../docs/core_catalog/bindings/image.lm2#L81207)
- [`image\gpu\glVertexAttrib4ivARB`](../../docs/core_catalog/bindings/image.lm2#L81208)
- [`image\gpu\glVertexAttrib4s`](../../docs/core_catalog/bindings/image.lm2#L81209)
- [`image\gpu\glVertexAttrib4sARB`](../../docs/core_catalog/bindings/image.lm2#L81210)
- [`image\gpu\glVertexAttrib4sNV`](../../docs/core_catalog/bindings/image.lm2#L81211)
- [`image\gpu\glVertexAttrib4sv`](../../docs/core_catalog/bindings/image.lm2#L81212)
- [`image\gpu\glVertexAttrib4svARB`](../../docs/core_catalog/bindings/image.lm2#L81213)
- [`image\gpu\glVertexAttrib4svNV`](../../docs/core_catalog/bindings/image.lm2#L81214)
- [`image\gpu\glVertexAttrib4ubNV`](../../docs/core_catalog/bindings/image.lm2#L81215)
- [`image\gpu\glVertexAttrib4ubv`](../../docs/core_catalog/bindings/image.lm2#L81216)
- [`image\gpu\glVertexAttrib4ubvARB`](../../docs/core_catalog/bindings/image.lm2#L81217)
- [`image\gpu\glVertexAttrib4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L81218)
- [`image\gpu\glVertexAttrib4uiv`](../../docs/core_catalog/bindings/image.lm2#L81219)
- [`image\gpu\glVertexAttrib4uivARB`](../../docs/core_catalog/bindings/image.lm2#L81220)
- [`image\gpu\glVertexAttrib4usv`](../../docs/core_catalog/bindings/image.lm2#L81221)
- [`image\gpu\glVertexAttrib4usvARB`](../../docs/core_catalog/bindings/image.lm2#L81222)
- [`image\gpu\glVertexAttribP1ui`](../../docs/core_catalog/bindings/image.lm2#L81314)
- [`image\gpu\glVertexAttribP1uiv`](../../docs/core_catalog/bindings/image.lm2#L81315)
- [`image\gpu\glVertexAttribP2ui`](../../docs/core_catalog/bindings/image.lm2#L81316)
- [`image\gpu\glVertexAttribP2uiv`](../../docs/core_catalog/bindings/image.lm2#L81317)
- [`image\gpu\glVertexAttribP3ui`](../../docs/core_catalog/bindings/image.lm2#L81318)
- [`image\gpu\glVertexAttribP3uiv`](../../docs/core_catalog/bindings/image.lm2#L81319)
- [`image\gpu\glVertexAttribP4ui`](../../docs/core_catalog/bindings/image.lm2#L81320)
- [`image\gpu\glVertexAttribP4uiv`](../../docs/core_catalog/bindings/image.lm2#L81321)
- [`image\gpu\glVertexAttribParameteriAMD`](../../docs/core_catalog/bindings/image.lm2#L81322)
- [`image\gpu\glVertexAttribs1dvNV`](../../docs/core_catalog/bindings/image.lm2#L81326)
- [`image\gpu\glVertexAttribs1fvNV`](../../docs/core_catalog/bindings/image.lm2#L81327)
- [`image\gpu\glVertexAttribs1hvNV`](../../docs/core_catalog/bindings/image.lm2#L81328)
- [`image\gpu\glVertexAttribs1svNV`](../../docs/core_catalog/bindings/image.lm2#L81329)
- [`image\gpu\glVertexAttribs2dvNV`](../../docs/core_catalog/bindings/image.lm2#L81330)
- [`image\gpu\glVertexAttribs2fvNV`](../../docs/core_catalog/bindings/image.lm2#L81331)
- [`image\gpu\glVertexAttribs2hvNV`](../../docs/core_catalog/bindings/image.lm2#L81332)
- [`image\gpu\glVertexAttribs2svNV`](../../docs/core_catalog/bindings/image.lm2#L81333)
- [`image\gpu\glVertexAttribs3dvNV`](../../docs/core_catalog/bindings/image.lm2#L81334)
- [`image\gpu\glVertexAttribs3fvNV`](../../docs/core_catalog/bindings/image.lm2#L81335)
- [`image\gpu\glVertexAttribs3hvNV`](../../docs/core_catalog/bindings/image.lm2#L81336)
- [`image\gpu\glVertexAttribs3svNV`](../../docs/core_catalog/bindings/image.lm2#L81337)
- [`image\gpu\glVertexAttribs4dvNV`](../../docs/core_catalog/bindings/image.lm2#L81338)
- [`image\gpu\glVertexAttribs4fvNV`](../../docs/core_catalog/bindings/image.lm2#L81339)
- [`image\gpu\glVertexAttribs4hvNV`](../../docs/core_catalog/bindings/image.lm2#L81340)
- [`image\gpu\glVertexAttribs4svNV`](../../docs/core_catalog/bindings/image.lm2#L81341)
- [`image\gpu\glVertexAttribs4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L81342)

<a id="family-vertices-vertex"></a>
### Координаты вершин

**Аргументы**

Packed-формы `*P*ui` передают один `uint`, `*P*uiv` — его адрес; `type` задаёт упаковку.

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w`, `coords` | Координаты вершины отдельными компонентами или массивом; w — однородная координата. |
| `stream` | Номер вершинного потока расширения. |
| `count`, `type`, `pname`, `param`, `value`, `weight` | Вид примитива, число/тип значений и параметры смешивания вершин; weight задаёт вес. |

- [`image\gpu\glVertexBlendARB`](../../docs/core_catalog/bindings/image.lm2#L81344)
- [`image\gpu\glVertexBlendEnvfATI`](../../docs/core_catalog/bindings/image.lm2#L81345)
- [`image\gpu\glVertexBlendEnviATI`](../../docs/core_catalog/bindings/image.lm2#L81346)
- [`image\gpu\glVertexP2ui`](../../docs/core_catalog/bindings/image.lm2#L81348)
- [`image\gpu\glVertexP2uiv`](../../docs/core_catalog/bindings/image.lm2#L81349)
- [`image\gpu\glVertexP3ui`](../../docs/core_catalog/bindings/image.lm2#L81350)
- [`image\gpu\glVertexP3uiv`](../../docs/core_catalog/bindings/image.lm2#L81351)
- [`image\gpu\glVertexP4ui`](../../docs/core_catalog/bindings/image.lm2#L81352)
- [`image\gpu\glVertexP4uiv`](../../docs/core_catalog/bindings/image.lm2#L81353)
- [`image\gpu\glVertexStream1dATI`](../../docs/core_catalog/bindings/image.lm2#L81358)
- [`image\gpu\glVertexStream1dvATI`](../../docs/core_catalog/bindings/image.lm2#L81359)
- [`image\gpu\glVertexStream1fATI`](../../docs/core_catalog/bindings/image.lm2#L81360)
- [`image\gpu\glVertexStream1fvATI`](../../docs/core_catalog/bindings/image.lm2#L81361)
- [`image\gpu\glVertexStream1iATI`](../../docs/core_catalog/bindings/image.lm2#L81362)
- [`image\gpu\glVertexStream1ivATI`](../../docs/core_catalog/bindings/image.lm2#L81363)
- [`image\gpu\glVertexStream1sATI`](../../docs/core_catalog/bindings/image.lm2#L81364)
- [`image\gpu\glVertexStream1svATI`](../../docs/core_catalog/bindings/image.lm2#L81365)
- [`image\gpu\glVertexStream2dATI`](../../docs/core_catalog/bindings/image.lm2#L81366)
- [`image\gpu\glVertexStream2dvATI`](../../docs/core_catalog/bindings/image.lm2#L81367)
- [`image\gpu\glVertexStream2fATI`](../../docs/core_catalog/bindings/image.lm2#L81368)
- [`image\gpu\glVertexStream2fvATI`](../../docs/core_catalog/bindings/image.lm2#L81369)
- [`image\gpu\glVertexStream2iATI`](../../docs/core_catalog/bindings/image.lm2#L81370)
- [`image\gpu\glVertexStream2ivATI`](../../docs/core_catalog/bindings/image.lm2#L81371)
- [`image\gpu\glVertexStream2sATI`](../../docs/core_catalog/bindings/image.lm2#L81372)
- [`image\gpu\glVertexStream2svATI`](../../docs/core_catalog/bindings/image.lm2#L81373)
- [`image\gpu\glVertexStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L81374)
- [`image\gpu\glVertexStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L81375)
- [`image\gpu\glVertexStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L81376)
- [`image\gpu\glVertexStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L81377)
- [`image\gpu\glVertexStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L81378)
- [`image\gpu\glVertexStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L81379)
- [`image\gpu\glVertexStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L81380)
- [`image\gpu\glVertexStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L81381)
- [`image\gpu\glVertexStream4dATI`](../../docs/core_catalog/bindings/image.lm2#L81382)
- [`image\gpu\glVertexStream4dvATI`](../../docs/core_catalog/bindings/image.lm2#L81383)
- [`image\gpu\glVertexStream4fATI`](../../docs/core_catalog/bindings/image.lm2#L81384)
- [`image\gpu\glVertexStream4fvATI`](../../docs/core_catalog/bindings/image.lm2#L81385)
- [`image\gpu\glVertexStream4iATI`](../../docs/core_catalog/bindings/image.lm2#L81386)
- [`image\gpu\glVertexStream4ivATI`](../../docs/core_catalog/bindings/image.lm2#L81387)
- [`image\gpu\glVertexStream4sATI`](../../docs/core_catalog/bindings/image.lm2#L81388)
- [`image\gpu\glVertexStream4svATI`](../../docs/core_catalog/bindings/image.lm2#L81389)
- [`image\gpu\glVertexWeightfEXT`](../../docs/core_catalog/bindings/image.lm2#L81391)
- [`image\gpu\glVertexWeightfvEXT`](../../docs/core_catalog/bindings/image.lm2#L81392)
- [`image\gpu\glVertexWeighthNV`](../../docs/core_catalog/bindings/image.lm2#L81393)
- [`image\gpu\glVertexWeighthvNV`](../../docs/core_catalog/bindings/image.lm2#L81394)

<a id="family-vertices-weights"></a>
### Весовые коэффициенты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `weights`, `size` | Массив весов смешивания и число его элементов. |

- [`image\gpu\glWeightbvARB`](../../docs/core_catalog/bindings/image.lm2#L81418)
- [`image\gpu\glWeightdvARB`](../../docs/core_catalog/bindings/image.lm2#L81419)
- [`image\gpu\glWeightfvARB`](../../docs/core_catalog/bindings/image.lm2#L81420)
- [`image\gpu\glWeightivARB`](../../docs/core_catalog/bindings/image.lm2#L81421)
- [`image\gpu\glWeightsvARB`](../../docs/core_catalog/bindings/image.lm2#L81422)
- [`image\gpu\glWeightubvARB`](../../docs/core_catalog/bindings/image.lm2#L81423)
- [`image\gpu\glWeightuivARB`](../../docs/core_catalog/bindings/image.lm2#L81424)
- [`image\gpu\glWeightusvARB`](../../docs/core_catalog/bindings/image.lm2#L81425)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
