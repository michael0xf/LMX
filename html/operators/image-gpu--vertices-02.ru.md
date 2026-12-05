# Вершины и атрибуты — 2

Вершины и атрибуты — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-vertices"></a>
## Вершины и атрибуты

Атрибуты связывают данные вершины с входами шейдера. Для массива задаются число компонентов, тип, шаг между вершинами и смещение; индексный буфер позволяет использовать одну вершину в нескольких примитивах.

<a id="family-vertices-layout"></a>
### Массивы и раскладка атрибутов

- `image\gpu\glVertexAttribArrayObjectATI`
- `image\gpu\glVertexAttribBinding`
- `image\gpu\glVertexAttribDivisor`
- `image\gpu\glVertexAttribDivisorANGLE`
- `image\gpu\glVertexAttribDivisorARB`
- `image\gpu\glVertexAttribDivisorEXT`
- `image\gpu\glVertexAttribDivisorNV`
- `image\gpu\glVertexAttribFormat`
- `image\gpu\glVertexAttribFormatNV`
- `image\gpu\glVertexAttribIFormat`
- `image\gpu\glVertexAttribIFormatNV`
- `image\gpu\glVertexAttribIPointer`
- `image\gpu\glVertexAttribIPointerEXT`
- `image\gpu\glVertexAttribLFormat`
- `image\gpu\glVertexAttribLFormatNV`
- `image\gpu\glVertexAttribLPointer`
- `image\gpu\glVertexAttribLPointerEXT`
- `image\gpu\glVertexAttribPointer`
- `image\gpu\glVertexAttribPointerARB`
- `image\gpu\glVertexAttribPointerNV`
- `image\gpu\glVertexBindingDivisor`
- `image\gpu\glVertexFormatNV`
- `image\gpu\glVertexPointer`
- `image\gpu\glVertexPointerEXT`
- `image\gpu\glVertexPointerListIBM`
- `image\gpu\glVertexPointervINTEL`
- `image\gpu\glVertexWeightPointerEXT`
- `image\gpu\glWeightPointerARB`

<a id="family-vertices-integer"></a>
### Целочисленные атрибуты

- `image\gpu\glVertexAttribI1i`
- `image\gpu\glVertexAttribI1iEXT`
- `image\gpu\glVertexAttribI1iv`
- `image\gpu\glVertexAttribI1ivEXT`
- `image\gpu\glVertexAttribI1ui`
- `image\gpu\glVertexAttribI1uiEXT`
- `image\gpu\glVertexAttribI1uiv`
- `image\gpu\glVertexAttribI1uivEXT`
- `image\gpu\glVertexAttribI2i`
- `image\gpu\glVertexAttribI2iEXT`
- `image\gpu\glVertexAttribI2iv`
- `image\gpu\glVertexAttribI2ivEXT`
- `image\gpu\glVertexAttribI2ui`
- `image\gpu\glVertexAttribI2uiEXT`
- `image\gpu\glVertexAttribI2uiv`
- `image\gpu\glVertexAttribI2uivEXT`
- `image\gpu\glVertexAttribI3i`
- `image\gpu\glVertexAttribI3iEXT`
- `image\gpu\glVertexAttribI3iv`
- `image\gpu\glVertexAttribI3ivEXT`
- `image\gpu\glVertexAttribI3ui`
- `image\gpu\glVertexAttribI3uiEXT`
- `image\gpu\glVertexAttribI3uiv`
- `image\gpu\glVertexAttribI3uivEXT`
- `image\gpu\glVertexAttribI4bv`
- `image\gpu\glVertexAttribI4bvEXT`
- `image\gpu\glVertexAttribI4i`
- `image\gpu\glVertexAttribI4iEXT`
- `image\gpu\glVertexAttribI4iv`
- `image\gpu\glVertexAttribI4ivEXT`
- `image\gpu\glVertexAttribI4sv`
- `image\gpu\glVertexAttribI4svEXT`
- `image\gpu\glVertexAttribI4ubv`
- `image\gpu\glVertexAttribI4ubvEXT`
- `image\gpu\glVertexAttribI4ui`
- `image\gpu\glVertexAttribI4uiEXT`
- `image\gpu\glVertexAttribI4uiv`
- `image\gpu\glVertexAttribI4uivEXT`
- `image\gpu\glVertexAttribI4usv`
- `image\gpu\glVertexAttribI4usvEXT`

