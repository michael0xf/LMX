# Рисование и dispatch — 1

Рисование и dispatch — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L70158) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L3117) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\BindGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L77920) — Привязать вычислительный конвейер к командному буферу для запуска вычислений.
- [`image\gpu\BindGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L77927) — Привязать графический конвейер к этапу отрисовки.
- [`image\gpu\ComposeCustomBlendMode`](../../docs/core_catalog/bindings/image.lm2#L77937) — Составить пользовательский режим смешивания для отрисовки.
- [`image\gpu\CreateGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L77942) — Создать вычислительный конвейер.
- [`image\gpu\CreateGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L77945) — Создать графический конвейер.
- [`image\gpu\CreateGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L77946) — Создать пользовательское состояние отрисовки GPU.
- [`image\gpu\CreateGPURenderer`](../../docs/core_catalog/bindings/image.lm2#L77947) — Создать контекст двумерной отрисовки на GPU.
- [`image\gpu\CreateSoftwareRenderer`](../../docs/core_catalog/bindings/image.lm2#L77954) — Создать контекст программной двумерной отрисовки на поверхности.
- [`image\gpu\DestroyGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L77960) — Уничтожить пользовательское состояние отрисовки GPU.
- [`image\gpu\GetRenderDrawBlendMode`](../../docs/core_catalog/bindings/image.lm2#L77997) — Получить режим смешивания при рисовании.
- [`image\gpu\ReleaseGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L78040) — Освободить вычислительный конвейер после завершения использующих его операций.
- [`image\gpu\ReleaseGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L78042) — Освободить графический конвейер после завершения использующих его операций.
- [`image\gpu\SetGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L78077) — Задать пользовательское состояние рендеринга GPU.
- [`image\gpu\SetRenderDrawBlendMode`](../../docs/core_catalog/bindings/image.lm2#L78086) — Задать режим смешивания для рисования.
- [`image\gpu\scb_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81554)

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

- [`image\gpu\BeginGPUComputePass`](../../docs/core_catalog/bindings/image.lm2#L77917) — Начать этап вычислений в командном буфере.
- [`image\gpu\BeginGPUCopyPass`](../../docs/core_catalog/bindings/image.lm2#L77918) — Начать этап копирования в командном буфере.
- [`image\gpu\DispatchGPUCompute`](../../docs/core_catalog/bindings/image.lm2#L77963)
- [`image\gpu\DispatchGPUComputeIndirect`](../../docs/core_catalog/bindings/image.lm2#L77964) — Запустить вычисления с параметрами из буфера.
- [`image\gpu\EndGPUComputePass`](../../docs/core_catalog/bindings/image.lm2#L77971) — Завершить текущий этап вычислений.
- [`image\gpu\EndGPUCopyPass`](../../docs/core_catalog/bindings/image.lm2#L77972) — Завершить текущий этап копирования.
- [`image\gpu\glDispatchCompute`](../../docs/core_catalog/bindings/image.lm2#L78805)
- [`image\gpu\glDispatchComputeGroupSizeARB`](../../docs/core_catalog/bindings/image.lm2#L78806)
- [`image\gpu\glDispatchComputeIndirect`](../../docs/core_catalog/bindings/image.lm2#L78807)
- [`image\gpu\scb_dispatch`](../../docs/core_catalog/bindings/image.lm2#L81561)
- [`image\gpu\scb_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L81562)

<a id="family-drawing-indirect"></a>
### Indirect-команды

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf`, `cb`, `indirect`, `offset` | Командный буфер и адрес/смещение массива indirect-команд в байтах. |
| `mode`, `type` | Вид графического примитива и тип индексов. |
| `drawcount`, `drawCount`, `maxdrawcount`, `maxDrawCount`, `primcount`, `stride` | Число команд или адрес счётчика команд, его верхняя граница и байтовый шаг записей. В вариантах *IndirectCount drawcount — смещение счётчика в parameter-buffer. |
| `vertexBufferCount` | Число описаний vertex-buffer, включённых в каждую bindless-команду. |

- [`image\gpu\glDrawArraysIndirect`](../../docs/core_catalog/bindings/image.lm2#L78810)
- [`image\gpu\glDrawElementsIndirect`](../../docs/core_catalog/bindings/image.lm2#L78835)
- [`image\gpu\glDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/image.lm2#L78849)
- [`image\gpu\glMultiDrawArraysIndirect`](../../docs/core_catalog/bindings/image.lm2#L79837)
- [`image\gpu\glMultiDrawArraysIndirectAMD`](../../docs/core_catalog/bindings/image.lm2#L79838)
- [`image\gpu\glMultiDrawArraysIndirectBindlessCountNV`](../../docs/core_catalog/bindings/image.lm2#L79839)
- [`image\gpu\glMultiDrawArraysIndirectBindlessNV`](../../docs/core_catalog/bindings/image.lm2#L79840)
- [`image\gpu\glMultiDrawArraysIndirectCount`](../../docs/core_catalog/bindings/image.lm2#L79841)
- [`image\gpu\glMultiDrawArraysIndirectCountARB`](../../docs/core_catalog/bindings/image.lm2#L79842)
- [`image\gpu\glMultiDrawArraysIndirectEXT`](../../docs/core_catalog/bindings/image.lm2#L79843)
- [`image\gpu\glMultiDrawElementsIndirect`](../../docs/core_catalog/bindings/image.lm2#L79849)
- [`image\gpu\glMultiDrawElementsIndirectAMD`](../../docs/core_catalog/bindings/image.lm2#L79850)
- [`image\gpu\glMultiDrawElementsIndirectBindlessCountNV`](../../docs/core_catalog/bindings/image.lm2#L79851)
- [`image\gpu\glMultiDrawElementsIndirectBindlessNV`](../../docs/core_catalog/bindings/image.lm2#L79852)
- [`image\gpu\glMultiDrawElementsIndirectCount`](../../docs/core_catalog/bindings/image.lm2#L79853)
- [`image\gpu\glMultiDrawElementsIndirectCountARB`](../../docs/core_catalog/bindings/image.lm2#L79854)
- [`image\gpu\glMultiDrawElementsIndirectEXT`](../../docs/core_catalog/bindings/image.lm2#L79855)
- [`image\gpu\glMultiDrawMeshTasksIndirectCountNV`](../../docs/core_catalog/bindings/image.lm2#L79856)
- [`image\gpu\glMultiDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/image.lm2#L79857)
- [`image\gpu\scb_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L81565)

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

- [`image\gpu\ConvertEventToRenderCoordinates`](../../docs/core_catalog/bindings/image.lm2#L77938) — Преобразовать координаты события в координаты отрисовки.
- [`image\gpu\GDKSuspendGPU`](../../docs/core_catalog/bindings/image.lm2#L77976)
- [`image\gpu\GetCurrentRenderOutputSize`](../../docs/core_catalog/bindings/image.lm2#L77983) — Получить текущий размер вывода контекста отрисовки в пикселях.
- [`image\gpu\GetRenderClipRect`](../../docs/core_catalog/bindings/image.lm2#L77995) — Получить прямоугольник отсечения для текущей цели отрисовки.
- [`image\gpu\GetRenderColorScale`](../../docs/core_catalog/bindings/image.lm2#L77996) — Получить цветовой масштаб операций отрисовки.
- [`image\gpu\GetRenderDrawColor`](../../docs/core_catalog/bindings/image.lm2#L77998) — Получить цвет рисования прямоугольников, линий и очистки.
- [`image\gpu\GetRenderDrawColorFloat`](../../docs/core_catalog/bindings/image.lm2#L77999) — Получить цвет рисования прямоугольников, линий и очистки.
- [`image\gpu\GetRenderLogicalPresentation`](../../docs/core_catalog/bindings/image.lm2#L78001) — Получить логическое разрешение и режим показа результатов отрисовки.
- [`image\gpu\GetRenderLogicalPresentationRect`](../../docs/core_catalog/bindings/image.lm2#L78002) — Получить итоговый прямоугольник показа результатов отрисовки.
- [`image\gpu\GetRenderOutputSize`](../../docs/core_catalog/bindings/image.lm2#L78005) — Получить размер вывода контекста отрисовки в пикселях.
- [`image\gpu\GetRenderSafeArea`](../../docs/core_catalog/bindings/image.lm2#L78006) — Получить безопасную для отрисовки область внутри текущего окна просмотра.
- [`image\gpu\GetRenderScale`](../../docs/core_catalog/bindings/image.lm2#L78007) — Получить масштаб рисования текущей цели.
- [`image\gpu\GetRenderViewport`](../../docs/core_catalog/bindings/image.lm2#L78011) — Получить область рисования текущей цели.
- [`image\gpu\RenderClear`](../../docs/core_catalog/bindings/image.lm2#L78048) — Очистить текущую цель отрисовки цветом рисования.
- [`image\gpu\RenderClipEnabled`](../../docs/core_catalog/bindings/image.lm2#L78049) — Проверить, включено ли отсечение на указанной цели отрисовки.
- [`image\gpu\RenderFillRect`](../../docs/core_catalog/bindings/image.lm2#L78054) — Залить прямоугольник текущим цветом на цели отрисовки с субпиксельной точностью.
- [`image\gpu\RenderFillRects`](../../docs/core_catalog/bindings/image.lm2#L78055) — Залить несколько прямоугольников текущим цветом на цели отрисовки с субпиксельной точностью.
- [`image\gpu\RenderGeometry`](../../docs/core_catalog/bindings/image.lm2#L78056) — Отрисовать список треугольников с необязательной текстурой и индексами массива вершин; цвет и альфа задаются для каждой вершины, `SDL_SetTextureColorMod` и `SDL_SetTextureAlphaMod` игнорируются.
- [`image\gpu\RenderGeometryRaw`](../../docs/core_catalog/bindings/image.lm2#L78057) — Отрисовать список треугольников с необязательной текстурой и индексами массивов вершин; цвет и альфа задаются для каждой вершины, `SDL_SetTextureColorMod` и `SDL_SetTextureAlphaMod` игнорируются.
- [`image\gpu\RenderLine`](../../docs/core_catalog/bindings/image.lm2#L78058) — Нарисовать линию на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\RenderLines`](../../docs/core_catalog/bindings/image.lm2#L78059) — Нарисовать ломаную на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\RenderPoint`](../../docs/core_catalog/bindings/image.lm2#L78060) — Нарисовать точку на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\RenderPoints`](../../docs/core_catalog/bindings/image.lm2#L78061) — Нарисовать несколько точек на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\RenderPresent`](../../docs/core_catalog/bindings/image.lm2#L78062) — Показать на экране результат рендеринга, выполненного с предыдущего вызова.
- [`image\gpu\RenderReadPixels`](../../docs/core_catalog/bindings/image.lm2#L78063) — Прочитать пиксели из текущей цели рендеринга.
- [`image\gpu\RenderRect`](../../docs/core_catalog/bindings/image.lm2#L78064) — Нарисовать прямоугольник на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\RenderRects`](../../docs/core_catalog/bindings/image.lm2#L78065) — Нарисовать несколько прямоугольников на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\RenderViewportSet`](../../docs/core_catalog/bindings/image.lm2#L78072)
- [`image\gpu\SetGPUBlendConstants`](../../docs/core_catalog/bindings/image.lm2#L78075) — Задать текущие константы смешивания в буфере команд.
- [`image\gpu\SetRenderClipRect`](../../docs/core_catalog/bindings/image.lm2#L78084) — Задать прямоугольник отсечения для рендеринга в указанную цель.
- [`image\gpu\SetRenderColorScale`](../../docs/core_catalog/bindings/image.lm2#L78085) — Задать цветовой масштаб рендеринга.
- [`image\gpu\SetRenderDrawColor`](../../docs/core_catalog/bindings/image.lm2#L78087) — Задать цвет рисования.
- [`image\gpu\SetRenderDrawColorFloat`](../../docs/core_catalog/bindings/image.lm2#L78088) — Задать цвет рисования прямоугольников, линий и очистки.
- [`image\gpu\SetRenderLogicalPresentation`](../../docs/core_catalog/bindings/image.lm2#L78089) — Задать независимое от устройства разрешение и режим показа рендеринга.
- [`image\gpu\SetRenderScale`](../../docs/core_catalog/bindings/image.lm2#L78090) — Задать масштаб рисования в текущей цели рендеринга.
- [`image\gpu\SetRenderViewport`](../../docs/core_catalog/bindings/image.lm2#L78094) — Задать область рисования в текущей цели рендеринга.
- [`image\gpu\glBlendColor`](../../docs/core_catalog/bindings/image.lm2#L78396)
- [`image\gpu\glBlendColorEXT`](../../docs/core_catalog/bindings/image.lm2#L78397)
- [`image\gpu\glBlendColorxOES`](../../docs/core_catalog/bindings/image.lm2#L78398)
- [`image\gpu\glBlendEquation`](../../docs/core_catalog/bindings/image.lm2#L78399)
- [`image\gpu\glBlendEquationEXT`](../../docs/core_catalog/bindings/image.lm2#L78400)
- [`image\gpu\glBlendEquationIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L78401)
- [`image\gpu\glBlendEquationSeparate`](../../docs/core_catalog/bindings/image.lm2#L78402)
- [`image\gpu\glBlendEquationSeparateEXT`](../../docs/core_catalog/bindings/image.lm2#L78403)
- [`image\gpu\glBlendEquationSeparateIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L78404)
- [`image\gpu\glBlendEquationSeparatei`](../../docs/core_catalog/bindings/image.lm2#L78405)
- [`image\gpu\glBlendEquationSeparateiARB`](../../docs/core_catalog/bindings/image.lm2#L78406)
- [`image\gpu\glBlendEquationSeparateiEXT`](../../docs/core_catalog/bindings/image.lm2#L78407)
- [`image\gpu\glBlendEquationSeparateiOES`](../../docs/core_catalog/bindings/image.lm2#L78408)
- [`image\gpu\glBlendEquationi`](../../docs/core_catalog/bindings/image.lm2#L78409)
- [`image\gpu\glBlendEquationiARB`](../../docs/core_catalog/bindings/image.lm2#L78410)
- [`image\gpu\glBlendEquationiEXT`](../../docs/core_catalog/bindings/image.lm2#L78411)
- [`image\gpu\glBlendEquationiOES`](../../docs/core_catalog/bindings/image.lm2#L78412)
- [`image\gpu\glBlendFunc`](../../docs/core_catalog/bindings/image.lm2#L78413)
- [`image\gpu\glBlendFuncIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L78414)
- [`image\gpu\glBlendFuncSeparate`](../../docs/core_catalog/bindings/image.lm2#L78415)
- [`image\gpu\glBlendFuncSeparateEXT`](../../docs/core_catalog/bindings/image.lm2#L78416)
- [`image\gpu\glBlendFuncSeparateINGR`](../../docs/core_catalog/bindings/image.lm2#L78417)
- [`image\gpu\glBlendFuncSeparateIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L78418)
- [`image\gpu\glBlendFuncSeparatei`](../../docs/core_catalog/bindings/image.lm2#L78419)
- [`image\gpu\glBlendFuncSeparateiARB`](../../docs/core_catalog/bindings/image.lm2#L78420)
- [`image\gpu\glBlendFuncSeparateiEXT`](../../docs/core_catalog/bindings/image.lm2#L78421)
- [`image\gpu\glBlendFuncSeparateiOES`](../../docs/core_catalog/bindings/image.lm2#L78422)
- [`image\gpu\glBlendFunci`](../../docs/core_catalog/bindings/image.lm2#L78423)
- [`image\gpu\glBlendFunciARB`](../../docs/core_catalog/bindings/image.lm2#L78424)
- [`image\gpu\glBlendFunciEXT`](../../docs/core_catalog/bindings/image.lm2#L78425)
- [`image\gpu\glBlendFunciOES`](../../docs/core_catalog/bindings/image.lm2#L78426)
- [`image\gpu\glBlendParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L78427)
- [`image\gpu\glDrawArrays`](../../docs/core_catalog/bindings/image.lm2#L78808)
- [`image\gpu\glDrawArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L78809)
- [`image\gpu\glDrawArraysInstanced`](../../docs/core_catalog/bindings/image.lm2#L78811)
- [`image\gpu\glDrawArraysInstancedANGLE`](../../docs/core_catalog/bindings/image.lm2#L78812)
- [`image\gpu\glDrawArraysInstancedARB`](../../docs/core_catalog/bindings/image.lm2#L78813)
- [`image\gpu\glDrawArraysInstancedBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L78814)
- [`image\gpu\glDrawArraysInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L78815)
- [`image\gpu\glDrawArraysInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L78816)
- [`image\gpu\glDrawArraysInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L78817)
- [`image\gpu\glDrawCommandsAddressNV`](../../docs/core_catalog/bindings/image.lm2#L78825)
- [`image\gpu\glDrawCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L78826)
- [`image\gpu\glDrawCommandsStatesAddressNV`](../../docs/core_catalog/bindings/image.lm2#L78827)
- [`image\gpu\glDrawCommandsStatesNV`](../../docs/core_catalog/bindings/image.lm2#L78828)
- [`image\gpu\glDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78829)
- [`image\gpu\glDrawElementArrayATI`](../../docs/core_catalog/bindings/image.lm2#L78830)
- [`image\gpu\glDrawElements`](../../docs/core_catalog/bindings/image.lm2#L78831)
- [`image\gpu\glDrawElementsInstanced`](../../docs/core_catalog/bindings/image.lm2#L78836)
- [`image\gpu\glDrawElementsInstancedANGLE`](../../docs/core_catalog/bindings/image.lm2#L78837)
- [`image\gpu\glDrawElementsInstancedARB`](../../docs/core_catalog/bindings/image.lm2#L78838)
- [`image\gpu\glDrawElementsInstancedBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L78839)
- [`image\gpu\glDrawElementsInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L78840)
- [`image\gpu\glDrawElementsInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L78846)
- [`image\gpu\glDrawElementsInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L78847)
- [`image\gpu\glDrawMeshArraysSUN`](../../docs/core_catalog/bindings/image.lm2#L78848)
- [`image\gpu\glDrawMeshTasksNV`](../../docs/core_catalog/bindings/image.lm2#L78850)
- [`image\gpu\glDrawPixels`](../../docs/core_catalog/bindings/image.lm2#L78851)
- [`image\gpu\glDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78852)
- [`image\gpu\glDrawRangeElementArrayATI`](../../docs/core_catalog/bindings/image.lm2#L78853)
- [`image\gpu\glDrawRangeElements`](../../docs/core_catalog/bindings/image.lm2#L78854)
- [`image\gpu\glDrawRangeElementsEXT`](../../docs/core_catalog/bindings/image.lm2#L78858)
- [`image\gpu\glEndList`](../../docs/core_catalog/bindings/image.lm2#L78902)
- [`image\gpu\glEndTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L78910)
- [`image\gpu\glListDrawCommandsStatesClientNV`](../../docs/core_catalog/bindings/image.lm2#L79719)
- [`image\gpu\glMultiDrawArrays`](../../docs/core_catalog/bindings/image.lm2#L79835)
- [`image\gpu\glMultiDrawArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L79836)
- [`image\gpu\glMultiDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79844)
- [`image\gpu\glMultiDrawElements`](../../docs/core_catalog/bindings/image.lm2#L79845)
- [`image\gpu\glMultiDrawElementsEXT`](../../docs/core_catalog/bindings/image.lm2#L79848)
- [`image\gpu\glMultiDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79858)
- [`image\gpu\glMultiModeDrawArraysIBM`](../../docs/core_catalog/bindings/image.lm2#L79859)
- [`image\gpu\glMultiModeDrawElementsIBM`](../../docs/core_catalog/bindings/image.lm2#L79860)
- [`image\gpu\glPointSize`](../../docs/core_catalog/bindings/image.lm2#L80158)
- [`image\gpu\glPointSizexOES`](../../docs/core_catalog/bindings/image.lm2#L80159)
- [`image\gpu\glRenderGpuMaskNV`](../../docs/core_catalog/bindings/image.lm2#L80441)
- [`image\gpu\scb_draw`](../../docs/core_catalog/bindings/image.lm2#L81563)
- [`image\gpu\scb_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L81564)
- [`image\gpu\glEnd`](../../docs/core_catalog/bindings/image.lm2#L78897)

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

- [`image\gpu\glCallCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L78446)
- [`image\gpu\glCallList`](../../docs/core_catalog/bindings/image.lm2#L78447)
- [`image\gpu\glCallLists`](../../docs/core_catalog/bindings/image.lm2#L78448)
- [`image\gpu\glCommandListSegmentsNV`](../../docs/core_catalog/bindings/image.lm2#L78582)
- [`image\gpu\glCompileCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L78583)
- [`image\gpu\glCreateCommandListsNV`](../../docs/core_catalog/bindings/image.lm2#L78683)
- [`image\gpu\glDeleteCommandListsNV`](../../docs/core_catalog/bindings/image.lm2#L78727)
- [`image\gpu\glDeleteLists`](../../docs/core_catalog/bindings/image.lm2#L78733)
- [`image\gpu\glGenLists`](../../docs/core_catalog/bindings/image.lm2#L79059)
- [`image\gpu\glGetListParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L79230)
- [`image\gpu\glGetListParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L79231)
- [`image\gpu\glGetMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L79237)
- [`image\gpu\glGetPathColorGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L79305)
- [`image\gpu\glGetPathColorGenivNV`](../../docs/core_catalog/bindings/image.lm2#L79306)
- [`image\gpu\glGetPathCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L79307)
- [`image\gpu\glGetPathCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L79308)
- [`image\gpu\glGetPathDashArrayNV`](../../docs/core_catalog/bindings/image.lm2#L79309)
- [`image\gpu\glGetPathLengthNV`](../../docs/core_catalog/bindings/image.lm2#L79310)
- [`image\gpu\glGetPathMetricRangeNV`](../../docs/core_catalog/bindings/image.lm2#L79311)
- [`image\gpu\glGetPathMetricsNV`](../../docs/core_catalog/bindings/image.lm2#L79312)
- [`image\gpu\glGetPathParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L79313)
- [`image\gpu\glGetPathParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L79314)
- [`image\gpu\glGetPathSpacingNV`](../../docs/core_catalog/bindings/image.lm2#L79315)
- [`image\gpu\glIsCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L79646)
- [`image\gpu\glIsList`](../../docs/core_catalog/bindings/image.lm2#L79659)
- [`image\gpu\glIsPathNV`](../../docs/core_catalog/bindings/image.lm2#L79666)
- [`image\gpu\glIsPointInFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L79667)
- [`image\gpu\glIsPointInStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L79668)
- [`image\gpu\glListBase`](../../docs/core_catalog/bindings/image.lm2#L79718)
- [`image\gpu\glListParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L79720)
- [`image\gpu\glListParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L79721)
- [`image\gpu\glListParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L79722)
- [`image\gpu\glListParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L79723)
- [`image\gpu\glNewList`](../../docs/core_catalog/bindings/image.lm2#L80046)
- [`image\gpu\glPathStencilDepthOffsetNV`](../../docs/core_catalog/bindings/image.lm2#L80114)
- [`image\gpu\glRectd`](../../docs/core_catalog/bindings/image.lm2#L80428)
- [`image\gpu\glRectdv`](../../docs/core_catalog/bindings/image.lm2#L80429)
- [`image\gpu\glRectf`](../../docs/core_catalog/bindings/image.lm2#L80430)
- [`image\gpu\glRectfv`](../../docs/core_catalog/bindings/image.lm2#L80431)
- [`image\gpu\glRecti`](../../docs/core_catalog/bindings/image.lm2#L80432)
- [`image\gpu\glRectiv`](../../docs/core_catalog/bindings/image.lm2#L80433)
- [`image\gpu\glRects`](../../docs/core_catalog/bindings/image.lm2#L80434)
- [`image\gpu\glRectsv`](../../docs/core_catalog/bindings/image.lm2#L80435)
- [`image\gpu\glRectxOES`](../../docs/core_catalog/bindings/image.lm2#L80436)
- [`image\gpu\glRectxvOES`](../../docs/core_catalog/bindings/image.lm2#L80437)
- [`image\gpu\scb_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L81555)
- [`image\gpu\scb_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L81556)
- [`image\gpu\sg_add_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L81638)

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

- [`image\gpu\glCopyPathNV`](../../docs/core_catalog/bindings/image.lm2#L78652)
- [`image\gpu\glCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L78674)
- [`image\gpu\glCoverFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L78675)
- [`image\gpu\glCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L78676)
- [`image\gpu\glCoverStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L78677)
- [`image\gpu\glDeletePathsNV`](../../docs/core_catalog/bindings/image.lm2#L78739)
- [`image\gpu\glGenPathsNV`](../../docs/core_catalog/bindings/image.lm2#L79062)
- [`image\gpu\glInterpolatePathsNV`](../../docs/core_catalog/bindings/image.lm2#L79633)
- [`image\gpu\glPathColorGenNV`](../../docs/core_catalog/bindings/image.lm2#L80099)
- [`image\gpu\glPathCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L80100)
- [`image\gpu\glPathCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L80101)
- [`image\gpu\glPathCoverDepthFuncNV`](../../docs/core_catalog/bindings/image.lm2#L80102)
- [`image\gpu\glPathDashArrayNV`](../../docs/core_catalog/bindings/image.lm2#L80103)
- [`image\gpu\glPathFogGenNV`](../../docs/core_catalog/bindings/image.lm2#L80104)
- [`image\gpu\glPathGlyphIndexArrayNV`](../../docs/core_catalog/bindings/image.lm2#L80105)
- [`image\gpu\glPathGlyphIndexRangeNV`](../../docs/core_catalog/bindings/image.lm2#L80106)
- [`image\gpu\glPathGlyphRangeNV`](../../docs/core_catalog/bindings/image.lm2#L80107)
- [`image\gpu\glPathGlyphsNV`](../../docs/core_catalog/bindings/image.lm2#L80108)
- [`image\gpu\glPathParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L80110)
- [`image\gpu\glPathParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L80111)
- [`image\gpu\glPathParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L80112)
- [`image\gpu\glPathParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L80113)
- [`image\gpu\glPathStencilFuncNV`](../../docs/core_catalog/bindings/image.lm2#L80115)
- [`image\gpu\glPathStringNV`](../../docs/core_catalog/bindings/image.lm2#L80116)
- [`image\gpu\glPathSubCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L80117)
- [`image\gpu\glPathSubCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L80118)
- [`image\gpu\glPointAlongPathNV`](../../docs/core_catalog/bindings/image.lm2#L80144)
- [`image\gpu\glStencilFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L80606)
- [`image\gpu\glStencilFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L80607)
- [`image\gpu\glStencilStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L80617)
- [`image\gpu\glStencilStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L80618)
- [`image\gpu\glStencilThenCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L80619)
- [`image\gpu\glStencilThenCoverFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L80620)
- [`image\gpu\glStencilThenCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L80621)
- [`image\gpu\glStencilThenCoverStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L80622)
- [`image\gpu\glTransformPathNV`](../../docs/core_catalog/bindings/image.lm2#L80875)
- [`image\gpu\glWeightPathsNV`](../../docs/core_catalog/bindings/image.lm2#L81416)

<a id="family-drawing-bitmap"></a>
### Монохромные растры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `bitmap`, `width`, `height` | Битовая маска изображения и её размеры в пикселях. |
| `xorig`, `yorig`, `xmove`, `ymove` | Положение начала bitmap относительно растровой позиции и сдвиг позиции после рисования. |

- [`image\gpu\glBitmap`](../../docs/core_catalog/bindings/image.lm2#L78392)
- [`image\gpu\glBitmapxOES`](../../docs/core_catalog/bindings/image.lm2#L78393)

<a id="family-drawing-begin"></a>
### Начало записи примитива

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mode` | Вид примитива, вершины которого будут записаны между Begin и End. |

- [`image\gpu\glBegin`](../../docs/core_catalog/bindings/image.lm2#L78311)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
