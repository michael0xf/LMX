# Рисование и dispatch — 1

Рисование и dispatch — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-drawing"></a>
## Рисование и dispatch

Команда рисования использует подготовленные вершины, программу, ресурсы и состояние. Индексные формы читают порядок вершин из отдельного буфера; indirect-формы получают параметры команды из памяти. Dispatch запускает вычислительные группы.

Обычный метод LMX вычисляет число групп при groupSize > 0. Для 1000 элементов при размере группы 64 получается 16 групп; шейдер обрабатывает только индексы меньше count.

```lmx
DispatchSize:
    size_t: count 1000
    size_t: groupSize 64
    return: size_t
    groups:
        size_t: full count / groupSize
        if: count % groupSize != 0
            return: full + 1
        return: full
```

<a id="family-drawing-pipeline"></a>
### Подготовка pipeline

- `image\gpu\SDL_BindGPUComputePipeline` — Привязать вычислительный конвейер к командному буферу для запуска вычислений.
- `image\gpu\SDL_BindGPUGraphicsPipeline` — Привязать графический конвейер к этапу отрисовки.
- `image\gpu\SDL_ComposeCustomBlendMode` — Составить пользовательский режим смешивания для отрисовки.
- `image\gpu\SDL_CreateGPUComputePipeline` — Создать вычислительный конвейер.
- `image\gpu\SDL_CreateGPUGraphicsPipeline` — Создать графический конвейер.
- `image\gpu\SDL_CreateGPURenderState` — Создать пользовательское состояние отрисовки GPU.
- `image\gpu\SDL_CreateGPURenderer` — Создать контекст двумерной отрисовки на GPU.
- `image\gpu\SDL_CreateSoftwareRenderer` — Создать контекст программной двумерной отрисовки на поверхности.
- `image\gpu\SDL_DestroyGPURenderState` — Уничтожить пользовательское состояние отрисовки GPU.
- `image\gpu\SDL_GetRenderDrawBlendMode` — Получить режим смешивания при рисовании.
- `image\gpu\SDL_ReleaseGPUComputePipeline` — Освободить вычислительный конвейер после завершения использующих его операций.
- `image\gpu\SDL_ReleaseGPUGraphicsPipeline` — Освободить графический конвейер после завершения использующих его операций.
- `image\gpu\SDL_SetGPURenderState` — Задать пользовательское состояние рендеринга GPU.
- `image\gpu\SDL_SetRenderDrawBlendMode` — Задать режим смешивания для рисования.
- `image\gpu\scb_apply_pipeline`

<a id="family-drawing-compute"></a>
### Вычисления и копирование

- `image\gpu\SDL_BeginGPUComputePass` — Начать этап вычислений в командном буфере.
- `image\gpu\SDL_BeginGPUCopyPass` — Начать этап копирования в командном буфере.
- `image\gpu\SDL_DispatchGPUCompute`
- `image\gpu\SDL_DispatchGPUComputeIndirect` — Запустить вычисления с параметрами из буфера.
- `image\gpu\SDL_EndGPUComputePass` — Завершить текущий этап вычислений.
- `image\gpu\SDL_EndGPUCopyPass` — Завершить текущий этап копирования.
- `image\gpu\glDispatchCompute`
- `image\gpu\glDispatchComputeGroupSizeARB`
- `image\gpu\glDispatchComputeIndirect`
- `image\gpu\scb_dispatch`
- `image\gpu\scb_dispatch_indirect`

<a id="family-drawing-indirect"></a>
### Indirect-команды

- `image\gpu\glDrawArraysIndirect`
- `image\gpu\glDrawElementsIndirect`
- `image\gpu\glDrawMeshTasksIndirectNV`
- `image\gpu\glMultiDrawArraysIndirect`
- `image\gpu\glMultiDrawArraysIndirectAMD`
- `image\gpu\glMultiDrawArraysIndirectBindlessCountNV`
- `image\gpu\glMultiDrawArraysIndirectBindlessNV`
- `image\gpu\glMultiDrawArraysIndirectCount`
- `image\gpu\glMultiDrawArraysIndirectCountARB`
- `image\gpu\glMultiDrawArraysIndirectEXT`
- `image\gpu\glMultiDrawElementsIndirect`
- `image\gpu\glMultiDrawElementsIndirectAMD`
- `image\gpu\glMultiDrawElementsIndirectBindlessCountNV`
- `image\gpu\glMultiDrawElementsIndirectBindlessNV`
- `image\gpu\glMultiDrawElementsIndirectCount`
- `image\gpu\glMultiDrawElementsIndirectCountARB`
- `image\gpu\glMultiDrawElementsIndirectEXT`
- `image\gpu\glMultiDrawMeshTasksIndirectCountNV`
- `image\gpu\glMultiDrawMeshTasksIndirectNV`
- `image\gpu\scb_draw_indirect`

