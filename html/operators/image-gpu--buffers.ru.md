# Буферы и передача данных

Буферы и передача данных — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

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

- `image\gpu\SDL_CreateGPUBuffer` — Создать буфер для графики или вычислений.
- `image\gpu\SDL_CreateGPUTransferBuffer` — Создать буфер передачи данных в графические ресурсы и из них.
- `image\gpu\SDL_ReleaseGPUBuffer` — Освободить буфер после завершения использующих его операций.
- `image\gpu\SDL_ReleaseGPUTransferBuffer` — Освободить буфер передачи после завершения использующих его операций.
- `image\gpu\glBindBufferRangeNV`
- `image\gpu\glBufferAddressRangeNV`
- `image\gpu\glCreateBuffers`
- `image\gpu\glCreateMemoryObjectsEXT`
- `image\gpu\glDeleteBuffers`
- `image\gpu\glDeleteBuffersARB`
- `image\gpu\glDeleteMemoryObjectsEXT`
- `image\gpu\glGenBuffers`
- `image\gpu\glGenBuffersARB`
- `image\gpu\glMakeBufferNonResidentNV`
- `image\gpu\glMakeBufferResidentNV`
- `image\gpu\glMakeNamedBufferNonResidentNV`
- `image\gpu\glMakeNamedBufferResidentNV`
- `image\gpu\sg_alloc_buffer`
- `image\gpu\sg_dealloc_buffer`
- `image\gpu\sg_destroy_buffer`
- `image\gpu\sg_fail_buffer`
- `image\gpu\sg_init_buffer`
- `image\gpu\sg_make_buffer`
- `image\gpu\sg_uninit_buffer`
- `image\gpu\smemtrack_alloc`

<a id="family-buffers-mapping"></a>
### Отображение памяти и видимость записи

- `image\gpu\SDL_MapGPUTransferBuffer`
- `image\gpu\SDL_UnmapGPUTransferBuffer` — Снять отображение ранее отображённого передаточного буфера.
- `image\gpu\glMapBuffer`
- `image\gpu\glMapBufferARB`
- `image\gpu\glMapBufferOES`
- `image\gpu\glMapBufferRange`
- `image\gpu\glMapBufferRangeEXT`
- `image\gpu\glMapNamedBuffer`
- `image\gpu\glMapNamedBufferEXT`
- `image\gpu\glMapNamedBufferRange`
- `image\gpu\glMapNamedBufferRangeEXT`
- `image\gpu\glMapObjectBufferATI`
- `image\gpu\glUnmapBuffer`
- `image\gpu\glUnmapBufferARB`
- `image\gpu\glUnmapBufferOES`
- `image\gpu\glUnmapNamedBuffer`
- `image\gpu\glUnmapNamedBufferEXT`
- `image\gpu\glUnmapObjectBufferATI`

<a id="family-buffers-transfer"></a>
### Загрузка, копирование и чтение данных

- `image\gpu\SDL_CopyGPUBufferToBuffer` — Скопировать данные из одного буфера в другой.
- `image\gpu\SDL_DownloadFromGPUBuffer` — Запланировать на GPU копирование данных из буфера в буфер передачи.
- `image\gpu\SDL_UploadToGPUBuffer` — Загрузить данные из передаточного буфера в буфер GPU.
- `image\gpu\glBufferData`
- `image\gpu\glBufferDataARB`
- `image\gpu\glBufferSubData`
- `image\gpu\glBufferSubDataARB`
- `image\gpu\glClearBufferData`
- `image\gpu\glClearBufferSubData`
- `image\gpu\glClearBufferfi`
- `image\gpu\glClearBufferfv`
- `image\gpu\glClearBufferiv`
- `image\gpu\glClearBufferuiv`
- `image\gpu\glClearNamedBufferData`
- `image\gpu\glClearNamedBufferDataEXT`
- `image\gpu\glClearNamedBufferSubData`
- `image\gpu\glClearNamedBufferSubDataEXT`
- `image\gpu\glCopyBufferSubData`
- `image\gpu\glCopyBufferSubDataNV`
- `image\gpu\glCopyNamedBufferSubData`
- `image\gpu\glGetBufferSubData`
- `image\gpu\glGetBufferSubDataARB`
- `image\gpu\glGetNamedBufferSubData`
- `image\gpu\glGetNamedBufferSubDataEXT`
- `image\gpu\glInvalidateBufferData`
- `image\gpu\glInvalidateBufferSubData`
- `image\gpu\glLGPUNamedBufferSubDataNVX`
- `image\gpu\glMulticastBufferSubDataNV`
- `image\gpu\glMulticastCopyBufferSubDataNV`
- `image\gpu\glNamedBufferData`
- `image\gpu\glNamedBufferDataEXT`
- `image\gpu\glNamedBufferSubData`
- `image\gpu\glNamedBufferSubDataEXT`
- `image\gpu\glNamedCopyBufferSubDataEXT`
- `image\gpu\glUpdateObjectBufferATI`
- `image\gpu\glUploadGpuMaskNVX`
- `image\gpu\sg_copy_buffer_to_buffer`

<a id="family-buffers-binding"></a>
### Подключение буферов

