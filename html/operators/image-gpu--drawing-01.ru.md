# Рисование и dispatch — 1

Рисование и dispatch — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L62738) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2834) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\BindGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L27037) — Привязать вычислительный конвейер к командному буферу для запуска вычислений.
- [`image\gpu\BindGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L27774) — Привязать графический конвейер к этапу отрисовки.
- [`image\gpu\ComposeCustomBlendMode`](../../docs/core_catalog/bindings/image.lm2#L26319) — Составить пользовательский режим смешивания для отрисовки.
- [`image\gpu\CreateGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L27299) — Создать вычислительный конвейер.
- [`image\gpu\CreateGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L27304) — Создать графический конвейер.
- [`image\gpu\CreateGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L27888) — Создать пользовательское состояние отрисовки GPU.
- [`image\gpu\CreateGPURenderer`](../../docs/core_catalog/bindings/image.lm2#L27428) — Создать контекст двумерной отрисовки на GPU.
- [`image\gpu\CreateSoftwareRenderer`](../../docs/core_catalog/bindings/image.lm2#L28137) — Создать контекст программной двумерной отрисовки на поверхности.
- [`image\gpu\DestroyGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L28127) — Уничтожить пользовательское состояние отрисовки GPU.
- [`image\gpu\GetRenderDrawBlendMode`](../../docs/core_catalog/bindings/image.lm2#L27877) — Получить режим смешивания при рисовании.
- [`image\gpu\ReleaseGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L27283) — Освободить вычислительный конвейер после завершения использующих его операций.
- [`image\gpu\ReleaseGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L27351) — Освободить графический конвейер после завершения использующих его операций.
- [`image\gpu\SetGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L28014) — Задать пользовательское состояние рендеринга GPU.
- [`image\gpu\SetRenderDrawBlendMode`](../../docs/core_catalog/bindings/image.lm2#L7541) — Задать режим смешивания для рисования.
- [`image\gpu\scb_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L64825)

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

- [`image\gpu\BeginGPUComputePass`](../../docs/core_catalog/bindings/image.lm2#L8201) — Начать этап вычислений в командном буфере.
- [`image\gpu\BeginGPUCopyPass`](../../docs/core_catalog/bindings/image.lm2#L26908) — Начать этап копирования в командном буфере.
- [`image\gpu\DispatchGPUCompute`](../../docs/core_catalog/bindings/image.lm2#L7811)
- [`image\gpu\DispatchGPUComputeIndirect`](../../docs/core_catalog/bindings/image.lm2#L7952) — Запустить вычисления с параметрами из буфера.
- [`image\gpu\EndGPUComputePass`](../../docs/core_catalog/bindings/image.lm2#L27026) — Завершить текущий этап вычислений.
- [`image\gpu\EndGPUCopyPass`](../../docs/core_catalog/bindings/image.lm2#L27177) — Завершить текущий этап копирования.
- [`image\gpu\glDispatchCompute`](../../docs/core_catalog/bindings/image.lm2#L30636)
- [`image\gpu\glDispatchComputeGroupSizeARB`](../../docs/core_catalog/bindings/image.lm2#L30651)
- [`image\gpu\glDispatchComputeIndirect`](../../docs/core_catalog/bindings/image.lm2#L25663)
- [`image\gpu\scb_dispatch`](../../docs/core_catalog/bindings/image.lm2#L63693)
- [`image\gpu\scb_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L63769)

<a id="family-drawing-indirect"></a>
### Indirect-команды

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf`, `cb`, `indirect`, `offset` | Командный буфер и адрес/смещение массива indirect-команд в байтах. |
| `mode`, `type` | Вид графического примитива и тип индексов. |
| `drawcount`, `drawCount`, `maxdrawcount`, `maxDrawCount`, `primcount`, `stride` | Число команд или адрес счётчика команд, его верхняя граница и байтовый шаг записей. В вариантах *IndirectCount drawcount — смещение счётчика в parameter-buffer. |
| `vertexBufferCount` | Число описаний vertex-buffer, включённых в каждую bindless-команду. |

- [`image\gpu\glDrawArraysIndirect`](../../docs/core_catalog/bindings/image.lm2#L15857)
- [`image\gpu\glDrawElementsIndirect`](../../docs/core_catalog/bindings/image.lm2#L20649)
- [`image\gpu\glDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/image.lm2#L25668)
- [`image\gpu\glMultiDrawArraysIndirect`](../../docs/core_catalog/bindings/image.lm2#L16806)
- [`image\gpu\glMultiDrawArraysIndirectAMD`](../../docs/core_catalog/bindings/image.lm2#L16824)
- [`image\gpu\glMultiDrawArraysIndirectBindlessCountNV`](../../docs/core_catalog/bindings/image.lm2#L16855)
- [`image\gpu\glMultiDrawArraysIndirectBindlessNV`](../../docs/core_catalog/bindings/image.lm2#L16839)
- [`image\gpu\glMultiDrawArraysIndirectCount`](../../docs/core_catalog/bindings/image.lm2#L16870)
- [`image\gpu\glMultiDrawArraysIndirectCountARB`](../../docs/core_catalog/bindings/image.lm2#L16875)
- [`image\gpu\glMultiDrawArraysIndirectEXT`](../../docs/core_catalog/bindings/image.lm2#L16811)
- [`image\gpu\glMultiDrawElementsIndirect`](../../docs/core_catalog/bindings/image.lm2#L21980)
- [`image\gpu\glMultiDrawElementsIndirectAMD`](../../docs/core_catalog/bindings/image.lm2#L21999)
- [`image\gpu\glMultiDrawElementsIndirectBindlessCountNV`](../../docs/core_catalog/bindings/image.lm2#L22032)
- [`image\gpu\glMultiDrawElementsIndirectBindlessNV`](../../docs/core_catalog/bindings/image.lm2#L22015)
- [`image\gpu\glMultiDrawElementsIndirectCount`](../../docs/core_catalog/bindings/image.lm2#L22082)
- [`image\gpu\glMultiDrawElementsIndirectCountARB`](../../docs/core_catalog/bindings/image.lm2#L22087)
- [`image\gpu\glMultiDrawElementsIndirectEXT`](../../docs/core_catalog/bindings/image.lm2#L21985)
- [`image\gpu\glMultiDrawMeshTasksIndirectCountNV`](../../docs/core_catalog/bindings/image.lm2#L6015)
- [`image\gpu\glMultiDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/image.lm2#L5988)
- [`image\gpu\scb_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L63774)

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

- [`image\gpu\ConvertEventToRenderCoordinates`](../../docs/core_catalog/bindings/image.lm2#L27899) — Преобразовать координаты события в координаты отрисовки.
- [`image\gpu\GDKSuspendGPU`](../../docs/core_catalog/bindings/image.lm2#L27229)
- [`image\gpu\GetCurrentRenderOutputSize`](../../docs/core_catalog/bindings/image.lm2#L28099) — Получить текущий размер вывода контекста отрисовки в пикселях.
- [`image\gpu\GetRenderClipRect`](../../docs/core_catalog/bindings/image.lm2#L27929) — Получить прямоугольник отсечения для текущей цели отрисовки.
- [`image\gpu\GetRenderColorScale`](../../docs/core_catalog/bindings/image.lm2#L27980) — Получить цветовой масштаб операций отрисовки.
- [`image\gpu\GetRenderDrawColor`](../../docs/core_catalog/bindings/image.lm2#L27913) — Получить цвет рисования прямоугольников, линий и очистки.
- [`image\gpu\GetRenderDrawColorFloat`](../../docs/core_catalog/bindings/image.lm2#L27918) — Получить цвет рисования прямоугольников, линий и очистки.
- [`image\gpu\GetRenderLogicalPresentation`](../../docs/core_catalog/bindings/image.lm2#L28117) — Получить логическое разрешение и режим показа результатов отрисовки.
- [`image\gpu\GetRenderLogicalPresentationRect`](../../docs/core_catalog/bindings/image.lm2#L27934) — Получить итоговый прямоугольник показа результатов отрисовки.
- [`image\gpu\GetRenderOutputSize`](../../docs/core_catalog/bindings/image.lm2#L28104) — Получить размер вывода контекста отрисовки в пикселях.
- [`image\gpu\GetRenderSafeArea`](../../docs/core_catalog/bindings/image.lm2#L27939) — Получить безопасную для отрисовки область внутри текущего окна просмотра.
- [`image\gpu\GetRenderScale`](../../docs/core_catalog/bindings/image.lm2#L27992) — Получить масштаб рисования текущей цели.
- [`image\gpu\GetRenderViewport`](../../docs/core_catalog/bindings/image.lm2#L27944) — Получить область рисования текущей цели.
- [`image\gpu\RenderClear`](../../docs/core_catalog/bindings/image.lm2#L27851) — Очистить текущую цель отрисовки цветом рисования.
- [`image\gpu\RenderClipEnabled`](../../docs/core_catalog/bindings/image.lm2#L27856) — Проверить, включено ли отсечение на указанной цели отрисовки.
- [`image\gpu\RenderFillRect`](../../docs/core_catalog/bindings/image.lm2#L27949) — Залить прямоугольник текущим цветом на цели отрисовки с субпиксельной точностью.
- [`image\gpu\RenderFillRects`](../../docs/core_catalog/bindings/image.lm2#L7934) — Залить несколько прямоугольников текущим цветом на цели отрисовки с субпиксельной точностью.
- [`image\gpu\RenderGeometry`](../../docs/core_catalog/bindings/image.lm2#L8052) — Отрисовать список треугольников с необязательной текстурой и индексами массива вершин; цвет и альфа задаются для каждой вершины, `SDL_SetTextureColorMod` и `SDL_SetTextureAlphaMod` игнорируются.
- [`image\gpu\RenderGeometryRaw`](../../docs/core_catalog/bindings/image.lm2#L8238) — Отрисовать список треугольников с необязательной текстурой и индексами массивов вершин; цвет и альфа задаются для каждой вершины, `SDL_SetTextureColorMod` и `SDL_SetTextureAlphaMod` игнорируются.
- [`image\gpu\RenderLine`](../../docs/core_catalog/bindings/image.lm2#L7252) — Нарисовать линию на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\RenderLines`](../../docs/core_catalog/bindings/image.lm2#L7917) — Нарисовать ломаную на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\RenderPoint`](../../docs/core_catalog/bindings/image.lm2#L7209) — Нарисовать точку на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\RenderPoints`](../../docs/core_catalog/bindings/image.lm2#L7922) — Нарисовать несколько точек на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\RenderPresent`](../../docs/core_catalog/bindings/image.lm2#L27861) — Показать на экране результат рендеринга, выполненного с предыдущего вызова.
- [`image\gpu\RenderReadPixels`](../../docs/core_catalog/bindings/image.lm2#L27954) — Прочитать пиксели из текущей цели рендеринга.
- [`image\gpu\RenderRect`](../../docs/core_catalog/bindings/image.lm2#L27959) — Нарисовать прямоугольник на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\RenderRects`](../../docs/core_catalog/bindings/image.lm2#L7939) — Нарисовать несколько прямоугольников на текущей цели отрисовки с субпиксельной точностью.
- [`image\gpu\RenderViewportSet`](../../docs/core_catalog/bindings/image.lm2#L27866)
- [`image\gpu\SetGPUBlendConstants`](../../docs/core_catalog/bindings/image.lm2#L7519) — Задать текущие константы смешивания в буфере команд.
- [`image\gpu\SetRenderClipRect`](../../docs/core_catalog/bindings/image.lm2#L27964) — Задать прямоугольник отсечения для рендеринга в указанную цель.
- [`image\gpu\SetRenderColorScale`](../../docs/core_catalog/bindings/image.lm2#L7173) — Задать цветовой масштаб рендеринга.
- [`image\gpu\SetRenderDrawColor`](../../docs/core_catalog/bindings/image.lm2#L7797) — Задать цвет рисования.
- [`image\gpu\SetRenderDrawColorFloat`](../../docs/core_catalog/bindings/image.lm2#L7238) — Задать цвет рисования прямоугольников, линий и очистки.
- [`image\gpu\SetRenderLogicalPresentation`](../../docs/core_catalog/bindings/image.lm2#L7352) — Задать независимое от устройства разрешение и режим показа рендеринга.
- [`image\gpu\SetRenderScale`](../../docs/core_catalog/bindings/image.lm2#L7197) — Задать масштаб рисования в текущей цели рендеринга.
- [`image\gpu\SetRenderViewport`](../../docs/core_catalog/bindings/image.lm2#L27969) — Задать область рисования в текущей цели рендеринга.
- [`image\gpu\glBlendColor`](../../docs/core_catalog/bindings/image.lm2#L25995)
- [`image\gpu\glBlendColorEXT`](../../docs/core_catalog/bindings/image.lm2#L26000)
- [`image\gpu\glBlendColorxOES`](../../docs/core_catalog/bindings/image.lm2#L26005)
- [`image\gpu\glBlendEquation`](../../docs/core_catalog/bindings/image.lm2#L30444)
- [`image\gpu\glBlendEquationEXT`](../../docs/core_catalog/bindings/image.lm2#L30449)
- [`image\gpu\glBlendEquationIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L29266)
- [`image\gpu\glBlendEquationSeparate`](../../docs/core_catalog/bindings/image.lm2#L30540)
- [`image\gpu\glBlendEquationSeparateEXT`](../../docs/core_catalog/bindings/image.lm2#L30545)
- [`image\gpu\glBlendEquationSeparateIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L29298)
- [`image\gpu\glBlendEquationSeparatei`](../../docs/core_catalog/bindings/image.lm2#L29303)
- [`image\gpu\glBlendEquationSeparateiARB`](../../docs/core_catalog/bindings/image.lm2#L29308)
- [`image\gpu\glBlendEquationSeparateiEXT`](../../docs/core_catalog/bindings/image.lm2#L29313)
- [`image\gpu\glBlendEquationSeparateiOES`](../../docs/core_catalog/bindings/image.lm2#L29318)
- [`image\gpu\glBlendEquationi`](../../docs/core_catalog/bindings/image.lm2#L29271)
- [`image\gpu\glBlendEquationiARB`](../../docs/core_catalog/bindings/image.lm2#L29276)
- [`image\gpu\glBlendEquationiEXT`](../../docs/core_catalog/bindings/image.lm2#L29281)
- [`image\gpu\glBlendEquationiOES`](../../docs/core_catalog/bindings/image.lm2#L29286)
- [`image\gpu\glBlendFunc`](../../docs/core_catalog/bindings/image.lm2#L31417)
- [`image\gpu\glBlendFuncIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L29364)
- [`image\gpu\glBlendFuncSeparate`](../../docs/core_catalog/bindings/image.lm2#L31396)
- [`image\gpu\glBlendFuncSeparateEXT`](../../docs/core_catalog/bindings/image.lm2#L31401)
- [`image\gpu\glBlendFuncSeparateINGR`](../../docs/core_catalog/bindings/image.lm2#L31406)
- [`image\gpu\glBlendFuncSeparateIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L29332)
- [`image\gpu\glBlendFuncSeparatei`](../../docs/core_catalog/bindings/image.lm2#L29337)
- [`image\gpu\glBlendFuncSeparateiARB`](../../docs/core_catalog/bindings/image.lm2#L29342)
- [`image\gpu\glBlendFuncSeparateiEXT`](../../docs/core_catalog/bindings/image.lm2#L29347)
- [`image\gpu\glBlendFuncSeparateiOES`](../../docs/core_catalog/bindings/image.lm2#L29352)
- [`image\gpu\glBlendFunci`](../../docs/core_catalog/bindings/image.lm2#L29369)
- [`image\gpu\glBlendFunciARB`](../../docs/core_catalog/bindings/image.lm2#L29374)
- [`image\gpu\glBlendFunciEXT`](../../docs/core_catalog/bindings/image.lm2#L29379)
- [`image\gpu\glBlendFunciOES`](../../docs/core_catalog/bindings/image.lm2#L29384)
- [`image\gpu\glBlendParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L8911)
- [`image\gpu\glDrawArrays`](../../docs/core_catalog/bindings/image.lm2#L9192)
- [`image\gpu\glDrawArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L9197)
- [`image\gpu\glDrawArraysInstanced`](../../docs/core_catalog/bindings/image.lm2#L9304)
- [`image\gpu\glDrawArraysInstancedANGLE`](../../docs/core_catalog/bindings/image.lm2#L9317)
- [`image\gpu\glDrawArraysInstancedARB`](../../docs/core_catalog/bindings/image.lm2#L9322)
- [`image\gpu\glDrawArraysInstancedBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L10209)
- [`image\gpu\glDrawArraysInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L10214)
- [`image\gpu\glDrawArraysInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L9353)
- [`image\gpu\glDrawArraysInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L9327)
- [`image\gpu\glDrawCommandsAddressNV`](../../docs/core_catalog/bindings/image.lm2#L16982)
- [`image\gpu\glDrawCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L22129)
- [`image\gpu\glDrawCommandsStatesAddressNV`](../../docs/core_catalog/bindings/image.lm2#L8186)
- [`image\gpu\glDrawCommandsStatesNV`](../../docs/core_catalog/bindings/image.lm2#L16968)
- [`image\gpu\glDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L9202)
- [`image\gpu\glDrawElementArrayATI`](../../docs/core_catalog/bindings/image.lm2#L8797)
- [`image\gpu\glDrawElements`](../../docs/core_catalog/bindings/image.lm2#L13191)
- [`image\gpu\glDrawElementsInstanced`](../../docs/core_catalog/bindings/image.lm2#L13297)
- [`image\gpu\glDrawElementsInstancedANGLE`](../../docs/core_catalog/bindings/image.lm2#L13311)
- [`image\gpu\glDrawElementsInstancedARB`](../../docs/core_catalog/bindings/image.lm2#L13316)
- [`image\gpu\glDrawElementsInstancedBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L13390)
- [`image\gpu\glDrawElementsInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L13395)
- [`image\gpu\glDrawElementsInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L13321)
- [`image\gpu\glDrawElementsInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L13326)
- [`image\gpu\glDrawMeshArraysSUN`](../../docs/core_catalog/bindings/image.lm2#L9340)
- [`image\gpu\glDrawMeshTasksNV`](../../docs/core_catalog/bindings/image.lm2#L29816)
- [`image\gpu\glDrawPixels`](../../docs/core_catalog/bindings/image.lm2#L4309)
- [`image\gpu\glDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22475)
- [`image\gpu\glDrawRangeElementArrayATI`](../../docs/core_catalog/bindings/image.lm2#L22369)
- [`image\gpu\glDrawRangeElements`](../../docs/core_catalog/bindings/image.lm2#L23002)
- [`image\gpu\glDrawRangeElementsEXT`](../../docs/core_catalog/bindings/image.lm2#L23007)
- [`image\gpu\glEndList`](../../docs/core_catalog/bindings/image.lm2#L24652)
- [`image\gpu\glEndTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L31044)
- [`image\gpu\glListDrawCommandsStatesClientNV`](../../docs/core_catalog/bindings/image.lm2#L22066)
- [`image\gpu\glMultiDrawArrays`](../../docs/core_catalog/bindings/image.lm2#L16934)
- [`image\gpu\glMultiDrawArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L16947)
- [`image\gpu\glMultiDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L16952)
- [`image\gpu\glMultiDrawElements`](../../docs/core_catalog/bindings/image.lm2#L17038)
- [`image\gpu\glMultiDrawElementsEXT`](../../docs/core_catalog/bindings/image.lm2#L17052)
- [`image\gpu\glMultiDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L24032)
- [`image\gpu\glMultiModeDrawArraysIBM`](../../docs/core_catalog/bindings/image.lm2#L8036)
- [`image\gpu\glMultiModeDrawElementsIBM`](../../docs/core_catalog/bindings/image.lm2#L8315)
- [`image\gpu\glPointSize`](../../docs/core_catalog/bindings/image.lm2#L26299)
- [`image\gpu\glPointSizexOES`](../../docs/core_catalog/bindings/image.lm2#L26304)
- [`image\gpu\glRenderGpuMaskNV`](../../docs/core_catalog/bindings/image.lm2#L30372)
- [`image\gpu\scb_draw`](../../docs/core_catalog/bindings/image.lm2#L63680)
- [`image\gpu\scb_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L63743)
- [`image\gpu\glEnd`](../../docs/core_catalog/bindings/image.lm2#L24627)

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

- [`image\gpu\glCallCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L30265)
- [`image\gpu\glCallList`](../../docs/core_catalog/bindings/image.lm2#L30270)
- [`image\gpu\glCallLists`](../../docs/core_catalog/bindings/image.lm2#L5725)
- [`image\gpu\glCommandListSegmentsNV`](../../docs/core_catalog/bindings/image.lm2#L30307)
- [`image\gpu\glCompileCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L30275)
- [`image\gpu\glCreateCommandListsNV`](../../docs/core_catalog/bindings/image.lm2#L4918)
- [`image\gpu\glDeleteCommandListsNV`](../../docs/core_catalog/bindings/image.lm2#L4923)
- [`image\gpu\glDeleteLists`](../../docs/core_catalog/bindings/image.lm2#L8775)
- [`image\gpu\glGenLists`](../../docs/core_catalog/bindings/image.lm2#L3420)
- [`image\gpu\glGetListParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L20605)
- [`image\gpu\glGetListParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L20610)
- [`image\gpu\glGetMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L22634)
- [`image\gpu\glGetPathColorGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L20070)
- [`image\gpu\glGetPathColorGenivNV`](../../docs/core_catalog/bindings/image.lm2#L20075)
- [`image\gpu\glGetPathCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L15914)
- [`image\gpu\glGetPathCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L15925)
- [`image\gpu\glGetPathDashArrayNV`](../../docs/core_catalog/bindings/image.lm2#L15936)
- [`image\gpu\glGetPathLengthNV`](../../docs/core_catalog/bindings/image.lm2#L9226)
- [`image\gpu\glGetPathMetricRangeNV`](../../docs/core_catalog/bindings/image.lm2#L18310)
- [`image\gpu\glGetPathMetricsNV`](../../docs/core_catalog/bindings/image.lm2#L13427)
- [`image\gpu\glGetPathParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L20678)
- [`image\gpu\glGetPathParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L20683)
- [`image\gpu\glGetPathSpacingNV`](../../docs/core_catalog/bindings/image.lm2#L13446)
- [`image\gpu\glIsCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L30280)
- [`image\gpu\glIsList`](../../docs/core_catalog/bindings/image.lm2#L30285)
- [`image\gpu\glIsPathNV`](../../docs/core_catalog/bindings/image.lm2#L30895)
- [`image\gpu\glIsPointInFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L19779)
- [`image\gpu\glIsPointInStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L14781)
- [`image\gpu\glListBase`](../../docs/core_catalog/bindings/image.lm2#L29244)
- [`image\gpu\glListParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L19614)
- [`image\gpu\glListParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L20615)
- [`image\gpu\glListParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L17360)
- [`image\gpu\glListParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L20620)
- [`image\gpu\glNewList`](../../docs/core_catalog/bindings/image.lm2#L30296)
- [`image\gpu\glPathStencilDepthOffsetNV`](../../docs/core_catalog/bindings/image.lm2#L25538)
- [`image\gpu\glRectd`](../../docs/core_catalog/bindings/image.lm2#L3075)
- [`image\gpu\glRectdv`](../../docs/core_catalog/bindings/image.lm2#L29005)
- [`image\gpu\glRectf`](../../docs/core_catalog/bindings/image.lm2#L26557)
- [`image\gpu\glRectfv`](../../docs/core_catalog/bindings/image.lm2#L29010)
- [`image\gpu\glRecti`](../../docs/core_catalog/bindings/image.lm2#L3551)
- [`image\gpu\glRectiv`](../../docs/core_catalog/bindings/image.lm2#L29015)
- [`image\gpu\glRects`](../../docs/core_catalog/bindings/image.lm2#L26562)
- [`image\gpu\glRectsv`](../../docs/core_catalog/bindings/image.lm2#L29020)
- [`image\gpu\glRectxOES`](../../docs/core_catalog/bindings/image.lm2#L26567)
- [`image\gpu\glRectxvOES`](../../docs/core_catalog/bindings/image.lm2#L29025)
- [`image\gpu\scb_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L63722)
- [`image\gpu\scb_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L63615)
- [`image\gpu\sg_add_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L65076)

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

- [`image\gpu\glCopyPathNV`](../../docs/core_catalog/bindings/image.lm2#L31363)
- [`image\gpu\glCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L5831)
- [`image\gpu\glCoverFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L30906)
- [`image\gpu\glCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L5836)
- [`image\gpu\glCoverStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L30911)
- [`image\gpu\glDeletePathsNV`](../../docs/core_catalog/bindings/image.lm2#L8819)
- [`image\gpu\glGenPathsNV`](../../docs/core_catalog/bindings/image.lm2#L3425)
- [`image\gpu\glInterpolatePathsNV`](../../docs/core_catalog/bindings/image.lm2#L23094)
- [`image\gpu\glPathColorGenNV`](../../docs/core_catalog/bindings/image.lm2#L23345)
- [`image\gpu\glPathCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L11974)
- [`image\gpu\glPathCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L13204)
- [`image\gpu\glPathCoverDepthFuncNV`](../../docs/core_catalog/bindings/image.lm2#L29918)
- [`image\gpu\glPathDashArrayNV`](../../docs/core_catalog/bindings/image.lm2#L11599)
- [`image\gpu\glPathFogGenNV`](../../docs/core_catalog/bindings/image.lm2#L29928)
- [`image\gpu\glPathGlyphIndexArrayNV`](../../docs/core_catalog/bindings/image.lm2#L22198)
- [`image\gpu\glPathGlyphIndexRangeNV`](../../docs/core_catalog/bindings/image.lm2#L17068)
- [`image\gpu\glPathGlyphRangeNV`](../../docs/core_catalog/bindings/image.lm2#L22217)
- [`image\gpu\glPathGlyphsNV`](../../docs/core_catalog/bindings/image.lm2#L22149)
- [`image\gpu\glPathParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L19626)
- [`image\gpu\glPathParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L20688)
- [`image\gpu\glPathParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L17389)
- [`image\gpu\glPathParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L20693)
- [`image\gpu\glPathStencilFuncNV`](../../docs/core_catalog/bindings/image.lm2#L12418)
- [`image\gpu\glPathStringNV`](../../docs/core_catalog/bindings/image.lm2#L18475)
- [`image\gpu\glPathSubCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L10194)
- [`image\gpu\glPathSubCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L10991)
- [`image\gpu\glPointAlongPathNV`](../../docs/core_catalog/bindings/image.lm2#L10308)
- [`image\gpu\glStencilFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L5814)
- [`image\gpu\glStencilFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L30923)
- [`image\gpu\glStencilStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L5777)
- [`image\gpu\glStencilStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L12435)
- [`image\gpu\glStencilThenCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L5855)
- [`image\gpu\glStencilThenCoverFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L30936)
- [`image\gpu\glStencilThenCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L5796)
- [`image\gpu\glStencilThenCoverStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L13565)
- [`image\gpu\glTransformPathNV`](../../docs/core_catalog/bindings/image.lm2#L23613)
- [`image\gpu\glWeightPathsNV`](../../docs/core_catalog/bindings/image.lm2#L12242)

<a id="family-drawing-bitmap"></a>
### Монохромные растры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `bitmap`, `width`, `height` | Битовая маска изображения и её размеры в пикселях. |
| `xorig`, `yorig`, `xmove`, `ymove` | Положение начала bitmap относительно растровой позиции и сдвиг позиции после рисования. |

- [`image\gpu\glBitmap`](../../docs/core_catalog/bindings/image.lm2#L3859)
- [`image\gpu\glBitmapxOES`](../../docs/core_catalog/bindings/image.lm2#L3864)

<a id="family-drawing-begin"></a>
### Начало записи примитива

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mode` | Вид примитива, вершины которого будут записаны между Begin и End. |

- [`image\gpu\glBegin`](../../docs/core_catalog/bindings/image.lm2#L30439)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