<a id="family-drawing-geometry"></a>
### Геометрия и рисование

- `image\gpu\SDL_ConvertEventToRenderCoordinates` — Преобразовать координаты события в координаты отрисовки.
- `image\gpu\SDL_GDKSuspendGPU`
- `image\gpu\SDL_GetCurrentRenderOutputSize` — Получить текущий размер вывода контекста отрисовки в пикселях.
- `image\gpu\SDL_GetRenderClipRect` — Получить прямоугольник отсечения для текущей цели отрисовки.
- `image\gpu\SDL_GetRenderColorScale` — Получить цветовой масштаб операций отрисовки.
- `image\gpu\SDL_GetRenderDrawColor` — Получить цвет рисования прямоугольников, линий и очистки.
- `image\gpu\SDL_GetRenderDrawColorFloat` — Получить цвет рисования прямоугольников, линий и очистки.
- `image\gpu\SDL_GetRenderLogicalPresentation` — Получить логическое разрешение и режим показа результатов отрисовки.
- `image\gpu\SDL_GetRenderLogicalPresentationRect` — Получить итоговый прямоугольник показа результатов отрисовки.
- `image\gpu\SDL_GetRenderOutputSize` — Получить размер вывода контекста отрисовки в пикселях.
- `image\gpu\SDL_GetRenderSafeArea` — Получить безопасную для отрисовки область внутри текущего окна просмотра.
- `image\gpu\SDL_GetRenderScale` — Получить масштаб рисования текущей цели.
- `image\gpu\SDL_GetRenderViewport` — Получить область рисования текущей цели.
- `image\gpu\SDL_RenderClear` — Очистить текущую цель отрисовки цветом рисования.
- `image\gpu\SDL_RenderClipEnabled` — Проверить, включено ли отсечение на указанной цели отрисовки.
- `image\gpu\SDL_RenderFillRect` — Залить прямоугольник текущим цветом на цели отрисовки с субпиксельной точностью.
- `image\gpu\SDL_RenderFillRects` — Залить несколько прямоугольников текущим цветом на цели отрисовки с субпиксельной точностью.
- `image\gpu\SDL_RenderGeometry` — Отрисовать список треугольников с необязательной текстурой и индексами массива вершин; цвет и альфа задаются для каждой вершины, `SDL_SetTextureColorMod` и `SDL_SetTextureAlphaMod` игнорируются.
- `image\gpu\SDL_RenderGeometryRaw` — Отрисовать список треугольников с необязательной текстурой и индексами массивов вершин; цвет и альфа задаются для каждой вершины, `SDL_SetTextureColorMod` и `SDL_SetTextureAlphaMod` игнорируются.
- `image\gpu\SDL_RenderLine` — Нарисовать линию на текущей цели отрисовки с субпиксельной точностью.
- `image\gpu\SDL_RenderLines` — Нарисовать ломаную на текущей цели отрисовки с субпиксельной точностью.
- `image\gpu\SDL_RenderPoint` — Нарисовать точку на текущей цели отрисовки с субпиксельной точностью.
- `image\gpu\SDL_RenderPoints` — Нарисовать несколько точек на текущей цели отрисовки с субпиксельной точностью.
- `image\gpu\SDL_RenderPresent` — Показать на экране результат рендеринга, выполненного с предыдущего вызова.
- `image\gpu\SDL_RenderReadPixels` — Прочитать пиксели из текущей цели рендеринга.
- `image\gpu\SDL_RenderRect` — Нарисовать прямоугольник на текущей цели отрисовки с субпиксельной точностью.
- `image\gpu\SDL_RenderRects` — Нарисовать несколько прямоугольников на текущей цели отрисовки с субпиксельной точностью.
- `image\gpu\SDL_RenderViewportSet`
- `image\gpu\SDL_SetGPUBlendConstants` — Задать текущие константы смешивания в буфере команд.
- `image\gpu\SDL_SetRenderClipRect` — Задать прямоугольник отсечения для рендеринга в указанную цель.
- `image\gpu\SDL_SetRenderColorScale` — Задать цветовой масштаб рендеринга.
- `image\gpu\SDL_SetRenderDrawColor` — Задать цвет рисования.
- `image\gpu\SDL_SetRenderDrawColorFloat` — Задать цвет рисования прямоугольников, линий и очистки.
- `image\gpu\SDL_SetRenderLogicalPresentation` — Задать независимое от устройства разрешение и режим показа рендеринга.
- `image\gpu\SDL_SetRenderScale` — Задать масштаб рисования в текущей цели рендеринга.
- `image\gpu\SDL_SetRenderViewport` — Задать область рисования в текущей цели рендеринга.
- `image\gpu\glBlendColor`
- `image\gpu\glBlendColorEXT`
- `image\gpu\glBlendColorxOES`
- `image\gpu\glBlendEquation`
- `image\gpu\glBlendEquationEXT`
- `image\gpu\glBlendEquationIndexedAMD`
- `image\gpu\glBlendEquationSeparate`
- `image\gpu\glBlendEquationSeparateEXT`
- `image\gpu\glBlendEquationSeparateIndexedAMD`
- `image\gpu\glBlendEquationSeparatei`
- `image\gpu\glBlendEquationSeparateiARB`
- `image\gpu\glBlendEquationSeparateiEXT`
- `image\gpu\glBlendEquationSeparateiOES`
- `image\gpu\glBlendEquationi`
- `image\gpu\glBlendEquationiARB`
- `image\gpu\glBlendEquationiEXT`
- `image\gpu\glBlendEquationiOES`
- `image\gpu\glBlendFunc`
- `image\gpu\glBlendFuncIndexedAMD`
- `image\gpu\glBlendFuncSeparate`
- `image\gpu\glBlendFuncSeparateEXT`
- `image\gpu\glBlendFuncSeparateINGR`
- `image\gpu\glBlendFuncSeparateIndexedAMD`
- `image\gpu\glBlendFuncSeparatei`
- `image\gpu\glBlendFuncSeparateiARB`
- `image\gpu\glBlendFuncSeparateiEXT`
- `image\gpu\glBlendFuncSeparateiOES`
- `image\gpu\glBlendFunci`
- `image\gpu\glBlendFunciARB`
- `image\gpu\glBlendFunciEXT`
- `image\gpu\glBlendFunciOES`
- `image\gpu\glBlendParameteriNV`
- `image\gpu\glDrawArrays`
- `image\gpu\glDrawArraysEXT`
- `image\gpu\glDrawArraysInstanced`
- `image\gpu\glDrawArraysInstancedANGLE`
- `image\gpu\glDrawArraysInstancedARB`
- `image\gpu\glDrawArraysInstancedBaseInstance`
- `image\gpu\glDrawArraysInstancedBaseInstanceEXT`
- `image\gpu\glDrawArraysInstancedEXT`
- `image\gpu\glDrawArraysInstancedNV`
- `image\gpu\glDrawCommandsAddressNV`
- `image\gpu\glDrawCommandsNV`
- `image\gpu\glDrawCommandsStatesAddressNV`
- `image\gpu\glDrawCommandsStatesNV`
- `image\gpu\glDrawElementArrayAPPLE`
- `image\gpu\glDrawElementArrayATI`
- `image\gpu\glDrawElements`
- `image\gpu\glDrawElementsInstanced`
- `image\gpu\glDrawElementsInstancedANGLE`
- `image\gpu\glDrawElementsInstancedARB`
- `image\gpu\glDrawElementsInstancedBaseInstance`
- `image\gpu\glDrawElementsInstancedBaseInstanceEXT`
- `image\gpu\glDrawElementsInstancedEXT`
- `image\gpu\glDrawElementsInstancedNV`
- `image\gpu\glDrawMeshArraysSUN`
- `image\gpu\glDrawMeshTasksNV`
- `image\gpu\glDrawPixels`
- `image\gpu\glDrawRangeElementArrayAPPLE`
- `image\gpu\glDrawRangeElementArrayATI`
- `image\gpu\glDrawRangeElements`
- `image\gpu\glDrawRangeElementsEXT`
- `image\gpu\glEndList`
- `image\gpu\glEndTilingQCOM`
- `image\gpu\glListDrawCommandsStatesClientNV`
- `image\gpu\glMultiDrawArrays`
- `image\gpu\glMultiDrawArraysEXT`
- `image\gpu\glMultiDrawElementArrayAPPLE`
- `image\gpu\glMultiDrawElements`
- `image\gpu\glMultiDrawElementsEXT`
- `image\gpu\glMultiDrawRangeElementArrayAPPLE`
- `image\gpu\glMultiModeDrawArraysIBM`
- `image\gpu\glMultiModeDrawElementsIBM`
- `image\gpu\glPointSize`
- `image\gpu\glPointSizexOES`
- `image\gpu\glRenderGpuMaskNV`
- `image\gpu\scb_draw`
- `image\gpu\scb_draw_ex`
- `image\gpu\glEnd`