<a id="family-vertices-long"></a>
### 64-битные атрибуты

- `image\gpu\glVertexAttribL1d`
- `image\gpu\glVertexAttribL1dEXT`
- `image\gpu\glVertexAttribL1dv`
- `image\gpu\glVertexAttribL1dvEXT`
- `image\gpu\glVertexAttribL1i64NV`
- `image\gpu\glVertexAttribL1i64vNV`
- `image\gpu\glVertexAttribL1ui64ARB`
- `image\gpu\glVertexAttribL1ui64NV`
- `image\gpu\glVertexAttribL1ui64vARB`
- `image\gpu\glVertexAttribL1ui64vNV`
- `image\gpu\glVertexAttribL2d`
- `image\gpu\glVertexAttribL2dEXT`
- `image\gpu\glVertexAttribL2dv`
- `image\gpu\glVertexAttribL2dvEXT`
- `image\gpu\glVertexAttribL2i64NV`
- `image\gpu\glVertexAttribL2i64vNV`
- `image\gpu\glVertexAttribL2ui64NV`
- `image\gpu\glVertexAttribL2ui64vNV`
- `image\gpu\glVertexAttribL3d`
- `image\gpu\glVertexAttribL3dEXT`
- `image\gpu\glVertexAttribL3dv`
- `image\gpu\glVertexAttribL3dvEXT`
- `image\gpu\glVertexAttribL3i64NV`
- `image\gpu\glVertexAttribL3i64vNV`
- `image\gpu\glVertexAttribL3ui64NV`
- `image\gpu\glVertexAttribL3ui64vNV`
- `image\gpu\glVertexAttribL4d`
- `image\gpu\glVertexAttribL4dEXT`
- `image\gpu\glVertexAttribL4dv`
- `image\gpu\glVertexAttribL4dvEXT`
- `image\gpu\glVertexAttribL4i64NV`
- `image\gpu\glVertexAttribL4i64vNV`
- `image\gpu\glVertexAttribL4ui64NV`
- `image\gpu\glVertexAttribL4ui64vNV`

<a id="family-vertices-attributes"></a>
### Значения атрибутов вершины

