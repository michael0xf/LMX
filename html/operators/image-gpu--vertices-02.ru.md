# Вершины и атрибуты — 2

Вершины и атрибуты — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\glVertexAttribArrayObjectATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103348)
- [`image\gpu\glVertexAttribBinding`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103366)
- [`image\gpu\glVertexAttribDivisor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103379)
- [`image\gpu\glVertexAttribDivisorANGLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103392)
- [`image\gpu\glVertexAttribDivisorARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103405)
- [`image\gpu\glVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103418)
- [`image\gpu\glVertexAttribDivisorNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103431)
- [`image\gpu\glVertexAttribFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103444)
- [`image\gpu\glVertexAttribFormatNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103460)
- [`image\gpu\glVertexAttribIFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104020)
- [`image\gpu\glVertexAttribIFormatNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104035)
- [`image\gpu\glVertexAttribIPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104050)
- [`image\gpu\glVertexAttribIPointerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104066)
- [`image\gpu\glVertexAttribLFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104548)
- [`image\gpu\glVertexAttribLFormatNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104563)
- [`image\gpu\glVertexAttribLPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104578)
- [`image\gpu\glVertexAttribLPointerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104594)
- [`image\gpu\glVertexAttribPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104744)
- [`image\gpu\glVertexAttribPointerARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104761)
- [`image\gpu\glVertexAttribPointerNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104778)
- [`image\gpu\glVertexBindingDivisor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105032)
- [`image\gpu\glVertexFormatNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105083)
- [`image\gpu\glVertexPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105175)
- [`image\gpu\glVertexPointerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105190)
- [`image\gpu\glVertexPointerListIBM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105206)
- [`image\gpu\glVertexPointervINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105222)
- [`image\gpu\glVertexWeightPointerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105676)
- [`image\gpu\glWeightPointerARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106059)

<a id="family-vertices-integer"></a>
### Целочисленные атрибуты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс атрибута вершины. |
| `x`, `y`, `z`, `w`, `v` | Значение атрибута отдельными компонентами или массивом. Тип и число компонентов определяются именем метода. |

- [`image\gpu\glVertexAttribI1i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103476)
- [`image\gpu\glVertexAttribI1iEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103489)
- [`image\gpu\glVertexAttribI1iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103502)
- [`image\gpu\glVertexAttribI1ivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103515)
- [`image\gpu\glVertexAttribI1ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103528)
- [`image\gpu\glVertexAttribI1uiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103541)
- [`image\gpu\glVertexAttribI1uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103554)
- [`image\gpu\glVertexAttribI1uivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103567)
- [`image\gpu\glVertexAttribI2i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103580)
- [`image\gpu\glVertexAttribI2iEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103594)
- [`image\gpu\glVertexAttribI2iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103608)
- [`image\gpu\glVertexAttribI2ivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103621)
- [`image\gpu\glVertexAttribI2ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103634)
- [`image\gpu\glVertexAttribI2uiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103648)
- [`image\gpu\glVertexAttribI2uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103662)
- [`image\gpu\glVertexAttribI2uivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103675)
- [`image\gpu\glVertexAttribI3i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103688)
- [`image\gpu\glVertexAttribI3iEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103703)
- [`image\gpu\glVertexAttribI3iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103718)
- [`image\gpu\glVertexAttribI3ivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103731)
- [`image\gpu\glVertexAttribI3ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103744)
- [`image\gpu\glVertexAttribI3uiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103759)
- [`image\gpu\glVertexAttribI3uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103774)
- [`image\gpu\glVertexAttribI3uivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103787)
- [`image\gpu\glVertexAttribI4bv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103800)
- [`image\gpu\glVertexAttribI4bvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103813)
- [`image\gpu\glVertexAttribI4i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103826)
- [`image\gpu\glVertexAttribI4iEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103842)
- [`image\gpu\glVertexAttribI4iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103858)
- [`image\gpu\glVertexAttribI4ivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103871)
- [`image\gpu\glVertexAttribI4sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103884)
- [`image\gpu\glVertexAttribI4svEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103897)
- [`image\gpu\glVertexAttribI4ubv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103910)
- [`image\gpu\glVertexAttribI4ubvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103923)
- [`image\gpu\glVertexAttribI4ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103936)
- [`image\gpu\glVertexAttribI4uiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103952)
- [`image\gpu\glVertexAttribI4uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103968)
- [`image\gpu\glVertexAttribI4uivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103981)
- [`image\gpu\glVertexAttribI4usv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103994)
- [`image\gpu\glVertexAttribI4usvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104007)

<a id="family-vertices-long"></a>
### 64-битные атрибуты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс атрибута вершины. |
| `x`, `y`, `z`, `w`, `v` | Значение атрибута отдельными компонентами или массивом. Тип и число компонентов определяются именем метода. |