<a id="family-drawing-state"></a>
### Параметры команды

- `image\gpu\glCallCommandListNV`
- `image\gpu\glCallList`
- `image\gpu\glCallLists`
- `image\gpu\glCommandListSegmentsNV`
- `image\gpu\glCompileCommandListNV`
- `image\gpu\glCreateCommandListsNV`
- `image\gpu\glDeleteCommandListsNV`
- `image\gpu\glDeleteLists`
- `image\gpu\glGenLists`
- `image\gpu\glGetListParameterfvSGIX`
- `image\gpu\glGetListParameterivSGIX`
- `image\gpu\glGetMapControlPointsNV`
- `image\gpu\glGetPathColorGenfvNV`
- `image\gpu\glGetPathColorGenivNV`
- `image\gpu\glGetPathCommandsNV`
- `image\gpu\glGetPathCoordsNV`
- `image\gpu\glGetPathDashArrayNV`
- `image\gpu\glGetPathLengthNV`
- `image\gpu\glGetPathMetricRangeNV`
- `image\gpu\glGetPathMetricsNV`
- `image\gpu\glGetPathParameterfvNV`
- `image\gpu\glGetPathParameterivNV`
- `image\gpu\glGetPathSpacingNV`
- `image\gpu\glIsCommandListNV`
- `image\gpu\glIsList`
- `image\gpu\glIsPathNV`
- `image\gpu\glIsPointInFillPathNV`
- `image\gpu\glIsPointInStrokePathNV`
- `image\gpu\glListBase`
- `image\gpu\glListParameterfSGIX`
- `image\gpu\glListParameterfvSGIX`
- `image\gpu\glListParameteriSGIX`
- `image\gpu\glListParameterivSGIX`
- `image\gpu\glNewList`
- `image\gpu\glPathStencilDepthOffsetNV`
- `image\gpu\glRectd`
- `image\gpu\glRectdv`
- `image\gpu\glRectf`
- `image\gpu\glRectfv`
- `image\gpu\glRecti`
- `image\gpu\glRectiv`
- `image\gpu\glRects`
- `image\gpu\glRectsv`
- `image\gpu\glRectxOES`
- `image\gpu\glRectxvOES`
- `image\gpu\scb_apply_scissor_rect`
- `image\gpu\scb_apply_scissor_rectf`
- `image\gpu\sg_add_commit_listener`