- `image\gpu\glVertexAttrib1dv`
- `image\gpu\glVertexAttrib1dvARB`
- `image\gpu\glVertexAttrib1dvNV`
- `image\gpu\glVertexAttrib1f`
- `image\gpu\glVertexAttrib1fARB`
- `image\gpu\glVertexAttrib1fNV`
- `image\gpu\glVertexAttrib1fv`
- `image\gpu\glVertexAttrib1fvARB`
- `image\gpu\glVertexAttrib1fvNV`
- `image\gpu\glVertexAttrib1hNV`
- `image\gpu\glVertexAttrib1hvNV`
- `image\gpu\glVertexAttrib1s`
- `image\gpu\glVertexAttrib1sARB`
- `image\gpu\glVertexAttrib1sNV`
- `image\gpu\glVertexAttrib1sv`
- `image\gpu\glVertexAttrib1svARB`
- `image\gpu\glVertexAttrib1svNV`
- `image\gpu\glVertexAttrib2d`
- `image\gpu\glVertexAttrib2dARB`
- `image\gpu\glVertexAttrib2dNV`
- `image\gpu\glVertexAttrib2dv`
- `image\gpu\glVertexAttrib2dvARB`
- `image\gpu\glVertexAttrib2dvNV`
- `image\gpu\glVertexAttrib2f`
- `image\gpu\glVertexAttrib2fARB`
- `image\gpu\glVertexAttrib2fNV`
- `image\gpu\glVertexAttrib2fv`
- `image\gpu\glVertexAttrib2fvARB`
- `image\gpu\glVertexAttrib2fvNV`
- `image\gpu\glVertexAttrib2hNV`
- `image\gpu\glVertexAttrib2hvNV`
- `image\gpu\glVertexAttrib2s`
- `image\gpu\glVertexAttrib2sARB`
- `image\gpu\glVertexAttrib2sNV`
- `image\gpu\glVertexAttrib2sv`
- `image\gpu\glVertexAttrib2svARB`
- `image\gpu\glVertexAttrib2svNV`
- `image\gpu\glVertexAttrib3d`
- `image\gpu\glVertexAttrib3dARB`
- `image\gpu\glVertexAttrib3dNV`
- `image\gpu\glVertexAttrib3dv`
- `image\gpu\glVertexAttrib3dvARB`
- `image\gpu\glVertexAttrib3dvNV`
- `image\gpu\glVertexAttrib3f`
- `image\gpu\glVertexAttrib3fARB`
- `image\gpu\glVertexAttrib3fNV`
- `image\gpu\glVertexAttrib3fv`
- `image\gpu\glVertexAttrib3fvARB`
- `image\gpu\glVertexAttrib3fvNV`
- `image\gpu\glVertexAttrib3hNV`
- `image\gpu\glVertexAttrib3hvNV`
- `image\gpu\glVertexAttrib3s`
- `image\gpu\glVertexAttrib3sARB`
- `image\gpu\glVertexAttrib3sNV`
- `image\gpu\glVertexAttrib3sv`
- `image\gpu\glVertexAttrib3svARB`
- `image\gpu\glVertexAttrib3svNV`
- `image\gpu\glVertexAttrib4Nbv`
- `image\gpu\glVertexAttrib4NbvARB`
- `image\gpu\glVertexAttrib4Niv`
- `image\gpu\glVertexAttrib4NivARB`
- `image\gpu\glVertexAttrib4Nsv`
- `image\gpu\glVertexAttrib4NsvARB`
- `image\gpu\glVertexAttrib4Nub`
- `image\gpu\glVertexAttrib4NubARB`
- `image\gpu\glVertexAttrib4Nubv`
- `image\gpu\glVertexAttrib4NubvARB`
- `image\gpu\glVertexAttrib4Nuiv`
- `image\gpu\glVertexAttrib4NuivARB`
- `image\gpu\glVertexAttrib4Nusv`
- `image\gpu\glVertexAttrib4NusvARB`
- `image\gpu\glVertexAttrib4bv`
- `image\gpu\glVertexAttrib4bvARB`
- `image\gpu\glVertexAttrib4d`
- `image\gpu\glVertexAttrib4dARB`
- `image\gpu\glVertexAttrib4dNV`
- `image\gpu\glVertexAttrib4dv`
- `image\gpu\glVertexAttrib4dvARB`
- `image\gpu\glVertexAttrib4dvNV`
- `image\gpu\glVertexAttrib4f`
- `image\gpu\glVertexAttrib4fARB`
- `image\gpu\glVertexAttrib4fNV`
- `image\gpu\glVertexAttrib4fv`
- `image\gpu\glVertexAttrib4fvARB`
- `image\gpu\glVertexAttrib4fvNV`
- `image\gpu\glVertexAttrib4hNV`
- `image\gpu\glVertexAttrib4hvNV`
- `image\gpu\glVertexAttrib4iv`
- `image\gpu\glVertexAttrib4ivARB`
- `image\gpu\glVertexAttrib4s`
- `image\gpu\glVertexAttrib4sARB`
- `image\gpu\glVertexAttrib4sNV`
- `image\gpu\glVertexAttrib4sv`
- `image\gpu\glVertexAttrib4svARB`
- `image\gpu\glVertexAttrib4svNV`
- `image\gpu\glVertexAttrib4ubNV`
- `image\gpu\glVertexAttrib4ubv`
- `image\gpu\glVertexAttrib4ubvARB`
- `image\gpu\glVertexAttrib4ubvNV`
- `image\gpu\glVertexAttrib4uiv`
- `image\gpu\glVertexAttrib4uivARB`
- `image\gpu\glVertexAttrib4usv`
- `image\gpu\glVertexAttrib4usvARB`
- `image\gpu\glVertexAttribP1ui`
- `image\gpu\glVertexAttribP1uiv`
- `image\gpu\glVertexAttribP2ui`
- `image\gpu\glVertexAttribP2uiv`
- `image\gpu\glVertexAttribP3ui`
- `image\gpu\glVertexAttribP3uiv`
- `image\gpu\glVertexAttribP4ui`
- `image\gpu\glVertexAttribP4uiv`
- `image\gpu\glVertexAttribParameteriAMD`
- `image\gpu\glVertexAttribs1dvNV`
- `image\gpu\glVertexAttribs1fvNV`
- `image\gpu\glVertexAttribs1hvNV`
- `image\gpu\glVertexAttribs1svNV`
- `image\gpu\glVertexAttribs2dvNV`
- `image\gpu\glVertexAttribs2fvNV`
- `image\gpu\glVertexAttribs2hvNV`
- `image\gpu\glVertexAttribs2svNV`
- `image\gpu\glVertexAttribs3dvNV`
- `image\gpu\glVertexAttribs3fvNV`
- `image\gpu\glVertexAttribs3hvNV`
- `image\gpu\glVertexAttribs3svNV`
- `image\gpu\glVertexAttribs4dvNV`
- `image\gpu\glVertexAttribs4fvNV`
- `image\gpu\glVertexAttribs4hvNV`
- `image\gpu\glVertexAttribs4svNV`
- `image\gpu\glVertexAttribs4ubvNV`

