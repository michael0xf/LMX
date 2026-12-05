# Вершины и атрибуты — 2

Вершины и атрибуты — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2834) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\glVertexAttribArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L13518)
- [`image\gpu\glVertexAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L29214)
- [`image\gpu\glVertexAttribDivisor`](../../docs/core_catalog/bindings/image.lm2#L30108)
- [`image\gpu\glVertexAttribDivisorANGLE`](../../docs/core_catalog/bindings/image.lm2#L30113)
- [`image\gpu\glVertexAttribDivisorARB`](../../docs/core_catalog/bindings/image.lm2#L30118)
- [`image\gpu\glVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L30123)
- [`image\gpu\glVertexAttribDivisorNV`](../../docs/core_catalog/bindings/image.lm2#L30128)
- [`image\gpu\glVertexAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L13533)
- [`image\gpu\glVertexAttribFormatNV`](../../docs/core_catalog/bindings/image.lm2#L13480)
- [`image\gpu\glVertexAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L13547)
- [`image\gpu\glVertexAttribIFormatNV`](../../docs/core_catalog/bindings/image.lm2#L12478)
- [`image\gpu\glVertexAttribIPointer`](../../docs/core_catalog/bindings/image.lm2#L13087)
- [`image\gpu\glVertexAttribIPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L13092)
- [`image\gpu\glVertexAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L13552)
- [`image\gpu\glVertexAttribLFormatNV`](../../docs/core_catalog/bindings/image.lm2#L12483)
- [`image\gpu\glVertexAttribLPointer`](../../docs/core_catalog/bindings/image.lm2#L13097)
- [`image\gpu\glVertexAttribLPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L13102)
- [`image\gpu\glVertexAttribPointer`](../../docs/core_catalog/bindings/image.lm2#L13496)
- [`image\gpu\glVertexAttribPointerARB`](../../docs/core_catalog/bindings/image.lm2#L13501)
- [`image\gpu\glVertexAttribPointerNV`](../../docs/core_catalog/bindings/image.lm2#L13073)
- [`image\gpu\glVertexBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L29255)
- [`image\gpu\glVertexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L5588)
- [`image\gpu\glVertexPointer`](../../docs/core_catalog/bindings/image.lm2#L5670)
- [`image\gpu\glVertexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L5613)
- [`image\gpu\glVertexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L5700)
- [`image\gpu\glVertexPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L5759)
- [`image\gpu\glVertexWeightPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L5642)
- [`image\gpu\glWeightPointerARB`](../../docs/core_catalog/bindings/image.lm2#L5647)

<a id="family-vertices-integer"></a>
### Целочисленные атрибуты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс атрибута вершины. |
| `x`, `y`, `z`, `w`, `v` | Значение атрибута отдельными компонентами или массивом. Тип и число компонентов определяются именем метода. |

- [`image\gpu\glVertexAttribI1i`](../../docs/core_catalog/bindings/image.lm2#L8759)
- [`image\gpu\glVertexAttribI1iEXT`](../../docs/core_catalog/bindings/image.lm2#L8764)
- [`image\gpu\glVertexAttribI1iv`](../../docs/core_catalog/bindings/image.lm2#L15574)
- [`image\gpu\glVertexAttribI1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L15579)
- [`image\gpu\glVertexAttribI1ui`](../../docs/core_catalog/bindings/image.lm2#L30185)
- [`image\gpu\glVertexAttribI1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L30190)
- [`image\gpu\glVertexAttribI1uiv`](../../docs/core_catalog/bindings/image.lm2#L15584)
- [`image\gpu\glVertexAttribI1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L15589)
- [`image\gpu\glVertexAttribI2i`](../../docs/core_catalog/bindings/image.lm2#L9175)
- [`image\gpu\glVertexAttribI2iEXT`](../../docs/core_catalog/bindings/image.lm2#L9180)
- [`image\gpu\glVertexAttribI2iv`](../../docs/core_catalog/bindings/image.lm2#L15594)
- [`image\gpu\glVertexAttribI2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L15599)
- [`image\gpu\glVertexAttribI2ui`](../../docs/core_catalog/bindings/image.lm2#L30202)
- [`image\gpu\glVertexAttribI2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L30207)
- [`image\gpu\glVertexAttribI2uiv`](../../docs/core_catalog/bindings/image.lm2#L15604)
- [`image\gpu\glVertexAttribI2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L15609)
- [`image\gpu\glVertexAttribI3i`](../../docs/core_catalog/bindings/image.lm2#L9286)
- [`image\gpu\glVertexAttribI3iEXT`](../../docs/core_catalog/bindings/image.lm2#L9291)
- [`image\gpu\glVertexAttribI3iv`](../../docs/core_catalog/bindings/image.lm2#L15614)
- [`image\gpu\glVertexAttribI3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L15619)
- [`image\gpu\glVertexAttribI3ui`](../../docs/core_catalog/bindings/image.lm2#L30220)
- [`image\gpu\glVertexAttribI3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L30225)
- [`image\gpu\glVertexAttribI3uiv`](../../docs/core_catalog/bindings/image.lm2#L15624)
- [`image\gpu\glVertexAttribI3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L15629)
- [`image\gpu\glVertexAttribI4bv`](../../docs/core_catalog/bindings/image.lm2#L15634)
- [`image\gpu\glVertexAttribI4bvEXT`](../../docs/core_catalog/bindings/image.lm2#L15639)
- [`image\gpu\glVertexAttribI4i`](../../docs/core_catalog/bindings/image.lm2#L9454)
- [`image\gpu\glVertexAttribI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L9459)
- [`image\gpu\glVertexAttribI4iv`](../../docs/core_catalog/bindings/image.lm2#L15644)
- [`image\gpu\glVertexAttribI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L15649)
- [`image\gpu\glVertexAttribI4sv`](../../docs/core_catalog/bindings/image.lm2#L15654)
- [`image\gpu\glVertexAttribI4svEXT`](../../docs/core_catalog/bindings/image.lm2#L15659)
- [`image\gpu\glVertexAttribI4ubv`](../../docs/core_catalog/bindings/image.lm2#L15664)
- [`image\gpu\glVertexAttribI4ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L15669)
- [`image\gpu\glVertexAttribI4ui`](../../docs/core_catalog/bindings/image.lm2#L30239)
- [`image\gpu\glVertexAttribI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L30244)
- [`image\gpu\glVertexAttribI4uiv`](../../docs/core_catalog/bindings/image.lm2#L15674)
- [`image\gpu\glVertexAttribI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L15679)
- [`image\gpu\glVertexAttribI4usv`](../../docs/core_catalog/bindings/image.lm2#L15684)
- [`image\gpu\glVertexAttribI4usvEXT`](../../docs/core_catalog/bindings/image.lm2#L15689)

<a id="family-vertices-long"></a>
### 64-битные атрибуты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс атрибута вершины. |
| `x`, `y`, `z`, `w`, `v` | Значение атрибута отдельными компонентами или массивом. Тип и число компонентов определяются именем метода. |

- [`image\gpu\glVertexAttribL1d`](../../docs/core_catalog/bindings/image.lm2#L8376)
- [`image\gpu\glVertexAttribL1dEXT`](../../docs/core_catalog/bindings/image.lm2#L8381)
- [`image\gpu\glVertexAttribL1dv`](../../docs/core_catalog/bindings/image.lm2#L15694)
- [`image\gpu\glVertexAttribL1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L15699)
- [`image\gpu\glVertexAttribL1i64NV`](../../docs/core_catalog/bindings/image.lm2#L13772)
- [`image\gpu\glVertexAttribL1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L15704)
- [`image\gpu\glVertexAttribL1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L13777)
- [`image\gpu\glVertexAttribL1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L13782)
- [`image\gpu\glVertexAttribL1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L15709)
- [`image\gpu\glVertexAttribL1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L15714)
- [`image\gpu\glVertexAttribL2d`](../../docs/core_catalog/bindings/image.lm2#L8453)
- [`image\gpu\glVertexAttribL2dEXT`](../../docs/core_catalog/bindings/image.lm2#L8458)
- [`image\gpu\glVertexAttribL2dv`](../../docs/core_catalog/bindings/image.lm2#L15719)
- [`image\gpu\glVertexAttribL2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L15724)
- [`image\gpu\glVertexAttribL2i64NV`](../../docs/core_catalog/bindings/image.lm2#L14752)
- [`image\gpu\glVertexAttribL2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L15729)
- [`image\gpu\glVertexAttribL2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L14757)
- [`image\gpu\glVertexAttribL2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L15734)
- [`image\gpu\glVertexAttribL3d`](../../docs/core_catalog/bindings/image.lm2#L8516)
- [`image\gpu\glVertexAttribL3dEXT`](../../docs/core_catalog/bindings/image.lm2#L8521)
- [`image\gpu\glVertexAttribL3dv`](../../docs/core_catalog/bindings/image.lm2#L15739)
- [`image\gpu\glVertexAttribL3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L15744)
- [`image\gpu\glVertexAttribL3i64NV`](../../docs/core_catalog/bindings/image.lm2#L14212)
- [`image\gpu\glVertexAttribL3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L15749)
- [`image\gpu\glVertexAttribL3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L14217)
- [`image\gpu\glVertexAttribL3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L15754)
- [`image\gpu\glVertexAttribL4d`](../../docs/core_catalog/bindings/image.lm2#L8613)
- [`image\gpu\glVertexAttribL4dEXT`](../../docs/core_catalog/bindings/image.lm2#L8618)
- [`image\gpu\glVertexAttribL4dv`](../../docs/core_catalog/bindings/image.lm2#L15759)
- [`image\gpu\glVertexAttribL4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L15764)
- [`image\gpu\glVertexAttribL4i64NV`](../../docs/core_catalog/bindings/image.lm2#L14544)
- [`image\gpu\glVertexAttribL4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L15769)
- [`image\gpu\glVertexAttribL4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L14549)
- [`image\gpu\glVertexAttribL4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L15774)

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

- [`image\gpu\glVertexAttrib1dv`](../../docs/core_catalog/bindings/image.lm2#L15259)
- [`image\gpu\glVertexAttrib1dvARB`](../../docs/core_catalog/bindings/image.lm2#L15264)
- [`image\gpu\glVertexAttrib1dvNV`](../../docs/core_catalog/bindings/image.lm2#L15269)
- [`image\gpu\glVertexAttrib1f`](../../docs/core_catalog/bindings/image.lm2#L13742)
- [`image\gpu\glVertexAttrib1fARB`](../../docs/core_catalog/bindings/image.lm2#L13747)
- [`image\gpu\glVertexAttrib1fNV`](../../docs/core_catalog/bindings/image.lm2#L13752)
- [`image\gpu\glVertexAttrib1fv`](../../docs/core_catalog/bindings/image.lm2#L15274)
- [`image\gpu\glVertexAttrib1fvARB`](../../docs/core_catalog/bindings/image.lm2#L15279)
- [`image\gpu\glVertexAttrib1fvNV`](../../docs/core_catalog/bindings/image.lm2#L15284)
- [`image\gpu\glVertexAttrib1hNV`](../../docs/core_catalog/bindings/image.lm2#L24435)
- [`image\gpu\glVertexAttrib1hvNV`](../../docs/core_catalog/bindings/image.lm2#L15289)
- [`image\gpu\glVertexAttrib1s`](../../docs/core_catalog/bindings/image.lm2#L13757)
- [`image\gpu\glVertexAttrib1sARB`](../../docs/core_catalog/bindings/image.lm2#L13762)
- [`image\gpu\glVertexAttrib1sNV`](../../docs/core_catalog/bindings/image.lm2#L13767)
- [`image\gpu\glVertexAttrib1sv`](../../docs/core_catalog/bindings/image.lm2#L15294)
- [`image\gpu\glVertexAttrib1svARB`](../../docs/core_catalog/bindings/image.lm2#L15299)
- [`image\gpu\glVertexAttrib1svNV`](../../docs/core_catalog/bindings/image.lm2#L15304)
- [`image\gpu\glVertexAttrib2d`](../../docs/core_catalog/bindings/image.lm2#L8438)
- [`image\gpu\glVertexAttrib2dARB`](../../docs/core_catalog/bindings/image.lm2#L8443)
- [`image\gpu\glVertexAttrib2dNV`](../../docs/core_catalog/bindings/image.lm2#L8448)
- [`image\gpu\glVertexAttrib2dv`](../../docs/core_catalog/bindings/image.lm2#L15309)
- [`image\gpu\glVertexAttrib2dvARB`](../../docs/core_catalog/bindings/image.lm2#L15314)
- [`image\gpu\glVertexAttrib2dvNV`](../../docs/core_catalog/bindings/image.lm2#L15319)
- [`image\gpu\glVertexAttrib2f`](../../docs/core_catalog/bindings/image.lm2#L14722)
- [`image\gpu\glVertexAttrib2fARB`](../../docs/core_catalog/bindings/image.lm2#L14727)
- [`image\gpu\glVertexAttrib2fNV`](../../docs/core_catalog/bindings/image.lm2#L14732)
- [`image\gpu\glVertexAttrib2fv`](../../docs/core_catalog/bindings/image.lm2#L15324)
- [`image\gpu\glVertexAttrib2fvARB`](../../docs/core_catalog/bindings/image.lm2#L15329)
- [`image\gpu\glVertexAttrib2fvNV`](../../docs/core_catalog/bindings/image.lm2#L15334)
- [`image\gpu\glVertexAttrib2hNV`](../../docs/core_catalog/bindings/image.lm2#L24459)
- [`image\gpu\glVertexAttrib2hvNV`](../../docs/core_catalog/bindings/image.lm2#L15339)
- [`image\gpu\glVertexAttrib2s`](../../docs/core_catalog/bindings/image.lm2#L14737)
- [`image\gpu\glVertexAttrib2sARB`](../../docs/core_catalog/bindings/image.lm2#L14742)
- [`image\gpu\glVertexAttrib2sNV`](../../docs/core_catalog/bindings/image.lm2#L14747)
- [`image\gpu\glVertexAttrib2sv`](../../docs/core_catalog/bindings/image.lm2#L15344)
- [`image\gpu\glVertexAttrib2svARB`](../../docs/core_catalog/bindings/image.lm2#L15349)
- [`image\gpu\glVertexAttrib2svNV`](../../docs/core_catalog/bindings/image.lm2#L15354)
- [`image\gpu\glVertexAttrib3d`](../../docs/core_catalog/bindings/image.lm2#L8501)
- [`image\gpu\glVertexAttrib3dARB`](../../docs/core_catalog/bindings/image.lm2#L8506)
- [`image\gpu\glVertexAttrib3dNV`](../../docs/core_catalog/bindings/image.lm2#L8511)
- [`image\gpu\glVertexAttrib3dv`](../../docs/core_catalog/bindings/image.lm2#L15359)
- [`image\gpu\glVertexAttrib3dvARB`](../../docs/core_catalog/bindings/image.lm2#L15364)
- [`image\gpu\glVertexAttrib3dvNV`](../../docs/core_catalog/bindings/image.lm2#L15369)
- [`image\gpu\glVertexAttrib3f`](../../docs/core_catalog/bindings/image.lm2#L14182)
- [`image\gpu\glVertexAttrib3fARB`](../../docs/core_catalog/bindings/image.lm2#L14187)
- [`image\gpu\glVertexAttrib3fNV`](../../docs/core_catalog/bindings/image.lm2#L14192)
- [`image\gpu\glVertexAttrib3fv`](../../docs/core_catalog/bindings/image.lm2#L15374)
- [`image\gpu\glVertexAttrib3fvARB`](../../docs/core_catalog/bindings/image.lm2#L15379)
- [`image\gpu\glVertexAttrib3fvNV`](../../docs/core_catalog/bindings/image.lm2#L15384)
- [`image\gpu\glVertexAttrib3hNV`](../../docs/core_catalog/bindings/image.lm2#L24485)
- [`image\gpu\glVertexAttrib3hvNV`](../../docs/core_catalog/bindings/image.lm2#L15389)
- [`image\gpu\glVertexAttrib3s`](../../docs/core_catalog/bindings/image.lm2#L14197)
- [`image\gpu\glVertexAttrib3sARB`](../../docs/core_catalog/bindings/image.lm2#L14202)
- [`image\gpu\glVertexAttrib3sNV`](../../docs/core_catalog/bindings/image.lm2#L14207)
- [`image\gpu\glVertexAttrib3sv`](../../docs/core_catalog/bindings/image.lm2#L15394)
- [`image\gpu\glVertexAttrib3svARB`](../../docs/core_catalog/bindings/image.lm2#L15399)
- [`image\gpu\glVertexAttrib3svNV`](../../docs/core_catalog/bindings/image.lm2#L15404)
- [`image\gpu\glVertexAttrib4Nbv`](../../docs/core_catalog/bindings/image.lm2#L15409)
- [`image\gpu\glVertexAttrib4NbvARB`](../../docs/core_catalog/bindings/image.lm2#L15414)
- [`image\gpu\glVertexAttrib4Niv`](../../docs/core_catalog/bindings/image.lm2#L15419)
- [`image\gpu\glVertexAttrib4NivARB`](../../docs/core_catalog/bindings/image.lm2#L15424)
- [`image\gpu\glVertexAttrib4Nsv`](../../docs/core_catalog/bindings/image.lm2#L15429)
- [`image\gpu\glVertexAttrib4NsvARB`](../../docs/core_catalog/bindings/image.lm2#L15434)
- [`image\gpu\glVertexAttrib4Nub`](../../docs/core_catalog/bindings/image.lm2#L14499)
- [`image\gpu\glVertexAttrib4NubARB`](../../docs/core_catalog/bindings/image.lm2#L14504)
- [`image\gpu\glVertexAttrib4Nubv`](../../docs/core_catalog/bindings/image.lm2#L15439)
- [`image\gpu\glVertexAttrib4NubvARB`](../../docs/core_catalog/bindings/image.lm2#L15444)
- [`image\gpu\glVertexAttrib4Nuiv`](../../docs/core_catalog/bindings/image.lm2#L15449)
- [`image\gpu\glVertexAttrib4NuivARB`](../../docs/core_catalog/bindings/image.lm2#L15454)
- [`image\gpu\glVertexAttrib4Nusv`](../../docs/core_catalog/bindings/image.lm2#L15459)
- [`image\gpu\glVertexAttrib4NusvARB`](../../docs/core_catalog/bindings/image.lm2#L15464)
- [`image\gpu\glVertexAttrib4bv`](../../docs/core_catalog/bindings/image.lm2#L15469)
- [`image\gpu\glVertexAttrib4bvARB`](../../docs/core_catalog/bindings/image.lm2#L15474)
- [`image\gpu\glVertexAttrib4d`](../../docs/core_catalog/bindings/image.lm2#L8598)
- [`image\gpu\glVertexAttrib4dARB`](../../docs/core_catalog/bindings/image.lm2#L8603)
- [`image\gpu\glVertexAttrib4dNV`](../../docs/core_catalog/bindings/image.lm2#L8608)
- [`image\gpu\glVertexAttrib4dv`](../../docs/core_catalog/bindings/image.lm2#L15479)
- [`image\gpu\glVertexAttrib4dvARB`](../../docs/core_catalog/bindings/image.lm2#L15484)
- [`image\gpu\glVertexAttrib4dvNV`](../../docs/core_catalog/bindings/image.lm2#L15489)
- [`image\gpu\glVertexAttrib4f`](../../docs/core_catalog/bindings/image.lm2#L14509)
- [`image\gpu\glVertexAttrib4fARB`](../../docs/core_catalog/bindings/image.lm2#L14514)
- [`image\gpu\glVertexAttrib4fNV`](../../docs/core_catalog/bindings/image.lm2#L14519)
- [`image\gpu\glVertexAttrib4fv`](../../docs/core_catalog/bindings/image.lm2#L15494)
- [`image\gpu\glVertexAttrib4fvARB`](../../docs/core_catalog/bindings/image.lm2#L15499)
- [`image\gpu\glVertexAttrib4fvNV`](../../docs/core_catalog/bindings/image.lm2#L15504)
- [`image\gpu\glVertexAttrib4hNV`](../../docs/core_catalog/bindings/image.lm2#L24513)
- [`image\gpu\glVertexAttrib4hvNV`](../../docs/core_catalog/bindings/image.lm2#L15509)
- [`image\gpu\glVertexAttrib4iv`](../../docs/core_catalog/bindings/image.lm2#L15514)
- [`image\gpu\glVertexAttrib4ivARB`](../../docs/core_catalog/bindings/image.lm2#L15519)
- [`image\gpu\glVertexAttrib4s`](../../docs/core_catalog/bindings/image.lm2#L14524)
- [`image\gpu\glVertexAttrib4sARB`](../../docs/core_catalog/bindings/image.lm2#L14529)
- [`image\gpu\glVertexAttrib4sNV`](../../docs/core_catalog/bindings/image.lm2#L14534)
- [`image\gpu\glVertexAttrib4sv`](../../docs/core_catalog/bindings/image.lm2#L15524)
- [`image\gpu\glVertexAttrib4svARB`](../../docs/core_catalog/bindings/image.lm2#L15529)
- [`image\gpu\glVertexAttrib4svNV`](../../docs/core_catalog/bindings/image.lm2#L15534)
- [`image\gpu\glVertexAttrib4ubNV`](../../docs/core_catalog/bindings/image.lm2#L14539)
- [`image\gpu\glVertexAttrib4ubv`](../../docs/core_catalog/bindings/image.lm2#L15539)
- [`image\gpu\glVertexAttrib4ubvARB`](../../docs/core_catalog/bindings/image.lm2#L15544)
- [`image\gpu\glVertexAttrib4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L15549)
- [`image\gpu\glVertexAttrib4uiv`](../../docs/core_catalog/bindings/image.lm2#L15554)
- [`image\gpu\glVertexAttrib4uivARB`](../../docs/core_catalog/bindings/image.lm2#L15559)
- [`image\gpu\glVertexAttrib4usv`](../../docs/core_catalog/bindings/image.lm2#L15564)
- [`image\gpu\glVertexAttrib4usvARB`](../../docs/core_catalog/bindings/image.lm2#L15569)
- [`image\gpu\glVertexAttribP1ui`](../../docs/core_catalog/bindings/image.lm2#L22278)
- [`image\gpu\glVertexAttribP1uiv`](../../docs/core_catalog/bindings/image.lm2#L22249)
- [`image\gpu\glVertexAttribP2ui`](../../docs/core_catalog/bindings/image.lm2#L22283)
- [`image\gpu\glVertexAttribP2uiv`](../../docs/core_catalog/bindings/image.lm2#L22254)
- [`image\gpu\glVertexAttribP3ui`](../../docs/core_catalog/bindings/image.lm2#L22288)
- [`image\gpu\glVertexAttribP3uiv`](../../docs/core_catalog/bindings/image.lm2#L22259)
- [`image\gpu\glVertexAttribP4ui`](../../docs/core_catalog/bindings/image.lm2#L22293)
- [`image\gpu\glVertexAttribP4uiv`](../../docs/core_catalog/bindings/image.lm2#L22264)
- [`image\gpu\glVertexAttribParameteriAMD`](../../docs/core_catalog/bindings/image.lm2#L17331)
- [`image\gpu\glVertexAttribs1dvNV`](../../docs/core_catalog/bindings/image.lm2#L11412)
- [`image\gpu\glVertexAttribs1fvNV`](../../docs/core_catalog/bindings/image.lm2#L11417)
- [`image\gpu\glVertexAttribs1hvNV`](../../docs/core_catalog/bindings/image.lm2#L11484)
- [`image\gpu\glVertexAttribs1svNV`](../../docs/core_catalog/bindings/image.lm2#L11422)
- [`image\gpu\glVertexAttribs2dvNV`](../../docs/core_catalog/bindings/image.lm2#L11427)
- [`image\gpu\glVertexAttribs2fvNV`](../../docs/core_catalog/bindings/image.lm2#L11432)
- [`image\gpu\glVertexAttribs2hvNV`](../../docs/core_catalog/bindings/image.lm2#L11489)
- [`image\gpu\glVertexAttribs2svNV`](../../docs/core_catalog/bindings/image.lm2#L11437)
- [`image\gpu\glVertexAttribs3dvNV`](../../docs/core_catalog/bindings/image.lm2#L11442)
- [`image\gpu\glVertexAttribs3fvNV`](../../docs/core_catalog/bindings/image.lm2#L11447)
- [`image\gpu\glVertexAttribs3hvNV`](../../docs/core_catalog/bindings/image.lm2#L11494)
- [`image\gpu\glVertexAttribs3svNV`](../../docs/core_catalog/bindings/image.lm2#L11452)
- [`image\gpu\glVertexAttribs4dvNV`](../../docs/core_catalog/bindings/image.lm2#L11457)
- [`image\gpu\glVertexAttribs4fvNV`](../../docs/core_catalog/bindings/image.lm2#L11462)
- [`image\gpu\glVertexAttribs4hvNV`](../../docs/core_catalog/bindings/image.lm2#L11499)
- [`image\gpu\glVertexAttribs4svNV`](../../docs/core_catalog/bindings/image.lm2#L11467)
- [`image\gpu\glVertexAttribs4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L11472)

<a id="family-vertices-vertex"></a>
### Координаты вершин

**Аргументы**

Packed-формы `*P*ui` передают один `uint`, `*P*uiv` — его адрес; `type` задаёт упаковку.

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w`, `coords` | Координаты вершины отдельными компонентами или массивом; w — однородная координата. |
| `stream` | Номер вершинного потока расширения. |
| `count`, `type`, `pname`, `param`, `value`, `weight` | Вид примитива, число/тип значений и параметры смешивания вершин; weight задаёт вес. |

- [`image\gpu\glVertexBlendARB`](../../docs/core_catalog/bindings/image.lm2#L3231)
- [`image\gpu\glVertexBlendEnvfATI`](../../docs/core_catalog/bindings/image.lm2#L13905)
- [`image\gpu\glVertexBlendEnviATI`](../../docs/core_catalog/bindings/image.lm2#L8900)
- [`image\gpu\glVertexP2ui`](../../docs/core_catalog/bindings/image.lm2#L32340)
- [`image\gpu\glVertexP2uiv`](../../docs/core_catalog/bindings/image.lm2#L16771)
- [`image\gpu\glVertexP3ui`](../../docs/core_catalog/bindings/image.lm2#L32345)
- [`image\gpu\glVertexP3uiv`](../../docs/core_catalog/bindings/image.lm2#L16776)
- [`image\gpu\glVertexP4ui`](../../docs/core_catalog/bindings/image.lm2#L32350)
- [`image\gpu\glVertexP4uiv`](../../docs/core_catalog/bindings/image.lm2#L16781)
- [`image\gpu\glVertexStream1dATI`](../../docs/core_catalog/bindings/image.lm2#L8392)
- [`image\gpu\glVertexStream1dvATI`](../../docs/core_catalog/bindings/image.lm2#L16342)
- [`image\gpu\glVertexStream1fATI`](../../docs/core_catalog/bindings/image.lm2#L13927)
- [`image\gpu\glVertexStream1fvATI`](../../docs/core_catalog/bindings/image.lm2#L16347)
- [`image\gpu\glVertexStream1iATI`](../../docs/core_catalog/bindings/image.lm2#L8964)
- [`image\gpu\glVertexStream1ivATI`](../../docs/core_catalog/bindings/image.lm2#L16352)
- [`image\gpu\glVertexStream1sATI`](../../docs/core_catalog/bindings/image.lm2#L13932)
- [`image\gpu\glVertexStream1svATI`](../../docs/core_catalog/bindings/image.lm2#L16357)
- [`image\gpu\glVertexStream2dATI`](../../docs/core_catalog/bindings/image.lm2#L8470)
- [`image\gpu\glVertexStream2dvATI`](../../docs/core_catalog/bindings/image.lm2#L16362)
- [`image\gpu\glVertexStream2fATI`](../../docs/core_catalog/bindings/image.lm2#L14793)
- [`image\gpu\glVertexStream2fvATI`](../../docs/core_catalog/bindings/image.lm2#L16367)
- [`image\gpu\glVertexStream2iATI`](../../docs/core_catalog/bindings/image.lm2#L9255)
- [`image\gpu\glVertexStream2ivATI`](../../docs/core_catalog/bindings/image.lm2#L16372)
- [`image\gpu\glVertexStream2sATI`](../../docs/core_catalog/bindings/image.lm2#L14798)
- [`image\gpu\glVertexStream2svATI`](../../docs/core_catalog/bindings/image.lm2#L16377)
- [`image\gpu\glVertexStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L8565)
- [`image\gpu\glVertexStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L16382)
- [`image\gpu\glVertexStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L14284)
- [`image\gpu\glVertexStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L16387)
- [`image\gpu\glVertexStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L9397)
- [`image\gpu\glVertexStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L16392)
- [`image\gpu\glVertexStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L14289)
- [`image\gpu\glVertexStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L16397)
- [`image\gpu\glVertexStream4dATI`](../../docs/core_catalog/bindings/image.lm2#L8646)
- [`image\gpu\glVertexStream4dvATI`](../../docs/core_catalog/bindings/image.lm2#L16402)
- [`image\gpu\glVertexStream4fATI`](../../docs/core_catalog/bindings/image.lm2#L14577)
- [`image\gpu\glVertexStream4fvATI`](../../docs/core_catalog/bindings/image.lm2#L16407)
- [`image\gpu\glVertexStream4iATI`](../../docs/core_catalog/bindings/image.lm2#L9506)
- [`image\gpu\glVertexStream4ivATI`](../../docs/core_catalog/bindings/image.lm2#L16412)
- [`image\gpu\glVertexStream4sATI`](../../docs/core_catalog/bindings/image.lm2#L14582)
- [`image\gpu\glVertexStream4svATI`](../../docs/core_catalog/bindings/image.lm2#L16417)
- [`image\gpu\glVertexWeightfEXT`](../../docs/core_catalog/bindings/image.lm2#L26519)
- [`image\gpu\glVertexWeightfvEXT`](../../docs/core_catalog/bindings/image.lm2#L29046)
- [`image\gpu\glVertexWeighthNV`](../../docs/core_catalog/bindings/image.lm2#L32692)
- [`image\gpu\glVertexWeighthvNV`](../../docs/core_catalog/bindings/image.lm2#L29051)

<a id="family-vertices-weights"></a>
### Весовые коэффициенты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `weights`, `size` | Массив весов смешивания и число его элементов. |

- [`image\gpu\glWeightbvARB`](../../docs/core_catalog/bindings/image.lm2#L5246)
- [`image\gpu\glWeightdvARB`](../../docs/core_catalog/bindings/image.lm2#L5251)
- [`image\gpu\glWeightfvARB`](../../docs/core_catalog/bindings/image.lm2#L5256)
- [`image\gpu\glWeightivARB`](../../docs/core_catalog/bindings/image.lm2#L5261)
- [`image\gpu\glWeightsvARB`](../../docs/core_catalog/bindings/image.lm2#L5266)
- [`image\gpu\glWeightubvARB`](../../docs/core_catalog/bindings/image.lm2#L5271)
- [`image\gpu\glWeightuivARB`](../../docs/core_catalog/bindings/image.lm2#L5276)
- [`image\gpu\glWeightusvARB`](../../docs/core_catalog/bindings/image.lm2#L5281)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