- [`image\gpu\glVertexAttribL1d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104082)
- [`image\gpu\glVertexAttribL1dEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104095)
- [`image\gpu\glVertexAttribL1dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104108)
- [`image\gpu\glVertexAttribL1dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104121)
- [`image\gpu\glVertexAttribL1i64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104134)
- [`image\gpu\glVertexAttribL1i64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104147)
- [`image\gpu\glVertexAttribL1ui64ARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104160)
- [`image\gpu\glVertexAttribL1ui64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104173)
- [`image\gpu\glVertexAttribL1ui64vARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104186)
- [`image\gpu\glVertexAttribL1ui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104199)
- [`image\gpu\glVertexAttribL2d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104212)
- [`image\gpu\glVertexAttribL2dEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104226)
- [`image\gpu\glVertexAttribL2dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104240)
- [`image\gpu\glVertexAttribL2dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104253)
- [`image\gpu\glVertexAttribL2i64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104266)
- [`image\gpu\glVertexAttribL2i64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104280)
- [`image\gpu\glVertexAttribL2ui64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104293)
- [`image\gpu\glVertexAttribL2ui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104307)
- [`image\gpu\glVertexAttribL3d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104320)
- [`image\gpu\glVertexAttribL3dEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104335)
- [`image\gpu\glVertexAttribL3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104350)
- [`image\gpu\glVertexAttribL3dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104363)
- [`image\gpu\glVertexAttribL3i64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104376)
- [`image\gpu\glVertexAttribL3i64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104391)
- [`image\gpu\glVertexAttribL3ui64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104404)
- [`image\gpu\glVertexAttribL3ui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104419)
- [`image\gpu\glVertexAttribL4d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104432)
- [`image\gpu\glVertexAttribL4dEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104448)
- [`image\gpu\glVertexAttribL4dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104464)
- [`image\gpu\glVertexAttribL4dvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104477)
- [`image\gpu\glVertexAttribL4i64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104490)
- [`image\gpu\glVertexAttribL4i64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104506)
- [`image\gpu\glVertexAttribL4ui64NV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104519)
- [`image\gpu\glVertexAttribL4ui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104535)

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