- `image\gpu\SDL_BindGPUComputeStorageBuffers` — Привязать буферы хранения к вычислительному конвейеру только для чтения.
- `image\gpu\SDL_BindGPUFragmentStorageBuffers` — Привязать буферы хранения к фрагментному шейдеру.
- `image\gpu\SDL_BindGPUIndexBuffer` — Привязать индексный буфер для последующих команд отрисовки.
- `image\gpu\SDL_BindGPUVertexBuffers` — Привязать вершинные буферы для последующих команд отрисовки.
- `image\gpu\SDL_BindGPUVertexStorageBuffers` — Привязать буферы хранения к вершинному шейдеру.
- `image\gpu\glBindBuffer`
- `image\gpu\glBindBufferARB`
- `image\gpu\glBindBufferBase`
- `image\gpu\glBindBufferBaseEXT`
- `image\gpu\glBindBufferBaseNV`
- `image\gpu\glBindBufferOffsetEXT`
- `image\gpu\glBindBufferOffsetNV`
- `image\gpu\glBindBufferRange`
- `image\gpu\glBindBufferRangeEXT`
- `image\gpu\glBindBuffersBase`
- `image\gpu\glBindBuffersRange`
- `image\gpu\glBindVertexBuffer`
- `image\gpu\glBindVertexBuffers`
- `image\gpu\glVertexArrayBindVertexBufferEXT`

<a id="family-buffers-query"></a>
### Параметры и состояние буфера

- `image\gpu\glExtGetBufferPointervQCOM`
- `image\gpu\glExtGetBuffersQCOM`
- `image\gpu\glGetActiveAtomicCounterBufferiv`
- `image\gpu\glGetBufferParameteri64v`
- `image\gpu\glGetBufferParameteriv`
- `image\gpu\glGetBufferParameterivARB`
- `image\gpu\glGetBufferParameterui64vNV`
- `image\gpu\glGetBufferPointerv`
- `image\gpu\glGetBufferPointervARB`
- `image\gpu\glGetBufferPointervOES`
- `image\gpu\glGetMemoryObjectDetachedResourcesuivNV`
- `image\gpu\glGetMemoryObjectParameterivEXT`
- `image\gpu\glGetNamedBufferParameteri64v`
- `image\gpu\glGetNamedBufferParameteriv`
- `image\gpu\glGetNamedBufferParameterivEXT`
- `image\gpu\glGetNamedBufferParameterui64vNV`
- `image\gpu\glGetNamedBufferPointerv`
- `image\gpu\glGetNamedBufferPointervEXT`
- `image\gpu\glGetObjectBufferfvATI`
- `image\gpu\glGetObjectBufferivATI`
- `image\gpu\glIsBuffer`
- `image\gpu\glIsBufferARB`
- `image\gpu\glIsBufferResidentNV`
- `image\gpu\glIsMemoryObjectEXT`
- `image\gpu\glIsNamedBufferResidentNV`
- `image\gpu\glIsObjectBufferATI`

<a id="family-buffers-storage"></a>
### Память, размещение и параметры буфера

- `image\gpu\glBufferAttachMemoryNV`
- `image\gpu\glBufferPageCommitmentARB`
- `image\gpu\glBufferPageCommitmentMemNV`
- `image\gpu\glBufferParameteriAPPLE`
- `image\gpu\glBufferStorage`
- `image\gpu\glBufferStorageEXT`
- `image\gpu\glBufferStorageExternalEXT`
- `image\gpu\glBufferStorageMemEXT`
- `image\gpu\glFreeObjectBufferATI`
- `image\gpu\glMemoryObjectParameterivEXT`
- `image\gpu\glNamedBufferAttachMemoryNV`
- `image\gpu\glNamedBufferPageCommitmentARB`
- `image\gpu\glNamedBufferPageCommitmentEXT`
- `image\gpu\glNamedBufferPageCommitmentMemNV`
- `image\gpu\glNamedBufferStorage`
- `image\gpu\glNamedBufferStorageEXT`
- `image\gpu\glNamedBufferStorageExternalEXT`
- `image\gpu\glNamedBufferStorageMemEXT`
- `image\gpu\glNewObjectBufferATI`
- `image\gpu\glResetMemoryObjectParameterNV`
- `image\gpu\glResizeBuffersMESA`

<a id="family-buffers-external"></a>
### Подключение внешней памяти

- `image\gpu\glImportMemoryFdEXT`
- `image\gpu\glImportMemoryWin32HandleEXT`
- `image\gpu\glImportMemoryWin32NameEXT`

<a id="family-buffers-layout"></a>
### Буферы массивов вершин

- `image\gpu\glVertexArrayElementBuffer`
- `image\gpu\glVertexArrayVertexBuffer`
- `image\gpu\glVertexArrayVertexBuffers`

<a id="family-buffers-samples"></a>
### Параметры буфера отсчётов

- `image\gpu\glTagSampleBufferSGIX`
- `image\gpu\glTbufferMask3DFX`

<a id="family-buffers-paths"></a>
### Данные глифов в памяти

- `image\gpu\glPathMemoryGlyphIndexArrayNV`

<a id="family-buffers-transient"></a>
### Запись временных буферов

- `image\gpu\sg_seal_buffer`
- `image\gpu\sg_write_buffer_transient`
- `image\gpu\sg_write_buffer_unsealed`

<a id="family-buffers-tracking"></a>
### Учёт выделенной памяти

- `image\gpu\smemtrack_free`
- `image\gpu\smemtrack_info`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
