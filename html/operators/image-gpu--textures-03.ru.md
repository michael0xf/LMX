# Текстуры, изображения и sampler — 3

Текстуры, изображения и sampler — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-textures"></a>
## Текстуры, изображения и sampler

Текстура задаёт размеры и формат изображения, sampler — правила чтения, фильтрации и обработки границ. После выделения хранилища загрузите пиксели, настройте нужные уровни детализации и подключите ресурс к использующей его стадии.

<a id="family-textures-lifetime"></a>
### Создание, размеры и хранилище

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `smg` | Sampler Sokol, ранее полученный через sg_alloc_sampler; sg_init_sampler заполняет его по desc. |
| `texture`, `img`, `smp`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `width`, `height`, `depth`, `layers`, `levels`, `samples`, `fixedSampleLocations`, `fixedsamplelocations` | Размеры текстуры, слои и mip-уровни. level/lod выбирает уровень; samples задаёт число отсчётов multisampling, fixedSampleLocations — фиксированность их расположения. В SDL depth_or_layer_count означает глубину 3D или число слоёв массива. |
| `internalformat`, `internalFormat` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `desc`, `flags` | Описание текстуры/sampler, назначение хранения и разрешённый доступ. |
| `memory`, `offset` | Объект внешней памяти со смещением в байтах либо существующее нативное изображение/поверхность. |

- [`image\gpu\glTextureStorage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97915)
- [`image\gpu\glTextureStorage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97930)
- [`image\gpu\glTextureStorage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97946)
- [`image\gpu\glTextureStorage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97962)
- [`image\gpu\glTextureStorage2DMultisample`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97979)
- [`image\gpu\glTextureStorage2DMultisampleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97996)
- [`image\gpu\glTextureStorage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98014)
- [`image\gpu\glTextureStorage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98031)
- [`image\gpu\glTextureStorage3DMultisample`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98049)
- [`image\gpu\glTextureStorage3DMultisampleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98067)
- [`image\gpu\glTextureStorageMem1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98086)
- [`image\gpu\glTextureStorageMem2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98103)
- [`image\gpu\glTextureStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98121)
- [`image\gpu\glTextureStorageMem3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98140)
- [`image\gpu\glTextureStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98159)
- [`image\gpu\glTextureStorageSparseAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98179)
- [`image\gpu\sg_alloc_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5854)
- [`image\gpu\sg_alloc_sampler`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5876)
- [`image\gpu\sg_dealloc_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6216)
- [`image\gpu\sg_dealloc_sampler`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6240)
- [`image\gpu\sg_destroy_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6288)
- [`image\gpu\sg_destroy_sampler`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6312)
- [`image\gpu\sg_fail_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6463)
- [`image\gpu\sg_fail_sampler`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6487)
- [`image\gpu\sg_init_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6596)
- [`image\gpu\sg_init_sampler`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6622)
- [`image\gpu\sg_make_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6738)
- [`image\gpu\sg_make_sampler`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6762)
- [`image\gpu\sg_uninit_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7569)
- [`image\gpu\sg_uninit_sampler`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7593)

<a id="family-textures-pixels"></a>
### Передача и чтение пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `desc` | Описание переноса/записи Sokol: исходный и целевой ресурс, область изображения и размещение данных. |
| `texture`, `img`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `xoffset`, `yoffset`, `zoffset`, `width`, `height`, `depth` | Начало и размеры области в пикселях или текселях. src/dst относятся к исходному и целевому изображению; для 3D задаётся также глубина. |
| `format`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `pixels` | Пиксельная память: вход для Upload/Image/SubImage, выход для Get/Read. При подключённом pixel-buffer объекте адрес может задавать смещение в этом буфере. |
| `level` | Mip-уровень, слой или грань кубической текстуры; sourceBaseLevel/sourceLevelCount задают диапазон уровней. |

- [`image\gpu\glTextureSubImage1D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98198)
- [`image\gpu\glTextureSubImage1DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98216)
- [`image\gpu\glTextureSubImage2D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98235)
- [`image\gpu\glTextureSubImage2DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98255)
- [`image\gpu\glTextureSubImage3D`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98276)
- [`image\gpu\glTextureSubImage3DEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98298)
- [`image\gpu\sg_copy_buffer_to_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6086)
- [`image\gpu\sg_copy_image_to_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6098)
- [`image\gpu\sg_seal_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7511)
- [`image\gpu\sg_write_image_transient`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7780)
- [`image\gpu\sg_write_image_unsealed`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7792)

<a id="family-textures-sampling"></a>
### Sampler, фильтрация и параметры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `pname`, `param`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |

- [`image\gpu\glTextureParameterIivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97727)
- [`image\gpu\glTextureParameterIuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97742)
- [`image\gpu\glTextureParameterIuivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97756)
- [`image\gpu\glTextureParameterf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97771)
- [`image\gpu\glTextureParameterfEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97785)
- [`image\gpu\glTextureParameterfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97800)
- [`image\gpu\glTextureParameterfvEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97814)
- [`image\gpu\glTextureParameteri`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97829)
- [`image\gpu\glTextureParameteriEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97843)
- [`image\gpu\glTextureParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97858)
- [`image\gpu\glTextureParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97872)

<a id="family-textures-binding"></a>
### Подключение текстур

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `smp` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `tex_view` | Представление текстуры, подключаемое к текущему слоту Sokol. |

- [`image\gpu\sgl_disable_texture`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8048)
- [`image\gpu\sgl_enable_texture`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8082)
- [`image\gpu\sgl_texture`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8545)

<a id="family-textures-coordinates"></a>
### Текстурные координаты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texunit` | Текстурный слот или объект, для которого задаются/читаются координаты. |
| `buffer`, `offset`, `stride`, `size`, `type`, `vaobj` | Массив координат либо буфер со смещением; size задаёт число компонентов, type — их тип, stride — шаг записи в байтах. vaobj выбирает vertex array. |

- [`image\gpu\glVertexArrayMultiTexCoordOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101598)
- [`image\gpu\glVertexArrayTexCoordOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101688)

<a id="family-textures-access"></a>
### Доступ к пикселям и обновление

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `level` | Текстура, mip-уровень и изменяемая область; surface получает поверхность для записи пикселей. |

- [`image\gpu\glUnmapTexture2DINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100447)

<a id="family-textures-view"></a>
### Представления и размещение памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `internalformat` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `length`, `pointer` | Буфер/объект памяти, смещение и длина диапазона в байтах; pointer — адрес внешней памяти. |
| `origtexture`, `minlevel`, `numlevels`, `minlayer`, `numlayers` | Исходная текстура и диапазоны mip-уровней/слоёв, доступные через новое представление. |

- [`image\gpu\glTextureRangeAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97887)
- [`image\gpu\glTextureView`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98321)
- [`image\gpu\glTextureViewEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98340)
- [`image\gpu\glTextureViewOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98359)

<a id="family-textures-coordinates-extra"></a>
### Координаты и матрица текстуры

**Аргументы**

Аргументов нет: метод выбирает стек матрицы текстуры для следующих матричных операций.

- [`image\gpu\sgl_matrix_mode_texture`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8279)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
