# Вершины и атрибуты — 1

Вершины и атрибуты — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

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

- `image\gpu\SDL_DrawGPUIndexedPrimitives` — Нарисовать данные с текущим графическим состоянием, индексным буфером и множественными экземплярами.
- `image\gpu\SDL_DrawGPUIndexedPrimitivesIndirect` — Нарисовать данные с текущим графическим состоянием, индексным буфером и параметрами из буфера.
- `image\gpu\SDL_DrawGPUPrimitives` — Нарисовать данные с текущим графическим состоянием.
- `image\gpu\SDL_DrawGPUPrimitivesIndirect` — Нарисовать данные с текущим графическим состоянием и параметрами из буфера.
- `image\gpu\glArrayElement`
- `image\gpu\glArrayElementEXT`
- `image\gpu\glDrawElementsBaseVertex`
- `image\gpu\glDrawElementsBaseVertexEXT`
- `image\gpu\glDrawElementsBaseVertexOES`
- `image\gpu\glDrawElementsInstancedBaseVertex`
- `image\gpu\glDrawElementsInstancedBaseVertexBaseInstance`
- `image\gpu\glDrawElementsInstancedBaseVertexBaseInstanceEXT`
- `image\gpu\glDrawElementsInstancedBaseVertexEXT`
- `image\gpu\glDrawElementsInstancedBaseVertexOES`
- `image\gpu\glDrawRangeElementsBaseVertex`
- `image\gpu\glDrawRangeElementsBaseVertexEXT`
- `image\gpu\glDrawRangeElementsBaseVertexOES`
- `image\gpu\glMultiDrawElementsBaseVertex`
- `image\gpu\glMultiDrawElementsBaseVertexEXT`

<a id="family-vertices-layout"></a>
### Массивы и раскладка атрибутов

