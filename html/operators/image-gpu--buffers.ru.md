# Буферы и передача данных

Буферы и передача данных — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-buffers"></a>
## Буферы и передача данных

Буферы хранят вершины, индексы и другие данные GPU. Выделение памяти, её заполнение и подключение буфера к командам — отдельные операции. В SDL transfer buffer служит промежуточной памятью для передачи между приложением и GPU.

Данные треугольника: три пары координат и три индекса. Вершинный буфер содержит шесть float; индексный — три u16.

```lmx
Triangle:
    [3][2]float: position [[-1.0 -1.0] [1.0 -1.0] [0.0 1.0]]
    [3]u16: index [0 1 2]
```

<a id="family-buffers-lifetime"></a>
### Создание и освобождение хранилища

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `buffer`, `buffers`, `buf`, `transfer_buffer`, `memoryObjects`, `target` | Буфер или объект памяти. target выбирает привязанный буфер OpenGL; buffer/buf задаёт конкретный объект. transfer_buffer используется для обмена CPU↔GPU. |
| `createinfo`, `desc` | Описание размера, назначения и начального содержимого создаваемого буфера. |
| `offset`, `length`, `size` | Смещение и длина диапазона буфера в байтах. Массивы offsets/sizes задают отдельный диапазон для каждого подключаемого буфера. |
| `access`, `address`, `index`, `pname`, `n`, `user_data` | Режим доступа, адрес/индекс привязки, выбранное свойство или число создаваемых объектов. user_data передаётся выделителю памяти. |

- [`image\gpu\SDL_CreateGPUBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44624) — Создать буфер для графики или вычислений.
- [`image\gpu\SDL_CreateGPUTransferBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44754) — Создать буфер передачи данных в графические ресурсы и из них.
- [`image\gpu\SDL_ReleaseGPUBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52946) — Освободить буфер после завершения использующих его операций.
- [`image\gpu\SDL_ReleaseGPUTransferBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53037) — Освободить буфер передачи после завершения использующих его операций.
- [`image\gpu\glBindBufferRangeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61833)
- [`image\gpu\glBufferAddressRangeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63170)
- [`image\gpu\glCreateBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67091)
- [`image\gpu\glCreateMemoryObjectsEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67130)
- [`image\gpu\glDeleteBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67698)
- [`image\gpu\glDeleteBuffersARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67711)
- [`image\gpu\glDeleteMemoryObjectsEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67814)
- [`image\gpu\glGenBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72171)
- [`image\gpu\glGenBuffersARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72184)
- [`image\gpu\glMakeBufferNonResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81834)
- [`image\gpu\glMakeBufferResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81846)
- [`image\gpu\glMakeNamedBufferNonResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81909)
- [`image\gpu\glMakeNamedBufferResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81921)
- [`image\gpu\sg_alloc_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5843)
- [`image\gpu\sg_dealloc_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6204)
- [`image\gpu\sg_destroy_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6276)
- [`image\gpu\sg_fail_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6451)
- [`image\gpu\sg_init_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6583)
- [`image\gpu\sg_make_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6684)
- [`image\gpu\sg_uninit_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7557)
- [`image\gpu\smemtrack_alloc`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L9066)

<a id="family-buffers-mapping"></a>
### Отображение памяти и видимость записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `buffer`, `transfer_buffer`, `target` | Буфер или объект памяти. target выбирает привязанный буфер OpenGL; buffer/buf задаёт конкретный объект. transfer_buffer используется для обмена CPU↔GPU. |
| `offset`, `length` | Смещение и длина диапазона буфера в байтах. Массивы offsets/sizes задают отдельный диапазон для каждого подключаемого буфера. |
| `access` | Флаги чтения/записи и поведения отображения памяти. |
| `cycle` | Разрешение использовать новое хранилище SDL, если прежнее ещё занято GPU. |

- [`image\gpu\SDL_MapGPUTransferBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51885)
- [`image\gpu\SDL_UnmapGPUTransferBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56504) — Снять отображение ранее отображённого передаточного буфера.
- [`image\gpu\glMapBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82096)
- [`image\gpu\glMapBufferARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82109)
- [`image\gpu\glMapBufferOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82122)
- [`image\gpu\glMapBufferRange`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82135)
- [`image\gpu\glMapBufferRangeEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82150)
- [`image\gpu\glMapNamedBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82277)
- [`image\gpu\glMapNamedBufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82290)
- [`image\gpu\glMapNamedBufferRange`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82303)
- [`image\gpu\glMapNamedBufferRangeEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82318)
- [`image\gpu\glMapObjectBufferATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82333)
- [`image\gpu\glUnmapBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100375)
- [`image\gpu\glUnmapBufferARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100387)
- [`image\gpu\glUnmapBufferOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100399)
- [`image\gpu\glUnmapNamedBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100411)
- [`image\gpu\glUnmapNamedBufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100423)
- [`image\gpu\glUnmapObjectBufferATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100435)

