# Буферы и передача данных

Буферы и передача данных — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L62738) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2834) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\CreateGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L27294) — Создать буфер для графики или вычислений.
- [`image\gpu\CreateGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L27324) — Создать буфер передачи данных в графические ресурсы и из них.
- [`image\gpu\ReleaseGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L27260) — Освободить буфер после завершения использующих его операций.
- [`image\gpu\ReleaseGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L27407) — Освободить буфер передачи после завершения использующих его операций.
- [`image\gpu\glBindBufferRangeNV`](../../docs/core_catalog/bindings/image.lm2#L23262)
- [`image\gpu\glBufferAddressRangeNV`](../../docs/core_catalog/bindings/image.lm2#L19792)
- [`image\gpu\glCreateBuffers`](../../docs/core_catalog/bindings/image.lm2#L4728)
- [`image\gpu\glCreateMemoryObjectsEXT`](../../docs/core_catalog/bindings/image.lm2#L4934)
- [`image\gpu\glDeleteBuffers`](../../docs/core_catalog/bindings/image.lm2#L4733)
- [`image\gpu\glDeleteBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L4738)
- [`image\gpu\glDeleteMemoryObjectsEXT`](../../docs/core_catalog/bindings/image.lm2#L4939)
- [`image\gpu\glGenBuffers`](../../docs/core_catalog/bindings/image.lm2#L4743)
- [`image\gpu\glGenBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L4748)
- [`image\gpu\glMakeBufferNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L31589)
- [`image\gpu\glMakeBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L31635)
- [`image\gpu\glMakeNamedBufferNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L29424)
- [`image\gpu\glMakeNamedBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L29455)
- [`image\gpu\sg_alloc_buffer`](../../docs/core_catalog/bindings/image.lm2#L64362)
- [`image\gpu\sg_dealloc_buffer`](../../docs/core_catalog/bindings/image.lm2#L64724)
- [`image\gpu\sg_destroy_buffer`](../../docs/core_catalog/bindings/image.lm2#L64729)
- [`image\gpu\sg_fail_buffer`](../../docs/core_catalog/bindings/image.lm2#L64734)
- [`image\gpu\sg_init_buffer`](../../docs/core_catalog/bindings/image.lm2#L63786)
- [`image\gpu\sg_make_buffer`](../../docs/core_catalog/bindings/image.lm2#L65443)
- [`image\gpu\sg_uninit_buffer`](../../docs/core_catalog/bindings/image.lm2#L64779)
- [`image\gpu\smemtrack_alloc`](../../docs/core_catalog/bindings/image.lm2#L63990)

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

- [`image\gpu\MapGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L7904)
- [`image\gpu\UnmapGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L27412) — Снять отображение ранее отображённого передаточного буфера.
- [`image\gpu\glMapBuffer`](../../docs/core_catalog/bindings/image.lm2#L31640)
- [`image\gpu\glMapBufferARB`](../../docs/core_catalog/bindings/image.lm2#L31645)
- [`image\gpu\glMapBufferOES`](../../docs/core_catalog/bindings/image.lm2#L31650)
- [`image\gpu\glMapBufferRange`](../../docs/core_catalog/bindings/image.lm2#L14935)
- [`image\gpu\glMapBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L14940)
- [`image\gpu\glMapNamedBuffer`](../../docs/core_catalog/bindings/image.lm2#L29460)
- [`image\gpu\glMapNamedBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L29465)
- [`image\gpu\glMapNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L14917)
- [`image\gpu\glMapNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L14922)
- [`image\gpu\glMapObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L29429)
- [`image\gpu\glUnmapBuffer`](../../docs/core_catalog/bindings/image.lm2#L31614)
- [`image\gpu\glUnmapBufferARB`](../../docs/core_catalog/bindings/image.lm2#L31619)
- [`image\gpu\glUnmapBufferOES`](../../docs/core_catalog/bindings/image.lm2#L31624)
- [`image\gpu\glUnmapNamedBuffer`](../../docs/core_catalog/bindings/image.lm2#L29434)
- [`image\gpu\glUnmapNamedBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L29439)
- [`image\gpu\glUnmapObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L29444)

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

- [`image\gpu\CopyGPUBufferToBuffer`](../../docs/core_catalog/bindings/image.lm2#L8102) — Скопировать данные из одного буфера в другой.
- [`image\gpu\DownloadFromGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L27189) — Запланировать на GPU копирование данных из буфера в буфер передачи.
- [`image\gpu\UploadToGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L8002) — Загрузить данные из передаточного буфера в буфер GPU.
- [`image\gpu\glBufferData`](../../docs/core_catalog/bindings/image.lm2#L15033)
- [`image\gpu\glBufferDataARB`](../../docs/core_catalog/bindings/image.lm2#L15038)
- [`image\gpu\glBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L14137)
- [`image\gpu\glBufferSubDataARB`](../../docs/core_catalog/bindings/image.lm2#L14142)
- [`image\gpu\glClearBufferData`](../../docs/core_catalog/bindings/image.lm2#L24403)
- [`image\gpu\glClearBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L19830)
- [`image\gpu\glClearBufferfi`](../../docs/core_catalog/bindings/image.lm2#L11098)
- [`image\gpu\glClearBufferfv`](../../docs/core_catalog/bindings/image.lm2#L11258)
- [`image\gpu\glClearBufferiv`](../../docs/core_catalog/bindings/image.lm2#L11263)
- [`image\gpu\glClearBufferuiv`](../../docs/core_catalog/bindings/image.lm2#L11268)
- [`image\gpu\glClearNamedBufferData`](../../docs/core_catalog/bindings/image.lm2#L24337)
- [`image\gpu\glClearNamedBufferDataEXT`](../../docs/core_catalog/bindings/image.lm2#L24342)
- [`image\gpu\glClearNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L19809)
- [`image\gpu\glClearNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L19814)
- [`image\gpu\glCopyBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L19952)
- [`image\gpu\glCopyBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L19957)
- [`image\gpu\glCopyNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L19933)
- [`image\gpu\glGetBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L14147)
- [`image\gpu\glGetBufferSubDataARB`](../../docs/core_catalog/bindings/image.lm2#L14152)
- [`image\gpu\glGetNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L14109)
- [`image\gpu\glGetNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L14114)
- [`image\gpu\glInvalidateBufferData`](../../docs/core_catalog/bindings/image.lm2#L29399)
- [`image\gpu\glInvalidateBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L14693)
- [`image\gpu\glLGPUNamedBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L19913)
- [`image\gpu\glMulticastBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L19918)
- [`image\gpu\glMulticastCopyBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L24306)
- [`image\gpu\glNamedBufferData`](../../docs/core_catalog/bindings/image.lm2#L14997)
- [`image\gpu\glNamedBufferDataEXT`](../../docs/core_catalog/bindings/image.lm2#L15002)
- [`image\gpu\glNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L14119)
- [`image\gpu\glNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L14124)
- [`image\gpu\glNamedCopyBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L19938)
- [`image\gpu\glUpdateObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L18945)
- [`image\gpu\glUploadGpuMaskNVX`](../../docs/core_catalog/bindings/image.lm2#L30387)
- [`image\gpu\sg_copy_buffer_to_buffer`](../../docs/core_catalog/bindings/image.lm2#L65428)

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

- [`image\gpu\BindGPUComputeStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L7647) — Привязать буферы хранения к вычислительному конвейеру только для чтения.
- [`image\gpu\BindGPUFragmentStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L7699) — Привязать буферы хранения к фрагментному шейдеру.
- [`image\gpu\BindGPUIndexBuffer`](../../docs/core_catalog/bindings/image.lm2#L7988) — Привязать индексный буфер для последующих команд отрисовки.
- [`image\gpu\BindGPUVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L7686) — Привязать вершинные буферы для последующих команд отрисовки.
- [`image\gpu\BindGPUVertexStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L7704) — Привязать буферы хранения к вершинному шейдеру.
- [`image\gpu\glBindBuffer`](../../docs/core_catalog/bindings/image.lm2#L31692)
- [`image\gpu\glBindBufferARB`](../../docs/core_catalog/bindings/image.lm2#L31697)
- [`image\gpu\glBindBufferBase`](../../docs/core_catalog/bindings/image.lm2#L31876)
- [`image\gpu\glBindBufferBaseEXT`](../../docs/core_catalog/bindings/image.lm2#L31881)
- [`image\gpu\glBindBufferBaseNV`](../../docs/core_catalog/bindings/image.lm2#L31886)
- [`image\gpu\glBindBufferOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L23120)
- [`image\gpu\glBindBufferOffsetNV`](../../docs/core_catalog/bindings/image.lm2#L23125)
- [`image\gpu\glBindBufferRange`](../../docs/core_catalog/bindings/image.lm2#L23252)
- [`image\gpu\glBindBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L23257)
- [`image\gpu\glBindBuffersBase`](../../docs/core_catalog/bindings/image.lm2#L18519)
- [`image\gpu\glBindBuffersRange`](../../docs/core_catalog/bindings/image.lm2#L18842)
- [`image\gpu\glBindVertexBuffer`](../../docs/core_catalog/bindings/image.lm2#L19752)
- [`image\gpu\glBindVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L12023)
- [`image\gpu\glVertexArrayBindVertexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23197)

<a id="family-buffers-query"></a>
### Параметры и состояние буфера

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buffer`, `buffers`, `memoryObject`, `memory`, `target` | Буфер или объект памяти. target выбирает привязанный буфер OpenGL; buffer/buf задаёт конкретный объект. transfer_buffer используется для обмена CPU↔GPU. |
| `pname`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `program`, `bufferIndex`, `first`, `count`, `maxBuffers`, `numBuffers` | Программа/индекс привязки либо диапазон запросов. maxBuffers ограничивает выходной массив, numBuffers возвращает фактическое число буферов. |

- [`image\gpu\glExtGetBufferPointervQCOM`](../../docs/core_catalog/bindings/image.lm2#L16428)
- [`image\gpu\glExtGetBuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L7365)
- [`image\gpu\glGetActiveAtomicCounterBufferiv`](../../docs/core_catalog/bindings/image.lm2#L23456)
- [`image\gpu\glGetBufferParameteri64v`](../../docs/core_catalog/bindings/image.lm2#L21340)
- [`image\gpu\glGetBufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L21345)
- [`image\gpu\glGetBufferParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L21350)
- [`image\gpu\glGetBufferParameterui64vNV`](../../docs/core_catalog/bindings/image.lm2#L21355)
- [`image\gpu\glGetBufferPointerv`](../../docs/core_catalog/bindings/image.lm2#L21360)
- [`image\gpu\glGetBufferPointervARB`](../../docs/core_catalog/bindings/image.lm2#L21365)
- [`image\gpu\glGetBufferPointervOES`](../../docs/core_catalog/bindings/image.lm2#L21370)
- [`image\gpu\glGetMemoryObjectDetachedResourcesuivNV`](../../docs/core_catalog/bindings/image.lm2#L18296)
- [`image\gpu\glGetMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L20632)
- [`image\gpu\glGetNamedBufferParameteri64v`](../../docs/core_catalog/bindings/image.lm2#L20023)
- [`image\gpu\glGetNamedBufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L20028)
- [`image\gpu\glGetNamedBufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L20033)
- [`image\gpu\glGetNamedBufferParameterui64vNV`](../../docs/core_catalog/bindings/image.lm2#L20038)
- [`image\gpu\glGetNamedBufferPointerv`](../../docs/core_catalog/bindings/image.lm2#L20043)
- [`image\gpu\glGetNamedBufferPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L20048)
- [`image\gpu\glGetObjectBufferfvATI`](../../docs/core_catalog/bindings/image.lm2#L20053)
- [`image\gpu\glGetObjectBufferivATI`](../../docs/core_catalog/bindings/image.lm2#L20058)
- [`image\gpu\glIsBuffer`](../../docs/core_catalog/bindings/image.lm2#L29404)
- [`image\gpu\glIsBufferARB`](../../docs/core_catalog/bindings/image.lm2#L29409)
- [`image\gpu\glIsBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L31584)
- [`image\gpu\glIsMemoryObjectEXT`](../../docs/core_catalog/bindings/image.lm2#L30408)
- [`image\gpu\glIsNamedBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L29414)
- [`image\gpu\glIsObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L29419)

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

- [`image\gpu\glBufferAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L19650)
- [`image\gpu\glBufferPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L14903)
- [`image\gpu\glBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L14442)
- [`image\gpu\glBufferParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L17447)
- [`image\gpu\glBufferStorage`](../../docs/core_catalog/bindings/image.lm2#L15015)
- [`image\gpu\glBufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L15020)
- [`image\gpu\glBufferStorageExternalEXT`](../../docs/core_catalog/bindings/image.lm2#L14095)
- [`image\gpu\glBufferStorageMemEXT`](../../docs/core_catalog/bindings/image.lm2#L15104)
- [`image\gpu\glFreeObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L29394)
- [`image\gpu\glMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L20637)
- [`image\gpu\glNamedBufferAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L19536)
- [`image\gpu\glNamedBufferPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L14885)
- [`image\gpu\glNamedBufferPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L14890)
- [`image\gpu\glNamedBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L14427)
- [`image\gpu\glNamedBufferStorage`](../../docs/core_catalog/bindings/image.lm2#L14979)
- [`image\gpu\glNamedBufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L14984)
- [`image\gpu\glNamedBufferStorageExternalEXT`](../../docs/core_catalog/bindings/image.lm2#L14081)
- [`image\gpu\glNamedBufferStorageMemEXT`](../../docs/core_catalog/bindings/image.lm2#L15091)
- [`image\gpu\glNewObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L5503)
- [`image\gpu\glResetMemoryObjectParameterNV`](../../docs/core_catalog/bindings/image.lm2#L30419)
- [`image\gpu\glResizeBuffersMESA`](../../docs/core_catalog/bindings/image.lm2#L24837)

<a id="family-buffers-external"></a>
### Подключение внешней памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `memory` | Объект памяти GPU, которому передаётся внешнее хранилище. |
| `size` | Объём импортируемой памяти в байтах. |
| `fd`, `handle`, `name`, `handleType` | Дескриптор, handle или имя внешней памяти и тип этого идентификатора. |

- [`image\gpu\glImportMemoryFdEXT`](../../docs/core_catalog/bindings/image.lm2#L15077)
- [`image\gpu\glImportMemoryWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L15118)
- [`image\gpu\glImportMemoryWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L15131)

<a id="family-buffers-layout"></a>
### Буферы массивов вершин

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `vaobj`, `bindingindex`, `first`, `count` | Vertex array, первая привязка и число изменяемых привязок. |
| `buffer`, `buffers` | Буфер вершин или массив буферов. |
| `offset`, `offsets`, `stride`, `strides` | Начальные смещения и шаги записей в байтах, отдельно для каждого буфера. |

- [`image\gpu\glVertexArrayElementBuffer`](../../docs/core_catalog/bindings/image.lm2#L32466)
- [`image\gpu\glVertexArrayVertexBuffer`](../../docs/core_catalog/bindings/image.lm2#L23202)
- [`image\gpu\glVertexArrayVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L18857)

<a id="family-buffers-samples"></a>
### Параметры буфера отсчётов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mask` | Маска разрешённых отсчётов multisampling, применяемая к маске каждого фрагмента. glTagSampleBufferSGIX отмечает текущий sample-buffer без аргументов. |

- [`image\gpu\glTagSampleBufferSGIX`](../../docs/core_catalog/bindings/image.lm2#L24867)
- [`image\gpu\glTbufferMask3DFX`](../../docs/core_catalog/bindings/image.lm2#L30382)

<a id="family-buffers-paths"></a>
### Данные глифов в памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `fontData`, `fontSize` | Байты шрифта и их длина. |
| `fontTarget`, `faceIndex` | Формат источника шрифта и номер начертания в файле. |
| `firstGlyphIndex`, `numGlyphs`, `firstPathName` | Первый глиф, число глифов и первый идентификатор создаваемого пути. |
| `pathParameterTemplate`, `emScale` | Путь-образец параметров и масштаб единицы em. |

- [`image\gpu\glPathMemoryGlyphIndexArrayNV`](../../docs/core_catalog/bindings/image.lm2#L19976)

<a id="family-buffers-transient"></a>
### Запись временных буферов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf`, `desc` | Буфер и описание записываемого диапазона/содержимого. |

- [`image\gpu\sg_seal_buffer`](../../docs/core_catalog/bindings/image.lm2#L64774)
- [`image\gpu\sg_write_buffer_transient`](../../docs/core_catalog/bindings/image.lm2#L65508)
- [`image\gpu\sg_write_buffer_unsealed`](../../docs/core_catalog/bindings/image.lm2#L65513)

<a id="family-buffers-tracking"></a>
### Учёт выделенной памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ptr`, `user_data` | Освобождаемый адрес и данные настроенного выделителя памяти. |

- [`image\gpu\smemtrack_free`](../../docs/core_catalog/bindings/image.lm2#L65636)
- [`image\gpu\smemtrack_info`](../../docs/core_catalog/bindings/image.lm2#L64662)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