- `image\gpu\glArrayObjectATI`
- `image\gpu\glBindAttribLocation`
- `image\gpu\glBindAttribLocationARB`
- `image\gpu\glBindVertexArray`
- `image\gpu\glBindVertexArrayAPPLE`
- `image\gpu\glBindVertexArrayOES`
- `image\gpu\glBinormalPointerEXT`
- `image\gpu\glColorPointer`
- `image\gpu\glColorPointerEXT`
- `image\gpu\glColorPointerListIBM`
- `image\gpu\glColorPointervINTEL`
- `image\gpu\glCreateVertexArrays`
- `image\gpu\glDeleteVertexArrays`
- `image\gpu\glDeleteVertexArraysAPPLE`
- `image\gpu\glDeleteVertexArraysOES`
- `image\gpu\glDisableVertexArrayAttrib`
- `image\gpu\glDisableVertexArrayAttribEXT`
- `image\gpu\glDisableVertexArrayEXT`
- `image\gpu\glDisableVertexAttribAPPLE`
- `image\gpu\glDisableVertexAttribArray`
- `image\gpu\glDisableVertexAttribArrayARB`
- `image\gpu\glEdgeFlagFormatNV`
- `image\gpu\glEdgeFlagPointer`
- `image\gpu\glEdgeFlagPointerEXT`
- `image\gpu\glEdgeFlagPointerListIBM`
- `image\gpu\glElementPointerAPPLE`
- `image\gpu\glElementPointerATI`
- `image\gpu\glEnableVertexArrayAttrib`
- `image\gpu\glEnableVertexArrayAttribEXT`
- `image\gpu\glEnableVertexArrayEXT`
- `image\gpu\glEnableVertexAttribAPPLE`
- `image\gpu\glEnableVertexAttribArray`
- `image\gpu\glEnableVertexAttribArrayARB`
- `image\gpu\glFogCoordPointer`
- `image\gpu\glFogCoordPointerEXT`
- `image\gpu\glFogCoordPointerListIBM`
- `image\gpu\glGenVertexArrays`
- `image\gpu\glGenVertexArraysAPPLE`
- `image\gpu\glGenVertexArraysOES`
- `image\gpu\glGetActiveAttrib`
- `image\gpu\glGetActiveAttribARB`
- `image\gpu\glGetArrayObjectfvATI`
- `image\gpu\glGetArrayObjectivATI`
- `image\gpu\glGetAttribLocation`
- `image\gpu\glGetAttribLocationARB`
- `image\gpu\glGetMapAttribParameterfvNV`
- `image\gpu\glGetMapAttribParameterivNV`
- `image\gpu\glGetPointerIndexedvEXT`
- `image\gpu\glGetPointeri_vEXT`
- `image\gpu\glGetPointerv`
- `image\gpu\glGetPointervEXT`
- `image\gpu\glGetPointervKHR`
- `image\gpu\glGetVertexArrayIndexed64iv`
- `image\gpu\glGetVertexArrayIndexediv`
- `image\gpu\glGetVertexArrayIntegeri_vEXT`
- `image\gpu\glGetVertexArrayIntegervEXT`
- `image\gpu\glGetVertexArrayPointeri_vEXT`
- `image\gpu\glGetVertexArrayPointervEXT`
- `image\gpu\glGetVertexArrayiv`
- `image\gpu\glGetVertexAttribArrayObjectfvATI`
- `image\gpu\glGetVertexAttribArrayObjectivATI`
- `image\gpu\glGetVertexAttribIiv`
- `image\gpu\glGetVertexAttribIivEXT`
- `image\gpu\glGetVertexAttribIuiv`
- `image\gpu\glGetVertexAttribIuivEXT`
- `image\gpu\glGetVertexAttribLdv`
- `image\gpu\glGetVertexAttribLdvEXT`
- `image\gpu\glGetVertexAttribLi64vNV`
- `image\gpu\glGetVertexAttribLui64vARB`
- `image\gpu\glGetVertexAttribLui64vNV`
- `image\gpu\glGetVertexAttribPointerv`
- `image\gpu\glGetVertexAttribPointervARB`
- `image\gpu\glGetVertexAttribPointervNV`
- `image\gpu\glGetVertexAttribdv`
- `image\gpu\glGetVertexAttribdvARB`
- `image\gpu\glGetVertexAttribdvNV`
- `image\gpu\glGetVertexAttribfv`
- `image\gpu\glGetVertexAttribfvARB`
- `image\gpu\glGetVertexAttribfvNV`
- `image\gpu\glGetVertexAttribiv`
- `image\gpu\glGetVertexAttribivARB`
- `image\gpu\glGetVertexAttribivNV`
- `image\gpu\glIndexFormatNV`
- `image\gpu\glIndexPointer`
- `image\gpu\glIndexPointerEXT`
- `image\gpu\glIndexPointerListIBM`
- `image\gpu\glInterleavedArrays`
- `image\gpu\glIsVertexArray`
- `image\gpu\glIsVertexArrayAPPLE`
- `image\gpu\glIsVertexArrayOES`
- `image\gpu\glIsVertexAttribEnabledAPPLE`
- `image\gpu\glLockArraysEXT`
- `image\gpu\glMatrixIndexPointerARB`
- `image\gpu\glNormalFormatNV`
- `image\gpu\glNormalPointer`
- `image\gpu\glNormalPointerEXT`
- `image\gpu\glNormalPointerListIBM`
- `image\gpu\glNormalPointervINTEL`
- `image\gpu\glReplacementCodePointerSUN`
- `image\gpu\glReplacementCodeuiSUN`
- `image\gpu\glSecondaryColorPointer`
- `image\gpu\glSecondaryColorPointerEXT`
- `image\gpu\glSecondaryColorPointerListIBM`
- `image\gpu\glTangent3bEXT`
- `image\gpu\glTangent3bvEXT`
- `image\gpu\glTangent3dEXT`
- `image\gpu\glTangent3dvEXT`
- `image\gpu\glTangent3fEXT`
- `image\gpu\glTangent3fvEXT`
- `image\gpu\glTangent3iEXT`
- `image\gpu\glTangent3ivEXT`
- `image\gpu\glTangent3sEXT`
- `image\gpu\glTangent3svEXT`
- `image\gpu\glTangentPointerEXT`
- `image\gpu\glUnlockArraysEXT`
- `image\gpu\glVertexArrayAttribBinding`
- `image\gpu\glVertexArrayAttribFormat`
- `image\gpu\glVertexArrayAttribIFormat`
- `image\gpu\glVertexArrayAttribLFormat`
- `image\gpu\glVertexArrayBindingDivisor`
- `image\gpu\glVertexArrayColorOffsetEXT`
- `image\gpu\glVertexArrayEdgeFlagOffsetEXT`
- `image\gpu\glVertexArrayFogCoordOffsetEXT`
- `image\gpu\glVertexArrayIndexOffsetEXT`
- `image\gpu\glVertexArrayNormalOffsetEXT`
- `image\gpu\glVertexArrayParameteriAPPLE`
- `image\gpu\glVertexArrayRangeAPPLE`
- `image\gpu\glVertexArrayRangeNV`
- `image\gpu\glVertexArraySecondaryColorOffsetEXT`
- `image\gpu\glVertexArrayVertexAttribBindingEXT`
- `image\gpu\glVertexArrayVertexAttribDivisorEXT`
- `image\gpu\glVertexArrayVertexAttribFormatEXT`
- `image\gpu\glVertexArrayVertexAttribIFormatEXT`
- `image\gpu\glVertexArrayVertexAttribIOffsetEXT`
- `image\gpu\glVertexArrayVertexAttribLFormatEXT`
- `image\gpu\glVertexArrayVertexAttribLOffsetEXT`
- `image\gpu\glVertexArrayVertexAttribOffsetEXT`
- `image\gpu\glVertexArrayVertexBindingDivisorEXT`
- `image\gpu\glVertexArrayVertexOffsetEXT`