- [`image\gpu\glVertexAttrib1dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101940)
- [`image\gpu\glVertexAttrib1dvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101953)
- [`image\gpu\glVertexAttrib1dvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101966)
- [`image\gpu\glVertexAttrib1f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101979)
- [`image\gpu\glVertexAttrib1fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101992)
- [`image\gpu\glVertexAttrib1fNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102005)
- [`image\gpu\glVertexAttrib1fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102018)
- [`image\gpu\glVertexAttrib1fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102031)
- [`image\gpu\glVertexAttrib1fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102044)
- [`image\gpu\glVertexAttrib1hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102057)
- [`image\gpu\glVertexAttrib1hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102070)
- [`image\gpu\glVertexAttrib1s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102083)
- [`image\gpu\glVertexAttrib1sARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102096)
- [`image\gpu\glVertexAttrib1sNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102109)
- [`image\gpu\glVertexAttrib1sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102122)
- [`image\gpu\glVertexAttrib1svARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102135)
- [`image\gpu\glVertexAttrib1svNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102148)
- [`image\gpu\glVertexAttrib2d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102161)
- [`image\gpu\glVertexAttrib2dARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102175)
- [`image\gpu\glVertexAttrib2dNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102189)
- [`image\gpu\glVertexAttrib2dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102203)
- [`image\gpu\glVertexAttrib2dvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102216)
- [`image\gpu\glVertexAttrib2dvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102229)
- [`image\gpu\glVertexAttrib2f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102242)
- [`image\gpu\glVertexAttrib2fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102256)
- [`image\gpu\glVertexAttrib2fNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102270)
- [`image\gpu\glVertexAttrib2fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102284)
- [`image\gpu\glVertexAttrib2fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102297)
- [`image\gpu\glVertexAttrib2fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102310)
- [`image\gpu\glVertexAttrib2hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102323)
- [`image\gpu\glVertexAttrib2hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102337)
- [`image\gpu\glVertexAttrib2s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102350)
- [`image\gpu\glVertexAttrib2sARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102364)
- [`image\gpu\glVertexAttrib2sNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102378)
- [`image\gpu\glVertexAttrib2sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102392)
- [`image\gpu\glVertexAttrib2svARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102405)
- [`image\gpu\glVertexAttrib2svNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102418)
- [`image\gpu\glVertexAttrib3d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102431)
- [`image\gpu\glVertexAttrib3dARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102446)
- [`image\gpu\glVertexAttrib3dNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102461)
- [`image\gpu\glVertexAttrib3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102476)
- [`image\gpu\glVertexAttrib3dvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102489)
- [`image\gpu\glVertexAttrib3dvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102502)
- [`image\gpu\glVertexAttrib3f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102515)
- [`image\gpu\glVertexAttrib3fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102530)
- [`image\gpu\glVertexAttrib3fNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102545)
- [`image\gpu\glVertexAttrib3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102560)
- [`image\gpu\glVertexAttrib3fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102573)
- [`image\gpu\glVertexAttrib3fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102586)
- [`image\gpu\glVertexAttrib3hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102599)
- [`image\gpu\glVertexAttrib3hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102614)
- [`image\gpu\glVertexAttrib3s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102627)
- [`image\gpu\glVertexAttrib3sARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102642)
- [`image\gpu\glVertexAttrib3sNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102657)
- [`image\gpu\glVertexAttrib3sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102672)
- [`image\gpu\glVertexAttrib3svARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102685)
- [`image\gpu\glVertexAttrib3svNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102698)
- [`image\gpu\glVertexAttrib4Nbv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102711)
- [`image\gpu\glVertexAttrib4NbvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102724)
- [`image\gpu\glVertexAttrib4Niv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102737)
- [`image\gpu\glVertexAttrib4NivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102750)
- [`image\gpu\glVertexAttrib4Nsv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102763)
- [`image\gpu\glVertexAttrib4NsvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102776)
- [`image\gpu\glVertexAttrib4Nub`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102789)
- [`image\gpu\glVertexAttrib4NubARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102805)
- [`image\gpu\glVertexAttrib4Nubv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102821)
- [`image\gpu\glVertexAttrib4NubvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102834)
- [`image\gpu\glVertexAttrib4Nuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102847)
- [`image\gpu\glVertexAttrib4NuivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102860)
- [`image\gpu\glVertexAttrib4Nusv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102873)
- [`image\gpu\glVertexAttrib4NusvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102886)
- [`image\gpu\glVertexAttrib4bv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102899)
- [`image\gpu\glVertexAttrib4bvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102912)
- [`image\gpu\glVertexAttrib4d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102925)
- [`image\gpu\glVertexAttrib4dARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102941)
- [`image\gpu\glVertexAttrib4dNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102957)
- [`image\gpu\glVertexAttrib4dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102973)
- [`image\gpu\glVertexAttrib4dvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102986)
- [`image\gpu\glVertexAttrib4dvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L102999)
- [`image\gpu\glVertexAttrib4f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103012)
- [`image\gpu\glVertexAttrib4fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103028)
- [`image\gpu\glVertexAttrib4fNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103044)
- [`image\gpu\glVertexAttrib4fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103060)
- [`image\gpu\glVertexAttrib4fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103073)
- [`image\gpu\glVertexAttrib4fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103086)
- [`image\gpu\glVertexAttrib4hNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103099)
- [`image\gpu\glVertexAttrib4hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103115)
- [`image\gpu\glVertexAttrib4iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103128)
- [`image\gpu\glVertexAttrib4ivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103141)
- [`image\gpu\glVertexAttrib4s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103154)
- [`image\gpu\glVertexAttrib4sARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103170)
- [`image\gpu\glVertexAttrib4sNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103186)
- [`image\gpu\glVertexAttrib4sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103202)
- [`image\gpu\glVertexAttrib4svARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103215)
- [`image\gpu\glVertexAttrib4svNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103228)
- [`image\gpu\glVertexAttrib4ubNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103241)
- [`image\gpu\glVertexAttrib4ubv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103257)
- [`image\gpu\glVertexAttrib4ubvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103270)
- [`image\gpu\glVertexAttrib4ubvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103283)
- [`image\gpu\glVertexAttrib4uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103296)
- [`image\gpu\glVertexAttrib4uivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103309)
- [`image\gpu\glVertexAttrib4usv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103322)
- [`image\gpu\glVertexAttrib4usvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L103335)
- [`image\gpu\glVertexAttribP1ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104610)
- [`image\gpu\glVertexAttribP1uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104625)
- [`image\gpu\glVertexAttribP2ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104640)
- [`image\gpu\glVertexAttribP2uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104655)
- [`image\gpu\glVertexAttribP3ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104670)
- [`image\gpu\glVertexAttribP3uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104685)
- [`image\gpu\glVertexAttribP4ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104700)
- [`image\gpu\glVertexAttribP4uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104715)
- [`image\gpu\glVertexAttribParameteriAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104730)
- [`image\gpu\glVertexAttribs1dvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104794)
- [`image\gpu\glVertexAttribs1fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104808)
- [`image\gpu\glVertexAttribs1hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104822)
- [`image\gpu\glVertexAttribs1svNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104836)
- [`image\gpu\glVertexAttribs2dvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104850)
- [`image\gpu\glVertexAttribs2fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104864)
- [`image\gpu\glVertexAttribs2hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104878)
- [`image\gpu\glVertexAttribs2svNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104892)
- [`image\gpu\glVertexAttribs3dvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104906)
- [`image\gpu\glVertexAttribs3fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104920)
- [`image\gpu\glVertexAttribs3hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104934)
- [`image\gpu\glVertexAttribs3svNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104948)
- [`image\gpu\glVertexAttribs4dvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104962)
- [`image\gpu\glVertexAttribs4fvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104976)
- [`image\gpu\glVertexAttribs4hvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L104990)
- [`image\gpu\glVertexAttribs4svNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105004)
- [`image\gpu\glVertexAttribs4ubvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105018)