<a id="family-drawing-paths"></a>
### Векторные пути, заливка и обводка

- `image\gpu\glCopyPathNV`
- `image\gpu\glCoverFillPathInstancedNV`
- `image\gpu\glCoverFillPathNV`
- `image\gpu\glCoverStrokePathInstancedNV`
- `image\gpu\glCoverStrokePathNV`
- `image\gpu\glDeletePathsNV`
- `image\gpu\glGenPathsNV`
- `image\gpu\glInterpolatePathsNV`
- `image\gpu\glPathColorGenNV`
- `image\gpu\glPathCommandsNV`
- `image\gpu\glPathCoordsNV`
- `image\gpu\glPathCoverDepthFuncNV`
- `image\gpu\glPathDashArrayNV`
- `image\gpu\glPathFogGenNV`
- `image\gpu\glPathGlyphIndexArrayNV`
- `image\gpu\glPathGlyphIndexRangeNV`
- `image\gpu\glPathGlyphRangeNV`
- `image\gpu\glPathGlyphsNV`
- `image\gpu\glPathParameterfNV`
- `image\gpu\glPathParameterfvNV`
- `image\gpu\glPathParameteriNV`
- `image\gpu\glPathParameterivNV`
- `image\gpu\glPathStencilFuncNV`
- `image\gpu\glPathStringNV`
- `image\gpu\glPathSubCommandsNV`
- `image\gpu\glPathSubCoordsNV`
- `image\gpu\glPointAlongPathNV`
- `image\gpu\glStencilFillPathInstancedNV`
- `image\gpu\glStencilFillPathNV`
- `image\gpu\glStencilStrokePathInstancedNV`
- `image\gpu\glStencilStrokePathNV`
- `image\gpu\glStencilThenCoverFillPathInstancedNV`
- `image\gpu\glStencilThenCoverFillPathNV`
- `image\gpu\glStencilThenCoverStrokePathInstancedNV`
- `image\gpu\glStencilThenCoverStrokePathNV`
- `image\gpu\glTransformPathNV`
- `image\gpu\glWeightPathsNV`

<a id="family-drawing-bitmap"></a>
### Монохромные растры

- `image\gpu\glBitmap`
- `image\gpu\glBitmapxOES`

<a id="family-drawing-begin"></a>
### Начало записи примитива

- `image\gpu\glBegin`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