<a id="family-vertices-attributes"></a>
### Значения атрибутов вершины

- `image\gpu\glMapVertexAttrib1dAPPLE`
- `image\gpu\glMapVertexAttrib1fAPPLE`
- `image\gpu\glMapVertexAttrib2dAPPLE`
- `image\gpu\glMapVertexAttrib2fAPPLE`
- `image\gpu\glVertexAttrib1d`
- `image\gpu\glVertexAttrib1dARB`
- `image\gpu\glVertexAttrib1dNV`

<a id="family-vertices-vertex"></a>
### Координаты вершин

- `image\gpu\glClientActiveVertexStreamATI`
- `image\gpu\glColor3fVertex3fSUN`
- `image\gpu\glColor3fVertex3fvSUN`
- `image\gpu\glColor4fNormal3fVertex3fSUN`
- `image\gpu\glColor4fNormal3fVertex3fvSUN`
- `image\gpu\glColor4ubVertex2fSUN`
- `image\gpu\glColor4ubVertex2fvSUN`
- `image\gpu\glColor4ubVertex3fSUN`
- `image\gpu\glColor4ubVertex3fvSUN`
- `image\gpu\glNormal3fVertex3fSUN`
- `image\gpu\glNormal3fVertex3fvSUN`
- `image\gpu\glProvokingVertex`
- `image\gpu\glProvokingVertexEXT`
- `image\gpu\glReplacementCodeuiColor3fVertex3fSUN`
- `image\gpu\glReplacementCodeuiColor3fVertex3fvSUN`
- `image\gpu\glReplacementCodeuiColor4fNormal3fVertex3fSUN`
- `image\gpu\glReplacementCodeuiColor4fNormal3fVertex3fvSUN`
- `image\gpu\glReplacementCodeuiColor4ubVertex3fSUN`
- `image\gpu\glReplacementCodeuiColor4ubVertex3fvSUN`
- `image\gpu\glReplacementCodeuiNormal3fVertex3fSUN`
- `image\gpu\glReplacementCodeuiNormal3fVertex3fvSUN`
- `image\gpu\glReplacementCodeuiVertex3fSUN`
- `image\gpu\glReplacementCodeuiVertex3fvSUN`
- `image\gpu\glVertex2bOES`
- `image\gpu\glVertex2bvOES`
- `image\gpu\glVertex2d`
- `image\gpu\glVertex2dv`
- `image\gpu\glVertex2f`
- `image\gpu\glVertex2fv`
- `image\gpu\glVertex2hNV`
- `image\gpu\glVertex2hvNV`
- `image\gpu\glVertex2i`
- `image\gpu\glVertex2iv`
- `image\gpu\glVertex2s`
- `image\gpu\glVertex2sv`
- `image\gpu\glVertex2xOES`
- `image\gpu\glVertex2xvOES`
- `image\gpu\glVertex3bOES`
- `image\gpu\glVertex3bvOES`
- `image\gpu\glVertex3d`
- `image\gpu\glVertex3dv`
- `image\gpu\glVertex3f`
- `image\gpu\glVertex3fv`
- `image\gpu\glVertex3hNV`
- `image\gpu\glVertex3hvNV`
- `image\gpu\glVertex3i`
- `image\gpu\glVertex3iv`
- `image\gpu\glVertex3s`
- `image\gpu\glVertex3sv`
- `image\gpu\glVertex3xOES`
- `image\gpu\glVertex3xvOES`
- `image\gpu\glVertex4bOES`
- `image\gpu\glVertex4bvOES`
- `image\gpu\glVertex4d`
- `image\gpu\glVertex4dv`
- `image\gpu\glVertex4f`
- `image\gpu\glVertex4fv`
- `image\gpu\glVertex4hNV`
- `image\gpu\glVertex4hvNV`
- `image\gpu\glVertex4i`
- `image\gpu\glVertex4iv`
- `image\gpu\glVertex4s`
- `image\gpu\glVertex4sv`
- `image\gpu\glVertex4xOES`
- `image\gpu\glVertex4xvOES`

<a id="family-vertices-directions"></a>
### Нормали и бинормали