<a id="family-vertices-vertex"></a>
### Координаты вершин

**Аргументы**

Packed-формы `*P*ui` передают один `uint`, `*P*uiv` — его адрес; `type` задаёт упаковку.

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w`, `coords` | Координаты вершины отдельными компонентами или массивом; w — однородная координата. |
| `stream` | Номер вершинного потока расширения. |
| `count`, `type`, `pname`, `param`, `value`, `weight` | Вид примитива, число/тип значений и параметры смешивания вершин; weight задаёт вес. |

- [`image\gpu\glVertexBlendARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105045)
- [`image\gpu\glVertexBlendEnvfATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105057)
- [`image\gpu\glVertexBlendEnviATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105070)
- [`image\gpu\glVertexP2ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105097)
- [`image\gpu\glVertexP2uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105110)
- [`image\gpu\glVertexP3ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105123)
- [`image\gpu\glVertexP3uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105136)
- [`image\gpu\glVertexP4ui`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105149)
- [`image\gpu\glVertexP4uiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105162)
- [`image\gpu\glVertexStream1dATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105236)
- [`image\gpu\glVertexStream1dvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105249)
- [`image\gpu\glVertexStream1fATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105262)
- [`image\gpu\glVertexStream1fvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105275)
- [`image\gpu\glVertexStream1iATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105288)
- [`image\gpu\glVertexStream1ivATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105301)
- [`image\gpu\glVertexStream1sATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105314)
- [`image\gpu\glVertexStream1svATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105327)
- [`image\gpu\glVertexStream2dATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105340)
- [`image\gpu\glVertexStream2dvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105354)
- [`image\gpu\glVertexStream2fATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105367)
- [`image\gpu\glVertexStream2fvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105381)
- [`image\gpu\glVertexStream2iATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105394)
- [`image\gpu\glVertexStream2ivATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105408)
- [`image\gpu\glVertexStream2sATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105421)
- [`image\gpu\glVertexStream2svATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105435)
- [`image\gpu\glVertexStream3dATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105448)
- [`image\gpu\glVertexStream3dvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105463)
- [`image\gpu\glVertexStream3fATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105476)
- [`image\gpu\glVertexStream3fvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105491)
- [`image\gpu\glVertexStream3iATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105504)
- [`image\gpu\glVertexStream3ivATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105519)
- [`image\gpu\glVertexStream3sATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105532)
- [`image\gpu\glVertexStream3svATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105547)
- [`image\gpu\glVertexStream4dATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105560)
- [`image\gpu\glVertexStream4dvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105576)
- [`image\gpu\glVertexStream4fATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105589)
- [`image\gpu\glVertexStream4fvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105605)
- [`image\gpu\glVertexStream4iATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105618)
- [`image\gpu\glVertexStream4ivATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105634)
- [`image\gpu\glVertexStream4sATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105647)
- [`image\gpu\glVertexStream4svATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105663)
- [`image\gpu\glVertexWeightfEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105691)
- [`image\gpu\glVertexWeightfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105703)
- [`image\gpu\glVertexWeighthNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105715)
- [`image\gpu\glVertexWeighthvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105727)

<a id="family-vertices-weights"></a>
### Весовые коэффициенты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `weights`, `size` | Массив весов смешивания и число его элементов. |

- [`image\gpu\glWeightbvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106074)
- [`image\gpu\glWeightdvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106087)
- [`image\gpu\glWeightfvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106100)
- [`image\gpu\glWeightivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106113)
- [`image\gpu\glWeightsvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106126)
- [`image\gpu\glWeightubvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106139)
- [`image\gpu\glWeightuivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106152)
- [`image\gpu\glWeightusvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106165)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
