# Буферы и передача данных

Буферы и передача данных — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L70158) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L3117) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\CreateGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L77941) — Создать буфер для графики или вычислений.
- [`image\gpu\CreateGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L77951) — Создать буфер передачи данных в графические ресурсы и из них.
- [`image\gpu\ReleaseGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L78039) — Освободить буфер после завершения использующих его операций.
- [`image\gpu\ReleaseGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L78046) — Освободить буфер передачи после завершения использующих его операций.
- [`image\gpu\glBindBufferRangeNV`](../../docs/core_catalog/bindings/image.lm2#L78339)
- [`image\gpu\glBufferAddressRangeNV`](../../docs/core_catalog/bindings/image.lm2#L78433)
- [`image\gpu\glCreateBuffers`](../../docs/core_catalog/bindings/image.lm2#L78682)
- [`image\gpu\glCreateMemoryObjectsEXT`](../../docs/core_catalog/bindings/image.lm2#L78685)
- [`image\gpu\glDeleteBuffers`](../../docs/core_catalog/bindings/image.lm2#L78725)
- [`image\gpu\glDeleteBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L78726)
- [`image\gpu\glDeleteMemoryObjectsEXT`](../../docs/core_catalog/bindings/image.lm2#L78734)
- [`image\gpu\glGenBuffers`](../../docs/core_catalog/bindings/image.lm2#L79052)
- [`image\gpu\glGenBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L79053)
- [`image\gpu\glMakeBufferNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79738)
- [`image\gpu\glMakeBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79739)
- [`image\gpu\glMakeNamedBufferNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79744)
- [`image\gpu\glMakeNamedBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79745)
- [`image\gpu\sg_alloc_buffer`](../../docs/core_catalog/bindings/image.lm2#L81639)
- [`image\gpu\sg_dealloc_buffer`](../../docs/core_catalog/bindings/image.lm2#L81668)
- [`image\gpu\sg_destroy_buffer`](../../docs/core_catalog/bindings/image.lm2#L81674)
- [`image\gpu\sg_fail_buffer`](../../docs/core_catalog/bindings/image.lm2#L81688)
- [`image\gpu\sg_init_buffer`](../../docs/core_catalog/bindings/image.lm2#L81699)
- [`image\gpu\sg_make_buffer`](../../docs/core_catalog/bindings/image.lm2#L81707)
- [`image\gpu\sg_uninit_buffer`](../../docs/core_catalog/bindings/image.lm2#L81780)
- [`image\gpu\smemtrack_alloc`](../../docs/core_catalog/bindings/image.lm2#L81893)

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

- [`image\gpu\MapGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L78029)
- [`image\gpu\UnmapGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L78105) — Снять отображение ранее отображённого передаточного буфера.
- [`image\gpu\glMapBuffer`](../../docs/core_catalog/bindings/image.lm2#L79756)
- [`image\gpu\glMapBufferARB`](../../docs/core_catalog/bindings/image.lm2#L79757)
- [`image\gpu\glMapBufferOES`](../../docs/core_catalog/bindings/image.lm2#L79758)
- [`image\gpu\glMapBufferRange`](../../docs/core_catalog/bindings/image.lm2#L79759)
- [`image\gpu\glMapBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L79760)
- [`image\gpu\glMapNamedBuffer`](../../docs/core_catalog/bindings/image.lm2#L79768)
- [`image\gpu\glMapNamedBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L79769)
- [`image\gpu\glMapNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L79770)
- [`image\gpu\glMapNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L79771)
- [`image\gpu\glMapObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L79772)
- [`image\gpu\glUnmapBuffer`](../../docs/core_catalog/bindings/image.lm2#L81006)
- [`image\gpu\glUnmapBufferARB`](../../docs/core_catalog/bindings/image.lm2#L81007)
- [`image\gpu\glUnmapBufferOES`](../../docs/core_catalog/bindings/image.lm2#L81008)
- [`image\gpu\glUnmapNamedBuffer`](../../docs/core_catalog/bindings/image.lm2#L81009)
- [`image\gpu\glUnmapNamedBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L81010)
- [`image\gpu\glUnmapObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L81011)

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

- [`image\gpu\CopyGPUBufferToBuffer`](../../docs/core_catalog/bindings/image.lm2#L77939) — Скопировать данные из одного буфера в другой.
- [`image\gpu\DownloadFromGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L77965) — Запланировать на GPU копирование данных из буфера в буфер передачи.
- [`image\gpu\UploadToGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L78109) — Загрузить данные из передаточного буфера в буфер GPU.
- [`image\gpu\glBufferData`](../../docs/core_catalog/bindings/image.lm2#L78435)
- [`image\gpu\glBufferDataARB`](../../docs/core_catalog/bindings/image.lm2#L78436)
- [`image\gpu\glBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L78444)
- [`image\gpu\glBufferSubDataARB`](../../docs/core_catalog/bindings/image.lm2#L78445)
- [`image\gpu\glClearBufferData`](../../docs/core_catalog/bindings/image.lm2#L78458)
- [`image\gpu\glClearBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L78459)
- [`image\gpu\glClearBufferfi`](../../docs/core_catalog/bindings/image.lm2#L78460)
- [`image\gpu\glClearBufferfv`](../../docs/core_catalog/bindings/image.lm2#L78461)
- [`image\gpu\glClearBufferiv`](../../docs/core_catalog/bindings/image.lm2#L78462)
- [`image\gpu\glClearBufferuiv`](../../docs/core_catalog/bindings/image.lm2#L78463)
- [`image\gpu\glClearNamedBufferData`](../../docs/core_catalog/bindings/image.lm2#L78474)
- [`image\gpu\glClearNamedBufferDataEXT`](../../docs/core_catalog/bindings/image.lm2#L78475)
- [`image\gpu\glClearNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L78476)
- [`image\gpu\glClearNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L78477)
- [`image\gpu\glCopyBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L78632)
- [`image\gpu\glCopyBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L78633)
- [`image\gpu\glCopyNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L78651)
- [`image\gpu\glGetBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L79119)
- [`image\gpu\glGetBufferSubDataARB`](../../docs/core_catalog/bindings/image.lm2#L79120)
- [`image\gpu\glGetNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L79275)
- [`image\gpu\glGetNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L79276)
- [`image\gpu\glInvalidateBufferData`](../../docs/core_catalog/bindings/image.lm2#L79634)
- [`image\gpu\glInvalidateBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L79635)
- [`image\gpu\glLGPUNamedBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L79698)
- [`image\gpu\glMulticastBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L79984)
- [`image\gpu\glMulticastCopyBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L79985)
- [`image\gpu\glNamedBufferData`](../../docs/core_catalog/bindings/image.lm2#L79997)
- [`image\gpu\glNamedBufferDataEXT`](../../docs/core_catalog/bindings/image.lm2#L79998)
- [`image\gpu\glNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L80006)
- [`image\gpu\glNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L80007)
- [`image\gpu\glNamedCopyBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L80008)
- [`image\gpu\glUpdateObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L81013)
- [`image\gpu\glUploadGpuMaskNVX`](../../docs/core_catalog/bindings/image.lm2#L81014)
- [`image\gpu\sg_copy_buffer_to_buffer`](../../docs/core_catalog/bindings/image.lm2#L81657)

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

- [`image\gpu\BindGPUComputeStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L77922) — Привязать буферы хранения к вычислительному конвейеру только для чтения.
- [`image\gpu\BindGPUFragmentStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L77925) — Привязать буферы хранения к фрагментному шейдеру.
- [`image\gpu\BindGPUIndexBuffer`](../../docs/core_catalog/bindings/image.lm2#L77928) — Привязать индексный буфер для последующих команд отрисовки.
- [`image\gpu\BindGPUVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L77929) — Привязать вершинные буферы для последующих команд отрисовки.
- [`image\gpu\BindGPUVertexStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L77931) — Привязать буферы хранения к вершинному шейдеру.
- [`image\gpu\glBindBuffer`](../../docs/core_catalog/bindings/image.lm2#L78330)
- [`image\gpu\glBindBufferARB`](../../docs/core_catalog/bindings/image.lm2#L78331)
- [`image\gpu\glBindBufferBase`](../../docs/core_catalog/bindings/image.lm2#L78332)
- [`image\gpu\glBindBufferBaseEXT`](../../docs/core_catalog/bindings/image.lm2#L78333)
- [`image\gpu\glBindBufferBaseNV`](../../docs/core_catalog/bindings/image.lm2#L78334)
- [`image\gpu\glBindBufferOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L78335)
- [`image\gpu\glBindBufferOffsetNV`](../../docs/core_catalog/bindings/image.lm2#L78336)
- [`image\gpu\glBindBufferRange`](../../docs/core_catalog/bindings/image.lm2#L78337)
- [`image\gpu\glBindBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L78338)
- [`image\gpu\glBindBuffersBase`](../../docs/core_catalog/bindings/image.lm2#L78340)
- [`image\gpu\glBindBuffersRange`](../../docs/core_catalog/bindings/image.lm2#L78341)
- [`image\gpu\glBindVertexBuffer`](../../docs/core_catalog/bindings/image.lm2#L78376)
- [`image\gpu\glBindVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L78377)
- [`image\gpu\glVertexArrayBindVertexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L81091)

<a id="family-buffers-query"></a>
### Параметры и состояние буфера

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buffer`, `buffers`, `memoryObject`, `memory`, `target` | Буфер или объект памяти. target выбирает привязанный буфер OpenGL; buffer/buf задаёт конкретный объект. transfer_buffer используется для обмена CPU↔GPU. |
| `pname`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `program`, `bufferIndex`, `first`, `count`, `maxBuffers`, `numBuffers` | Программа/индекс привязки либо диапазон запросов. maxBuffers ограничивает выходной массив, numBuffers возвращает фактическое число буферов. |

- [`image\gpu\glExtGetBufferPointervQCOM`](../../docs/core_catalog/bindings/image.lm2#L78935)
- [`image\gpu\glExtGetBuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L78936)
- [`image\gpu\glGetActiveAtomicCounterBufferiv`](../../docs/core_catalog/bindings/image.lm2#L79090)
- [`image\gpu\glGetBufferParameteri64v`](../../docs/core_catalog/bindings/image.lm2#L79112)
- [`image\gpu\glGetBufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79113)
- [`image\gpu\glGetBufferParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L79114)
- [`image\gpu\glGetBufferParameterui64vNV`](../../docs/core_catalog/bindings/image.lm2#L79115)
- [`image\gpu\glGetBufferPointerv`](../../docs/core_catalog/bindings/image.lm2#L79116)
- [`image\gpu\glGetBufferPointervARB`](../../docs/core_catalog/bindings/image.lm2#L79117)
- [`image\gpu\glGetBufferPointervOES`](../../docs/core_catalog/bindings/image.lm2#L79118)
- [`image\gpu\glGetMemoryObjectDetachedResourcesuivNV`](../../docs/core_catalog/bindings/image.lm2#L79247)
- [`image\gpu\glGetMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79248)
- [`image\gpu\glGetNamedBufferParameteri64v`](../../docs/core_catalog/bindings/image.lm2#L79269)
- [`image\gpu\glGetNamedBufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79270)
- [`image\gpu\glGetNamedBufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79271)
- [`image\gpu\glGetNamedBufferParameterui64vNV`](../../docs/core_catalog/bindings/image.lm2#L79272)
- [`image\gpu\glGetNamedBufferPointerv`](../../docs/core_catalog/bindings/image.lm2#L79273)
- [`image\gpu\glGetNamedBufferPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L79274)
- [`image\gpu\glGetObjectBufferfvATI`](../../docs/core_catalog/bindings/image.lm2#L79293)
- [`image\gpu\glGetObjectBufferivATI`](../../docs/core_catalog/bindings/image.lm2#L79294)
- [`image\gpu\glIsBuffer`](../../docs/core_catalog/bindings/image.lm2#L79643)
- [`image\gpu\glIsBufferARB`](../../docs/core_catalog/bindings/image.lm2#L79644)
- [`image\gpu\glIsBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79645)
- [`image\gpu\glIsMemoryObjectEXT`](../../docs/core_catalog/bindings/image.lm2#L79660)
- [`image\gpu\glIsNamedBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79662)
- [`image\gpu\glIsObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L79664)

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

- [`image\gpu\glBufferAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L78434)
- [`image\gpu\glBufferPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L78437)
- [`image\gpu\glBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L78438)
- [`image\gpu\glBufferParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78439)
- [`image\gpu\glBufferStorage`](../../docs/core_catalog/bindings/image.lm2#L78440)
- [`image\gpu\glBufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L78441)
- [`image\gpu\glBufferStorageExternalEXT`](../../docs/core_catalog/bindings/image.lm2#L78442)
- [`image\gpu\glBufferStorageMemEXT`](../../docs/core_catalog/bindings/image.lm2#L78443)
- [`image\gpu\glFreeObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L79046)
- [`image\gpu\glMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79821)
- [`image\gpu\glNamedBufferAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L79996)
- [`image\gpu\glNamedBufferPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L79999)
- [`image\gpu\glNamedBufferPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L80000)
- [`image\gpu\glNamedBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L80001)
- [`image\gpu\glNamedBufferStorage`](../../docs/core_catalog/bindings/image.lm2#L80002)
- [`image\gpu\glNamedBufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L80003)
- [`image\gpu\glNamedBufferStorageExternalEXT`](../../docs/core_catalog/bindings/image.lm2#L80004)
- [`image\gpu\glNamedBufferStorageMemEXT`](../../docs/core_catalog/bindings/image.lm2#L80005)
- [`image\gpu\glNewObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L80047)
- [`image\gpu\glResetMemoryObjectParameterNV`](../../docs/core_catalog/bindings/image.lm2#L80479)
- [`image\gpu\glResizeBuffersMESA`](../../docs/core_catalog/bindings/image.lm2#L80482)

<a id="family-buffers-external"></a>
### Подключение внешней памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `memory` | Объект памяти GPU, которому передаётся внешнее хранилище. |
| `size` | Объём импортируемой памяти в байтах. |
| `fd`, `handle`, `name`, `handleType` | Дескриптор, handle или имя внешней памяти и тип этого идентификатора. |

- [`image\gpu\glImportMemoryFdEXT`](../../docs/core_catalog/bindings/image.lm2#L79602)
- [`image\gpu\glImportMemoryWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L79603)
- [`image\gpu\glImportMemoryWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L79604)

<a id="family-buffers-layout"></a>
### Буферы массивов вершин

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `vaobj`, `bindingindex`, `first`, `count` | Vertex array, первая привязка и число изменяемых привязок. |
| `buffer`, `buffers` | Буфер вершин или массив буферов. |
| `offset`, `offsets`, `stride`, `strides` | Начальные смещения и шаги записей в байтах, отдельно для каждого буфера. |

- [`image\gpu\glVertexArrayElementBuffer`](../../docs/core_catalog/bindings/image.lm2#L81095)
- [`image\gpu\glVertexArrayVertexBuffer`](../../docs/core_catalog/bindings/image.lm2#L81114)
- [`image\gpu\glVertexArrayVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L81115)

<a id="family-buffers-samples"></a>
### Параметры буфера отсчётов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mask` | Маска разрешённых отсчётов multisampling, применяемая к маске каждого фрагмента. glTagSampleBufferSGIX отмечает текущий sample-buffer без аргументов. |

- [`image\gpu\glTagSampleBufferSGIX`](../../docs/core_catalog/bindings/image.lm2#L80628)
- [`image\gpu\glTbufferMask3DFX`](../../docs/core_catalog/bindings/image.lm2#L80640)

<a id="family-buffers-paths"></a>
### Данные глифов в памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `fontData`, `fontSize` | Байты шрифта и их длина. |
| `fontTarget`, `faceIndex` | Формат источника шрифта и номер начертания в файле. |
| `firstGlyphIndex`, `numGlyphs`, `firstPathName` | Первый глиф, число глифов и первый идентификатор создаваемого пути. |
| `pathParameterTemplate`, `emScale` | Путь-образец параметров и масштаб единицы em. |

- [`image\gpu\glPathMemoryGlyphIndexArrayNV`](../../docs/core_catalog/bindings/image.lm2#L80109)

<a id="family-buffers-transient"></a>
### Запись временных буферов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf`, `desc` | Буфер и описание записываемого диапазона/содержимого. |

- [`image\gpu\sg_seal_buffer`](../../docs/core_catalog/bindings/image.lm2#L81775)
- [`image\gpu\sg_write_buffer_transient`](../../docs/core_catalog/bindings/image.lm2#L81797)
- [`image\gpu\sg_write_buffer_unsealed`](../../docs/core_catalog/bindings/image.lm2#L81798)

<a id="family-buffers-tracking"></a>
### Учёт выделенной памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ptr`, `user_data` | Освобождаемый адрес и данные настроенного выделителя памяти. |

- [`image\gpu\smemtrack_free`](../../docs/core_catalog/bindings/image.lm2#L81894)
- [`image\gpu\smemtrack_info`](../../docs/core_catalog/bindings/image.lm2#L81895)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