<a id="family-buffers-transfer"></a>
### Загрузка, копирование и чтение данных

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buffer`, `target` | Буфер или объект памяти. target выбирает привязанный буфер OpenGL; buffer/buf задаёт конкретный объект. transfer_buffer используется для обмена CPU↔GPU. |
| `offset`, `length`, `size`, `readOffset`, `writeOffset` | Смещение и длина диапазона буфера в байтах. Массивы offsets/sizes задают отдельный диапазон для каждого подключаемого буфера. |
| `data`, `pointer`, `value` | Входные байты для загрузки, выходная память для чтения либо значение заполнения. |
| `copy_pass`, `source`, `destination`, `readBuffer`, `writeBuffer`, `readTarget`, `writeTarget` | Проход копирования и описания исходного/целевого диапазона либо два буфера OpenGL. |
| `desc`, `usage`, `format`, `internalformat`, `type` | Описание обновления, предполагаемое использование памяти и формат элементов для очистки буфера. |
| `drawbuffer`, `depth`, `stencil`, `mask`, `preserve` | Выбранная цель очистки, значения depth/stencil и маски очищаемых/сохраняемых компонентов. |
| `cycle`, `gpuMask`, `readGpu`, `writeGpuMask` | Разрешение сменить занятое хранилище SDL либо выбор исходного GPU и маска GPU назначения. |

- [`image\gpu\SDL_CopyGPUBufferToBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44458) — Скопировать данные из одного буфера в другой.
- [`image\gpu\SDL_DownloadFromGPUBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45527) — Запланировать на GPU копирование данных из буфера в буфер передачи.
- [`image\gpu\SDL_UploadToGPUBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56621) — Загрузить данные из передаточного буфера в буфер GPU.
- [`image\gpu\glBufferData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63199)
- [`image\gpu\glBufferDataARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63214)
- [`image\gpu\glBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63336)
- [`image\gpu\glBufferSubDataARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63351)
- [`image\gpu\glClearBufferData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63522)
- [`image\gpu\glClearBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63538)
- [`image\gpu\glClearBufferfi`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63556)
- [`image\gpu\glClearBufferfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63571)
- [`image\gpu\glClearBufferiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63585)
- [`image\gpu\glClearBufferuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63599)
- [`image\gpu\glClearNamedBufferData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63745)
- [`image\gpu\glClearNamedBufferDataEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63761)
- [`image\gpu\glClearNamedBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63777)
- [`image\gpu\glClearNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63795)
- [`image\gpu\glCopyBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66196)
- [`image\gpu\glCopyBufferSubDataNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66212)
- [`image\gpu\glCopyNamedBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66560)
- [`image\gpu\glGetBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73102)
- [`image\gpu\glGetBufferSubDataARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73117)
- [`image\gpu\glGetNamedBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75335)
- [`image\gpu\glGetNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75350)
- [`image\gpu\glInvalidateBufferData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80487)
- [`image\gpu\glInvalidateBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80499)
- [`image\gpu\glLGPUNamedBufferSubDataNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81310)
- [`image\gpu\glMulticastBufferSubDataNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85383)
- [`image\gpu\glMulticastCopyBufferSubDataNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85399)
- [`image\gpu\glNamedBufferData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85593)
- [`image\gpu\glNamedBufferDataEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85608)
- [`image\gpu\glNamedBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85731)
- [`image\gpu\glNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85746)
- [`image\gpu\glNamedCopyBufferSubDataEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85761)
- [`image\gpu\glUpdateObjectBufferATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100460)
- [`image\gpu\glUploadGpuMaskNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100476)
- [`image\gpu\sg_copy_buffer_to_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6074)

<a id="family-buffers-binding"></a>
### Подключение буферов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buffer`, `buffers`, `target` | Буфер или объект памяти. target выбирает привязанный буфер OpenGL; buffer/buf задаёт конкретный объект. transfer_buffer используется для обмена CPU↔GPU. |
| `offset`, `offsets`, `size`, `sizes` | Смещение и длина диапазона буфера в байтах. Массивы offsets/sizes задают отдельный диапазон для каждого подключаемого буфера. |
| `compute_pass`, `render_pass`, `vaobj` | Вычислительный/графический проход или vertex array, в котором меняются привязки. |
| `binding`, `bindingindex`, `bindings`, `index`, `first`, `first_slot`, `count`, `num_bindings` | Номер привязки, начальный слот и количество последовательных привязок. bindings содержит их описания. |
| `storage_buffers` | Массив подключаемых storage-буферов. |
| `stride`, `strides`, `index_element_size` | Шаг записей вершин в байтах; index_element_size выбирает ширину индекса при индексированном рисовании. |

- [`image\gpu\SDL_BindGPUComputeStorageBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43733) — Привязать буферы хранения к вычислительному конвейеру только для чтения.
- [`image\gpu\SDL_BindGPUFragmentStorageBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43778) — Привязать буферы хранения к фрагментному шейдеру.
- [`image\gpu\SDL_BindGPUIndexBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43821) — Привязать индексный буфер для последующих команд отрисовки.
- [`image\gpu\SDL_BindGPUVertexBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43835) — Привязать вершинные буферы для последующих команд отрисовки.
- [`image\gpu\SDL_BindGPUVertexStorageBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43865) — Привязать буферы хранения к вершинному шейдеру.
- [`image\gpu\glBindBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61703)
- [`image\gpu\glBindBufferARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61716)
- [`image\gpu\glBindBufferBase`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61729)
- [`image\gpu\glBindBufferBaseEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61743)
- [`image\gpu\glBindBufferBaseNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61757)
- [`image\gpu\glBindBufferOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61771)
- [`image\gpu\glBindBufferOffsetNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61786)
- [`image\gpu\glBindBufferRange`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61801)
- [`image\gpu\glBindBufferRangeEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61817)
- [`image\gpu\glBindBuffersBase`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61849)
- [`image\gpu\glBindBuffersRange`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61864)
- [`image\gpu\glBindVertexBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62336)
- [`image\gpu\glBindVertexBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62351)
- [`image\gpu\glVertexArrayBindVertexBufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101491)

<a id="family-buffers-query"></a>
### Параметры и состояние буфера

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buffer`, `buffers`, `memoryObject`, `memory`, `target` | Буфер или объект памяти. target выбирает привязанный буфер OpenGL; buffer/buf задаёт конкретный объект. transfer_buffer используется для обмена CPU↔GPU. |
| `pname`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `program`, `bufferIndex`, `first`, `count`, `maxBuffers`, `numBuffers` | Программа/индекс привязки либо диапазон запросов. maxBuffers ограничивает выходной массив, numBuffers возвращает фактическое число буферов. |

- [`image\gpu\glExtGetBufferPointervQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70529)
- [`image\gpu\glExtGetBuffersQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70542)
- [`image\gpu\glGetActiveAtomicCounterBufferiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72661)
- [`image\gpu\glGetBufferParameteri64v`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73004)
- [`image\gpu\glGetBufferParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73018)
- [`image\gpu\glGetBufferParameterivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73032)
- [`image\gpu\glGetBufferParameterui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73046)
- [`image\gpu\glGetBufferPointerv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73060)
- [`image\gpu\glGetBufferPointervARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73074)
- [`image\gpu\glGetBufferPointervOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73088)
- [`image\gpu\glGetMemoryObjectDetachedResourcesuivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74921)
- [`image\gpu\glGetMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74937)
- [`image\gpu\glGetNamedBufferParameteri64v`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75251)
- [`image\gpu\glGetNamedBufferParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75265)
- [`image\gpu\glGetNamedBufferParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75279)
- [`image\gpu\glGetNamedBufferParameterui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75293)
- [`image\gpu\glGetNamedBufferPointerv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75307)
- [`image\gpu\glGetNamedBufferPointervEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75321)
- [`image\gpu\glGetObjectBufferfvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75602)
- [`image\gpu\glGetObjectBufferivATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75616)
- [`image\gpu\glIsBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80621)
- [`image\gpu\glIsBufferARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80633)
- [`image\gpu\glIsBufferResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80645)
- [`image\gpu\glIsMemoryObjectEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80830)
- [`image\gpu\glIsNamedBufferResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80855)
- [`image\gpu\glIsObjectBufferATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80880)

<a id="family-buffers-storage"></a>
### Память, размещение и параметры буфера

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buffer`, `memoryObject`, `memory`, `target` | Буфер или объект памяти. target выбирает привязанный буфер OpenGL; buffer/buf задаёт конкретный объект. transfer_buffer используется для обмена CPU↔GPU. |
| `offset`, `size`, `memOffset` | Смещение и длина диапазона буфера в байтах. Массивы offsets/sizes задают отдельный диапазон для каждого подключаемого буфера. |
| `data`, `pointer`, `clientBuffer` | Начальные данные, выходной адрес отображённой памяти или внешняя память клиента. |
| `flags`, `usage`, `commit` | Флаги хранения, ожидаемый способ использования и выделение/освобождение физических страниц sparse-буфера. |
| `pname`, `param`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |

- [`image\gpu\glBufferAttachMemoryNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63185)
- [`image\gpu\glBufferPageCommitmentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63229)
- [`image\gpu\glBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63244)
- [`image\gpu\glBufferParameteriAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63261)
- [`image\gpu\glBufferStorage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63275)
- [`image\gpu\glBufferStorageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63290)
- [`image\gpu\glBufferStorageExternalEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63305)
- [`image\gpu\glBufferStorageMemEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63321)
- [`image\gpu\glFreeObjectBufferATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72084)
- [`image\gpu\glMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83025)
- [`image\gpu\glNamedBufferAttachMemoryNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85579)
- [`image\gpu\glNamedBufferPageCommitmentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85623)
- [`image\gpu\glNamedBufferPageCommitmentEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85638)
- [`image\gpu\glNamedBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85653)
- [`image\gpu\glNamedBufferStorage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85670)
- [`image\gpu\glNamedBufferStorageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85685)
- [`image\gpu\glNamedBufferStorageExternalEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85700)
- [`image\gpu\glNamedBufferStorageMemEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85716)
- [`image\gpu\glNewObjectBufferATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86368)
- [`image\gpu\glResetMemoryObjectParameterNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92662)
- [`image\gpu\glResizeBuffersMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92699)

<a id="family-buffers-external"></a>
### Подключение внешней памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `memory` | Объект памяти GPU, которому передаётся внешнее хранилище. |
| `size` | Объём импортируемой памяти в байтах. |
| `fd`, `handle`, `name`, `handleType` | Дескриптор, handle или имя внешней памяти и тип этого идентификатора. |

- [`image\gpu\glImportMemoryFdEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80067)
- [`image\gpu\glImportMemoryWin32HandleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80082)
- [`image\gpu\glImportMemoryWin32NameEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80097)

<a id="family-buffers-layout"></a>
### Буферы массивов вершин

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `vaobj`, `bindingindex`, `first`, `count` | Vertex array, первая привязка и число изменяемых привязок. |
| `buffer`, `buffers` | Буфер вершин или массив буферов. |
| `offset`, `offsets`, `stride`, `strides` | Начальные смещения и шаги записей в байтах, отдельно для каждого буфера. |

- [`image\gpu\glVertexArrayElementBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101553)
- [`image\gpu\glVertexArrayVertexBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101851)
- [`image\gpu\glVertexArrayVertexBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101867)

<a id="family-buffers-samples"></a>
### Параметры буфера отсчётов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mask` | Маска разрешённых отсчётов multisampling, применяемая к маске каждого фрагмента. glTagSampleBufferSGIX отмечает текущий sample-buffer без аргументов. |

- [`image\gpu\glTagSampleBufferSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94716)
- [`image\gpu\glTbufferMask3DFX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94871)

<a id="family-buffers-paths"></a>
### Данные глифов в памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `fontData`, `fontSize` | Байты шрифта и их длина. |
| `fontTarget`, `faceIndex` | Формат источника шрифта и номер начертания в файле. |
| `firstGlyphIndex`, `numGlyphs`, `firstPathName` | Первый глиф, число глифов и первый идентификатор создаваемого пути. |
| `pathParameterTemplate`, `emScale` | Путь-образец параметров и масштаб единицы em. |

- [`image\gpu\glPathMemoryGlyphIndexArrayNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87245)

<a id="family-buffers-transient"></a>
### Запись временных буферов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf`, `desc` | Буфер и описание записываемого диапазона/содержимого. |

- [`image\gpu\sg_seal_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7499)
- [`image\gpu\sg_write_buffer_transient`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7756)
- [`image\gpu\sg_write_buffer_unsealed`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7768)

<a id="family-buffers-tracking"></a>
### Учёт выделенной памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ptr`, `user_data` | Освобождаемый адрес и данные настроенного выделителя памяти. |

- [`image\gpu\smemtrack_free`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L9079)
- [`image\gpu\smemtrack_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L9092)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