<a id="family-vertices-vertex"></a>
### Координаты вершин

- `image\gpu\glVertexBlendARB`
- `image\gpu\glVertexBlendEnvfATI`
- `image\gpu\glVertexBlendEnviATI`
- `image\gpu\glVertexP2ui`
- `image\gpu\glVertexP2uiv`
- `image\gpu\glVertexP3ui`
- `image\gpu\glVertexP3uiv`
- `image\gpu\glVertexP4ui`
- `image\gpu\glVertexP4uiv`
- `image\gpu\glVertexStream1dATI`
- `image\gpu\glVertexStream1dvATI`
- `image\gpu\glVertexStream1fATI`
- `image\gpu\glVertexStream1fvATI`
- `image\gpu\glVertexStream1iATI`
- `image\gpu\glVertexStream1ivATI`
- `image\gpu\glVertexStream1sATI`
- `image\gpu\glVertexStream1svATI`
- `image\gpu\glVertexStream2dATI`
- `image\gpu\glVertexStream2dvATI`
- `image\gpu\glVertexStream2fATI`
- `image\gpu\glVertexStream2fvATI`
- `image\gpu\glVertexStream2iATI`
- `image\gpu\glVertexStream2ivATI`
- `image\gpu\glVertexStream2sATI`
- `image\gpu\glVertexStream2svATI`
- `image\gpu\glVertexStream3dATI`
- `image\gpu\glVertexStream3dvATI`
- `image\gpu\glVertexStream3fATI`
- `image\gpu\glVertexStream3fvATI`
- `image\gpu\glVertexStream3iATI`
- `image\gpu\glVertexStream3ivATI`
- `image\gpu\glVertexStream3sATI`
- `image\gpu\glVertexStream3svATI`
- `image\gpu\glVertexStream4dATI`
- `image\gpu\glVertexStream4dvATI`
- `image\gpu\glVertexStream4fATI`
- `image\gpu\glVertexStream4fvATI`
- `image\gpu\glVertexStream4iATI`
- `image\gpu\glVertexStream4ivATI`
- `image\gpu\glVertexStream4sATI`
- `image\gpu\glVertexStream4svATI`
- `image\gpu\glVertexWeightfEXT`
- `image\gpu\glVertexWeightfvEXT`
- `image\gpu\glVertexWeighthNV`
- `image\gpu\glVertexWeighthvNV`

<a id="family-vertices-weights"></a>
### Весовые коэффициенты

- `image\gpu\glWeightbvARB`
- `image\gpu\glWeightdvARB`
- `image\gpu\glWeightfvARB`
- `image\gpu\glWeightivARB`
- `image\gpu\glWeightsvARB`
- `image\gpu\glWeightubvARB`
- `image\gpu\glWeightuivARB`
- `image\gpu\glWeightusvARB`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