- `image\gpu\glBinormal3bEXT`
- `image\gpu\glBinormal3bvEXT`
- `image\gpu\glBinormal3dEXT`
- `image\gpu\glBinormal3dvEXT`
- `image\gpu\glBinormal3fEXT`
- `image\gpu\glBinormal3fvEXT`
- `image\gpu\glBinormal3iEXT`
- `image\gpu\glBinormal3ivEXT`
- `image\gpu\glBinormal3sEXT`
- `image\gpu\glBinormal3svEXT`
- `image\gpu\glNormal3b`
- `image\gpu\glNormal3bv`
- `image\gpu\glNormal3d`
- `image\gpu\glNormal3dv`
- `image\gpu\glNormal3f`
- `image\gpu\glNormal3fv`
- `image\gpu\glNormal3hNV`
- `image\gpu\glNormal3hvNV`
- `image\gpu\glNormal3i`
- `image\gpu\glNormal3iv`
- `image\gpu\glNormal3s`
- `image\gpu\glNormal3sv`
- `image\gpu\glNormal3xOES`
- `image\gpu\glNormal3xvOES`
- `image\gpu\glNormalP3ui`
- `image\gpu\glNormalP3uiv`
- `image\gpu\glNormalStream3bATI`
- `image\gpu\glNormalStream3bvATI`
- `image\gpu\glNormalStream3dATI`
- `image\gpu\glNormalStream3dvATI`
- `image\gpu\glNormalStream3fATI`
- `image\gpu\glNormalStream3fvATI`
- `image\gpu\glNormalStream3iATI`
- `image\gpu\glNormalStream3ivATI`
- `image\gpu\glNormalStream3sATI`
- `image\gpu\glNormalStream3svATI`

<a id="family-vertices-indices"></a>
### Индексы цвета

- `image\gpu\glIndexFuncEXT`
- `image\gpu\glIndexMask`
- `image\gpu\glIndexMaterialEXT`
- `image\gpu\glIndexd`
- `image\gpu\glIndexdv`
- `image\gpu\glIndexf`
- `image\gpu\glIndexfv`
- `image\gpu\glIndexi`
- `image\gpu\glIndexiv`
- `image\gpu\glIndexs`
- `image\gpu\glIndexsv`
- `image\gpu\glIndexub`
- `image\gpu\glIndexubv`
- `image\gpu\glIndexxOES`
- `image\gpu\glIndexxvOES`

<a id="family-vertices-primitive"></a>
### Границы и перезапуск примитивов

- `image\gpu\glEdgeFlag`
- `image\gpu\glEdgeFlagv`
- `image\gpu\glPrimitiveBoundingBoxARB`
- `image\gpu\glPrimitiveBoundingBoxEXT`
- `image\gpu\glPrimitiveBoundingBoxOES`
- `image\gpu\glPrimitiveRestartIndex`
- `image\gpu\glPrimitiveRestartIndexNV`
- `image\gpu\glPrimitiveRestartNV`
- `image\gpu\glReplacementCodeubSUN`
- `image\gpu\glReplacementCodeubvSUN`
- `image\gpu\glReplacementCodeuivSUN`
- `image\gpu\glReplacementCodeusSUN`
- `image\gpu\glReplacementCodeusvSUN`

<a id="family-vertices-saved-state"></a>
### Сохранение и восстановление атрибутов

- `image\gpu\glClientAttribDefaultEXT`
- `image\gpu\glPopAttrib`
- `image\gpu\glPopClientAttrib`
- `image\gpu\glPushAttrib`
- `image\gpu\glPushClientAttrib`
- `image\gpu\glPushClientAttribDefaultEXT`

<a id="family-vertices-immediate"></a>
### Вершины с цветом и текстурными координатами

- `image\gpu\sgl_v2f`
- `image\gpu\sgl_v2f_c1i`
- `image\gpu\sgl_v2f_c3b`
- `image\gpu\sgl_v2f_c3f`
- `image\gpu\sgl_v2f_c4b`
- `image\gpu\sgl_v2f_c4f`
- `image\gpu\sgl_v2f_t2f`
- `image\gpu\sgl_v2f_t2f_c1i`
- `image\gpu\sgl_v2f_t2f_c3b`
- `image\gpu\sgl_v2f_t2f_c3f`
- `image\gpu\sgl_v2f_t2f_c4b`
- `image\gpu\sgl_v2f_t2f_c4f`
- `image\gpu\sgl_v3f`
- `image\gpu\sgl_v3f_c1i`
- `image\gpu\sgl_v3f_c3b`
- `image\gpu\sgl_v3f_c3f`
- `image\gpu\sgl_v3f_c4b`
- `image\gpu\sgl_v3f_c4f`
- `image\gpu\sgl_v3f_t2f`
- `image\gpu\sgl_v3f_t2f_c1i`
- `image\gpu\sgl_v3f_t2f_c3b`
- `image\gpu\sgl_v3f_t2f_c3f`
- `image\gpu\sgl_v3f_t2f_c4b`
- `image\gpu\sgl_v3f_t2f_c4f`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
