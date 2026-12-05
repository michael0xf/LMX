# Рисование и dispatch — 1

Рисование и dispatch — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer`, `window` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `pip`, `graphics_pipeline`, `compute_pipeline` | Pipeline с графическими или вычислительными стадиями. |
| `createinfo`, `state` | Описание создаваемого pipeline и его состояние. |
| `cb`, `render_pass`, `compute_pass` | Контекст/командный буфер либо проход, в котором pipeline станет текущим. |
| `surface`, `blendMode`, `srcColorFactor`, `dstColorFactor`, `colorOperation`, `srcAlphaFactor`, `dstAlphaFactor`, `alphaOperation` | Поверхность/режим смешивания, коэффициенты источника и назначения и операции отдельно для цвета и alpha. |

- [`image\gpu\SDL_BindGPUComputePipeline`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43705) — Привязать вычислительный конвейер к командному буферу для запуска вычислений.
- [`image\gpu\SDL_BindGPUGraphicsPipeline`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43808) — Привязать графический конвейер к этапу отрисовки.
- [`image\gpu\SDL_ComposeCustomBlendMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44327) — Составить пользовательский режим смешивания для отрисовки.
- [`image\gpu\SDL_CreateGPUComputePipeline`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44637) — Создать вычислительный конвейер.
- [`image\gpu\SDL_CreateGPUGraphicsPipeline`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44676) — Создать графический конвейер.
- [`image\gpu\SDL_CreateGPURenderState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44689) — Создать пользовательское состояние отрисовки GPU.
- [`image\gpu\SDL_CreateGPURenderer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44702) — Создать контекст двумерной отрисовки на GPU.
- [`image\gpu\SDL_CreateSoftwareRenderer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44904) — Создать контекст программной двумерной отрисовки на поверхности.
- [`image\gpu\SDL_DestroyGPURenderState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45294) — Уничтожить пользовательское состояние отрисовки GPU.
- [`image\gpu\SDL_GetRenderDrawBlendMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49332) — Получить режим смешивания при рисовании.
- [`image\gpu\SDL_ReleaseGPUComputePipeline`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52959) — Освободить вычислительный конвейер после завершения использующих его операций.
- [`image\gpu\SDL_ReleaseGPUGraphicsPipeline`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52985) — Освободить графический конвейер после завершения использующих его операций.
- [`image\gpu\SDL_SetGPURenderState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54371) — Задать пользовательское состояние рендеринга GPU.
- [`image\gpu\SDL_SetRenderDrawBlendMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54930) — Задать режим смешивания для рисования.
- [`image\gpu\scb_apply_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4828)

<a id="family-drawing-compute"></a>
### Вычисления и копирование

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `command_buffer`, `cb`, `compute_pass`, `copy_pass` | Командный буфер или открытый вычислительный/копирующий проход. |
| `num_groups_x`, `num_groups_y`, `num_groups_z`, `groupcount_x`, `groupcount_y`, `groupcount_z` | Количество рабочих групп по каждой оси. |
| `group_size_x`, `group_size_y`, `group_size_z` | Число потоков внутри рабочей группы по каждой оси. |
| `storage_buffer_bindings`, `storage_texture_bindings`, `num_storage_buffer_bindings`, `num_storage_texture_bindings` | Доступные вычислению storage-буферы/текстуры и количество привязок каждого вида. |
| `buf`, `buffer`, `indirect`, `offset` | Буфер indirect-команды и её байтовое смещение. При indirect размеры запуска читаются из этого буфера. |

- [`image\gpu\SDL_BeginGPUComputePass`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43635) — Начать этап вычислений в командном буфере.
- [`image\gpu\SDL_BeginGPUCopyPass`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43651) — Начать этап копирования в командном буфере.
- [`image\gpu\SDL_DispatchGPUCompute`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45498)
- [`image\gpu\SDL_DispatchGPUComputeIndirect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45513) — Запустить вычисления с параметрами из буфера.
- [`image\gpu\SDL_EndGPUComputePass`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45702) — Завершить текущий этап вычислений.
- [`image\gpu\SDL_EndGPUCopyPass`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45714) — Завершить текущий этап копирования.
- [`image\gpu\glDispatchCompute`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68733)
- [`image\gpu\glDispatchComputeGroupSizeARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68747)
- [`image\gpu\glDispatchComputeIndirect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68764)
- [`image\gpu\scb_dispatch`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4935)
- [`image\gpu\scb_dispatch_indirect`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4950)

<a id="family-drawing-indirect"></a>
### Indirect-команды

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf`, `cb`, `indirect`, `offset` | Командный буфер и адрес/смещение массива indirect-команд в байтах. |
| `mode`, `type` | Вид графического примитива и тип индексов. |
| `drawcount`, `drawCount`, `maxdrawcount`, `maxDrawCount`, `primcount`, `stride` | Число команд или адрес счётчика команд, его верхняя граница и байтовый шаг записей. В вариантах *IndirectCount drawcount — смещение счётчика в parameter-buffer. |
| `vertexBufferCount` | Число описаний vertex-buffer, включённых в каждую bindless-команду. |

- [`image\gpu\glDrawArraysIndirect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68804)
- [`image\gpu\glDrawElementsIndirect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69169)
- [`image\gpu\glDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69399)
- [`image\gpu\glMultiDrawArraysIndirect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83229)
- [`image\gpu\glMultiDrawArraysIndirectAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83244)
- [`image\gpu\glMultiDrawArraysIndirectBindlessCountNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83259)
- [`image\gpu\glMultiDrawArraysIndirectBindlessNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83276)
- [`image\gpu\glMultiDrawArraysIndirectCount`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83292)
- [`image\gpu\glMultiDrawArraysIndirectCountARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83308)
- [`image\gpu\glMultiDrawArraysIndirectEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83324)
- [`image\gpu\glMultiDrawElementsIndirect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83420)
- [`image\gpu\glMultiDrawElementsIndirectAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83436)
- [`image\gpu\glMultiDrawElementsIndirectBindlessCountNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83452)
- [`image\gpu\glMultiDrawElementsIndirectBindlessNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83470)
- [`image\gpu\glMultiDrawElementsIndirectCount`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83487)
- [`image\gpu\glMultiDrawElementsIndirectCountARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83504)
- [`image\gpu\glMultiDrawElementsIndirectEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83521)
- [`image\gpu\glMultiDrawMeshTasksIndirectCountNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83537)
- [`image\gpu\glMultiDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83552)
- [`image\gpu\scb_draw_indirect`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4996)

<a id="family-drawing-geometry"></a>
### Геометрия и рисование

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `render_pass`, `cb` | Графический проход/контекст или командный буфер и слой рисования. |
| `mode`, `primitiveMode`, `first`, `base_element`, `num_elements`, `count`, `num_vertices`, `num_indices` | Вид примитива, начало и число вершин/индексов. |
| `base_vertex`, `base_instance`, `baseinstance`, `num_instances`, `instancecount` | Смещение индексов вершин, первый экземпляр и число экземпляров. |
| `indices`, `type`, `size_indices`, `start`, `end` | Массив индексов, ширина/тип индекса и диапазон используемых индексов. |
| `vertices`, `points`, `rect`, `rects`, `xy`, `uv`, `color`, `xy_stride`, `uv_stride`, `color_stride`, `texture` | Геометрия, цвет и текстурные координаты. В SDL_RenderGeometryRaw шаги массивов задаются в байтах; texture выбирает изображение. |
| `x`, `y`, `x1`, `x2`, `y1`, `y2`, `w`, `h`, `width`, `height`, `scale`, `scaleX`, `scaleY` | Координаты, размеры и масштаб рисуемой области. |
| `r`, `g`, `b`, `a`, `red`, `green`, `blue`, `alpha`, `blend_constants`, `sfactor`, `dfactor`, `sfactorAlpha`, `sfactorRGB`, `dfactorAlpha`, `dfactorRGB`, `srcAlpha`, `srcRGB`, `dstAlpha`, `dstRGB`, `modeAlpha`, `modeRGB` | Цвет/константы смешивания, коэффициенты источника/назначения и операции отдельно для RGB и alpha. |
| `buf`, `buffer`, `indirects`, `drawcount`, `primcount`, `modestride`, `sizes`, `size`, `list`, `segment`, `states`, `fbos`, `event` | Буфер или массив пакетных команд, их количество/шаг и состояния framebuffer; event получает маркер завершения расширения. |
| `src`, `dst`, `pixels`, `format`, `pname`, `value`, `mask`, `preserveMask` | Источник/назначение пикселей, формат, выбранное состояние и маски очистки/сохранения; s задаёт общее масштабирование в Sokol. |

- [`image\gpu\SDL_ConvertEventToRenderCoordinates`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44361) — Преобразовать координаты события в координаты отрисовки.
- [`image\gpu\SDL_GDKSuspendGPU`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45951)
- [`image\gpu\SDL_GetCurrentRenderOutputSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46920) — Получить текущий размер вывода контекста отрисовки в пикселях.
- [`image\gpu\SDL_GetRenderClipRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49306) — Получить прямоугольник отсечения для текущей цели отрисовки.
- [`image\gpu\SDL_GetRenderColorScale`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49319) — Получить цветовой масштаб операций отрисовки.
- [`image\gpu\SDL_GetRenderDrawColor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49345) — Получить цвет рисования прямоугольников, линий и очистки.
- [`image\gpu\SDL_GetRenderDrawColorFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49361) — Получить цвет рисования прямоугольников, линий и очистки.
- [`image\gpu\SDL_GetRenderLogicalPresentation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49389) — Получить логическое разрешение и режим показа результатов отрисовки.
- [`image\gpu\SDL_GetRenderLogicalPresentationRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49404) — Получить итоговый прямоугольник показа результатов отрисовки.
- [`image\gpu\SDL_GetRenderOutputSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49441) — Получить размер вывода контекста отрисовки в пикселях.
- [`image\gpu\SDL_GetRenderSafeArea`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49455) — Получить безопасную для отрисовки область внутри текущего окна просмотра.
- [`image\gpu\SDL_GetRenderScale`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49468) — Получить масштаб рисования текущей цели.
- [`image\gpu\SDL_GetRenderViewport`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49521) — Получить область рисования текущей цели.
- [`image\gpu\SDL_RenderClear`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53189) — Очистить текущую цель отрисовки цветом рисования.
- [`image\gpu\SDL_RenderClipEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53201) — Проверить, включено ли отсечение на указанной цели отрисовки.
- [`image\gpu\SDL_RenderFillRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53276) — Залить прямоугольник текущим цветом на цели отрисовки с субпиксельной точностью.
- [`image\gpu\SDL_RenderFillRects`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53289) — Залить несколько прямоугольников текущим цветом на цели отрисовки с субпиксельной точностью.
- [`image\gpu\SDL_RenderGeometry`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53303) — Отрисовать список треугольников с необязательной текстурой и индексами массива вершин; цвет и альфа задаются для каждой вершины, `SDL_SetTextureColorMod` и `SDL_SetTextureAlphaMod` игнорируются.
- [`image\gpu\SDL_RenderGeometryRaw`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53320) — Отрисовать список треугольников с необязательной текстурой и индексами массивов вершин; цвет и альфа задаются для каждой вершины, `SDL_SetTextureColorMod` и `SDL_SetTextureAlphaMod` игнорируются.
- [`image\gpu\SDL_RenderLine`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53343) — Нарисовать линию на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\SDL_RenderLines`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53359) — Нарисовать ломаную на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\SDL_RenderPoint`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53373) — Нарисовать точку на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\SDL_RenderPoints`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53387) — Нарисовать несколько точек на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\SDL_RenderPresent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53401) — Показать на экране результат рендеринга, выполненного с предыдущего вызова.
- [`image\gpu\SDL_RenderReadPixels`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53413) — Прочитать пиксели из текущей цели рендеринга.
- [`image\gpu\SDL_RenderRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53426) — Нарисовать прямоугольник на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\SDL_RenderRects`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53439) — Нарисовать несколько прямоугольников на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\SDL_RenderViewportSet`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53560)
- [`image\gpu\SDL_SetGPUBlendConstants`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54344) — Задать текущие константы смешивания в буфере команд.
- [`image\gpu\SDL_SetRenderClipRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54904) — Задать прямоугольник отсечения для рендеринга в указанную цель.
- [`image\gpu\SDL_SetRenderColorScale`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54917) — Задать цветовой масштаб рендеринга.
- [`image\gpu\SDL_SetRenderDrawColor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54943) — Задать цвет рисования.
- [`image\gpu\SDL_SetRenderDrawColorFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54959) — Задать цвет рисования прямоугольников, линий и очистки.
- [`image\gpu\SDL_SetRenderLogicalPresentation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54975) — Задать независимое от устройства разрешение и режим показа рендеринга.
- [`image\gpu\SDL_SetRenderScale`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54990) — Задать масштаб рисования в текущей цели рендеринга.
- [`image\gpu\SDL_SetRenderViewport`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55044) — Задать область рисования в текущей цели рендеринга.
- [`image\gpu\glBlendColor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62612)
- [`image\gpu\glBlendColorEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62627)
- [`image\gpu\glBlendColorxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62642)
- [`image\gpu\glBlendEquation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62657)
- [`image\gpu\glBlendEquationEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62669)
- [`image\gpu\glBlendEquationIndexedAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62681)
- [`image\gpu\glBlendEquationSeparate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62694)
- [`image\gpu\glBlendEquationSeparateEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62707)
- [`image\gpu\glBlendEquationSeparateIndexedAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62720)
- [`image\gpu\glBlendEquationSeparatei`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62734)
- [`image\gpu\glBlendEquationSeparateiARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62748)
- [`image\gpu\glBlendEquationSeparateiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62762)
- [`image\gpu\glBlendEquationSeparateiOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62776)
- [`image\gpu\glBlendEquationi`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62790)
- [`image\gpu\glBlendEquationiARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62803)
- [`image\gpu\glBlendEquationiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62816)
- [`image\gpu\glBlendEquationiOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62829)
- [`image\gpu\glBlendFunc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62842)
- [`image\gpu\glBlendFuncIndexedAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62855)
- [`image\gpu\glBlendFuncSeparate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62869)
- [`image\gpu\glBlendFuncSeparateEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62884)
- [`image\gpu\glBlendFuncSeparateINGR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62899)
- [`image\gpu\glBlendFuncSeparateIndexedAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62914)
- [`image\gpu\glBlendFuncSeparatei`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62930)
- [`image\gpu\glBlendFuncSeparateiARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62946)
- [`image\gpu\glBlendFuncSeparateiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62962)
- [`image\gpu\glBlendFuncSeparateiOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62978)
- [`image\gpu\glBlendFunci`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62994)
- [`image\gpu\glBlendFunciARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63008)
- [`image\gpu\glBlendFunciEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63022)
- [`image\gpu\glBlendFunciOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63036)
- [`image\gpu\glBlendParameteriNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63050)
- [`image\gpu\glDrawArrays`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68776)
- [`image\gpu\glDrawArraysEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68790)
- [`image\gpu\glDrawArraysInstanced`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68817)
- [`image\gpu\glDrawArraysInstancedANGLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68832)
- [`image\gpu\glDrawArraysInstancedARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68847)
- [`image\gpu\glDrawArraysInstancedBaseInstance`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68862)
- [`image\gpu\glDrawArraysInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68878)
- [`image\gpu\glDrawArraysInstancedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68894)
- [`image\gpu\glDrawArraysInstancedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68909)
- [`image\gpu\glDrawCommandsAddressNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69015)
- [`image\gpu\glDrawCommandsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69030)
- [`image\gpu\glDrawCommandsStatesAddressNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69046)
- [`image\gpu\glDrawCommandsStatesNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69062)
- [`image\gpu\glDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69079)
- [`image\gpu\glDrawElementArrayATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69093)
- [`image\gpu\glDrawElements`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69106)
- [`image\gpu\glDrawElementsInstanced`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69183)
- [`image\gpu\glDrawElementsInstancedANGLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69199)
- [`image\gpu\glDrawElementsInstancedARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69215)
- [`image\gpu\glDrawElementsInstancedBaseInstance`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69231)
- [`image\gpu\glDrawElementsInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69248)
- [`image\gpu\glDrawElementsInstancedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69352)
- [`image\gpu\glDrawElementsInstancedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69368)
- [`image\gpu\glDrawMeshArraysSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69384)
- [`image\gpu\glDrawMeshTasksNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69411)
- [`image\gpu\glDrawPixels`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69424)
- [`image\gpu\glDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69440)
- [`image\gpu\glDrawRangeElementArrayATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69456)
- [`image\gpu\glDrawRangeElements`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69471)
- [`image\gpu\glDrawRangeElementsEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69542)
- [`image\gpu\glEndList`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70126)
- [`image\gpu\glEndTilingQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70221)
- [`image\gpu\glListDrawCommandsStatesClientNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81589)
- [`image\gpu\glMultiDrawArrays`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83199)
- [`image\gpu\glMultiDrawArraysEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83214)
- [`image\gpu\glMultiDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83339)
- [`image\gpu\glMultiDrawElements`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83354)
- [`image\gpu\glMultiDrawElementsEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83404)
- [`image\gpu\glMultiDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83566)
- [`image\gpu\glMultiModeDrawArraysIBM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83583)
- [`image\gpu\glMultiModeDrawElementsIBM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83599)
- [`image\gpu\glPointSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87917)
- [`image\gpu\glPointSizexOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87929)
- [`image\gpu\glRenderGpuMaskNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92087)
- [`image\gpu\scb_draw`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4964)
- [`image\gpu\scb_draw_ex`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4979)
- [`image\gpu\glEnd`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70071)

<a id="family-drawing-state"></a>
### Параметры команды

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ustride`, `vstride`, `packed` | У GetMapControlPointsNV — шаги выходных контрольных точек в байтах и выбор плотного размещения через packed. |
| `cb`, `listener` | Командный буфер и обработчик уведомления о завершении commit. |
| `x`, `y`, `x1`, `x2`, `y1`, `y2`, `width`, `height`, `origin_top_left` | Координаты/размеры прямоугольника и положение начала координат. |
| `path`, `firstPathName`, `paths`, `pathBase`, `pathNameType`, `pathListMode`, `numPaths` | Путь или список путей, формат их имён, базовое смещение и число путей. |
| `commands`, `coords`, `points`, `type` | Команды пути и координаты, представление компонентов или упакованное значение. |
| `numSegments`, `startSegment`, `segments`, `dashArray`, `n`, `range`, `list`, `lists`, `base` | Диапазон сегментов пути, массив штрихов либо список display-list и его длина/база. |
| `metricQueryMask`, `metrics`, `stride`, `returnedSpacing`, `advanceScale`, `kerningScale`, `transformType` | Маска метрик глифов, выходные метрики с байтовым шагом и интервалы размещения; коэффициенты задают advance и kerning. |
| `target`, `pname`, `param`, `params`, `value`, `mask`, `index`, `color`, `mode`, `factor`, `units`, `v1`, `v2` | Выбранное свойство команды/пути и его значение; маски/цвет задают рисование, u/v-параметры — сетку evaluator. |

- [`image\gpu\glCallCommandListNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63366)
- [`image\gpu\glCallList`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63378)
- [`image\gpu\glCallLists`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63390)
- [`image\gpu\glCommandListSegmentsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65314)
- [`image\gpu\glCompileCommandListNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65327)
- [`image\gpu\glCreateCommandListsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67104)
- [`image\gpu\glDeleteCommandListsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67724)
- [`image\gpu\glDeleteLists`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67801)
- [`image\gpu\glGenLists`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72261)
- [`image\gpu\glGetListParameterfvSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74677)
- [`image\gpu\glGetListParameterivSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74691)
- [`image\gpu\glGetMapControlPointsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74777)
- [`image\gpu\glGetPathColorGenfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75779)
- [`image\gpu\glGetPathColorGenivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75793)
- [`image\gpu\glGetPathCommandsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75807)
- [`image\gpu\glGetPathCoordsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75820)
- [`image\gpu\glGetPathDashArrayNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75833)
- [`image\gpu\glGetPathLengthNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75846)
- [`image\gpu\glGetPathMetricRangeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75860)
- [`image\gpu\glGetPathMetricsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75876)
- [`image\gpu\glGetPathParameterfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75894)
- [`image\gpu\glGetPathParameterivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75908)
- [`image\gpu\glGetPathSpacingNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75922)
- [`image\gpu\glIsCommandListNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80657)
- [`image\gpu\glIsList`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80818)
- [`image\gpu\glIsPathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80904)
- [`image\gpu\glIsPointInFillPathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80916)
- [`image\gpu\glIsPointInStrokePathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80931)
- [`image\gpu\glListBase`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81577)
- [`image\gpu\glListParameterfSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81607)
- [`image\gpu\glListParameterfvSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81621)
- [`image\gpu\glListParameteriSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81635)
- [`image\gpu\glListParameterivSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81649)
- [`image\gpu\glNewList`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86355)
- [`image\gpu\glPathStencilDepthOffsetNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87321)
- [`image\gpu\glRectd`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91911)
- [`image\gpu\glRectdv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91926)
- [`image\gpu\glRectf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91939)
- [`image\gpu\glRectfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91954)
- [`image\gpu\glRecti`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91967)
- [`image\gpu\glRectiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91982)
- [`image\gpu\glRects`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91995)
- [`image\gpu\glRectsv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92010)
- [`image\gpu\glRectxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92023)
- [`image\gpu\glRectxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92038)
- [`image\gpu\scb_apply_scissor_rect`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4841)
- [`image\gpu\scb_apply_scissor_rectf`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4858)
- [`image\gpu\sg_add_commit_listener`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5831)

<a id="family-drawing-paths"></a>
### Векторные пути, заливка и обводка

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `path`, `paths`, `pathA`, `pathB`, `srcPath`, `resultPath`, `firstPathName`, `pathBase`, `pathNameType`, `numPaths` | Идентификаторы входных путей, путь результата и список путей с числом/базой. |
| `commands`, `numCommands`, `coords`, `numCoords`, `coordType`, `pathString`, `length`, `format` | Команды и координаты пути с количеством либо текстовое описание пути с длиной и форматом. |
| `commandStart`, `commandsToDelete`, `coordStart` | Начальные позиции заменяемых команд/координат и число удаляемых команд. |
| `fontTarget`, `fontName`, `fontStyle`, `emScale`, `firstGlyph`, `firstGlyphIndex`, `numGlyphs`, `charcodes`, `type`, `handleMissingGlyphs`, `pathParameterTemplate`, `baseAndCount` | Источник шрифта, начертание и масштаб, коды/индексы глифов и число глифов; шаблон задаёт параметры путей, baseAndCount возвращает созданный диапазон. |
| `fillMode`, `coverMode`, `mask`, `func`, `ref`, `reference` | Правила заливки/покрытия и stencil-проверки: функция, опорное значение и маска битов. |
| `transformType`, `transformValues`, `weight`, `weights`, `coeffs`, `genMode`, `color`, `colorFormat` | Тип/коэффициенты преобразования, веса интерполяции путей и генерация цвета. |
| `dashArray`, `dashCount`, `pname`, `value`, `range` | Массив длин штрихов и промежутков, его длина и выбранное свойство пути. |
| `startSegment`, `numSegments`, `distance`, `x`, `y`, `tangentX`, `tangentY` | Диапазон сегментов и расстояние вдоль пути; выходные координаты точки и касательной. |

- [`image\gpu\glCopyPathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66576)
- [`image\gpu\glCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66980)
- [`image\gpu\glCoverFillPathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66998)
- [`image\gpu\glCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67011)
- [`image\gpu\glCoverStrokePathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67029)
- [`image\gpu\glDeletePathsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67879)
- [`image\gpu\glGenPathsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72300)
- [`image\gpu\glInterpolatePathsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80472)
- [`image\gpu\glPathColorGenNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87083)
- [`image\gpu\glPathCommandsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87098)
- [`image\gpu\glPathCoordsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87115)
- [`image\gpu\glPathCoverDepthFuncNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87130)
- [`image\gpu\glPathDashArrayNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87142)
- [`image\gpu\glPathFogGenNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87156)
- [`image\gpu\glPathGlyphIndexArrayNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87168)
- [`image\gpu\glPathGlyphIndexRangeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87187)
- [`image\gpu\glPathGlyphRangeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87204)
- [`image\gpu\glPathGlyphsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87224)
- [`image\gpu\glPathParameterfNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87265)
- [`image\gpu\glPathParameterfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87279)
- [`image\gpu\glPathParameteriNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87293)
- [`image\gpu\glPathParameterivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87307)
- [`image\gpu\glPathStencilFuncNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87334)
- [`image\gpu\glPathStringNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87348)
- [`image\gpu\glPathSubCommandsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87363)
- [`image\gpu\glPathSubCoordsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87382)
- [`image\gpu\glPointAlongPathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87729)
- [`image\gpu\glStencilFillPathInstancedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94387)
- [`image\gpu\glStencilFillPathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94406)
- [`image\gpu\glStencilStrokePathInstancedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94546)
- [`image\gpu\glStencilStrokePathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94565)
- [`image\gpu\glStencilThenCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94579)
- [`image\gpu\glStencilThenCoverFillPathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94599)
- [`image\gpu\glStencilThenCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94614)
- [`image\gpu\glStencilThenCoverStrokePathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94634)
- [`image\gpu\glTransformPathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98498)
- [`image\gpu\glWeightPathsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106044)

<a id="family-drawing-bitmap"></a>
### Монохромные растры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `bitmap`, `width`, `height` | Битовая маска изображения и её размеры в пикселях. |
| `xorig`, `yorig`, `xmove`, `ymove` | Положение начала bitmap относительно растровой позиции и сдвиг позиции после рисования. |

- [`image\gpu\glBitmap`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62554)
- [`image\gpu\glBitmapxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62572)

<a id="family-drawing-begin"></a>
### Начало записи примитива

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mode` | Вид примитива, вершины которого будут записаны между Begin и End. |

- [`image\gpu\glBegin`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61466)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
