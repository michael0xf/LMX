# Текстуры, изображения и sampler — 3

Текстуры, изображения и sampler — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L50695) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2277) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\glTextureStorage1D`](../../docs/core_catalog/bindings/image.lm2#L36766)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureStorage1D(texture := input_texture; levels := input_levels; internalformat := input_internalformat; width := input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3064)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a49067dc1ad50c47).

- [`image\gpu\glTextureStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L30576)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureStorage1DEXT(texture := input_texture; target := input_target; levels := input_levels; internalformat := input_internalformat; width := input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7596)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c4ddb41512068800).

- [`image\gpu\glTextureStorage2D`](../../docs/core_catalog/bindings/image.lm2#L36810)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureStorage2D(texture := input_texture; levels := input_levels; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fa120261c568fdc).

- [`image\gpu\glTextureStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L30596)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureStorage2DEXT(texture := input_texture; target := input_target; levels := input_levels; internalformat := input_internalformat; width := input_width; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7597)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee300f0c4d16cb2f).

- [`image\gpu\glTextureStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L36830)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureStorage2DMultisample(texture := input_texture; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height; fixedsamplelocations := input_fixedsamplelocations)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3067)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8f0931bd0eb2f01).

- [`image\gpu\glTextureStorage2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L30618)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureStorage2DMultisampleEXT(texture := input_texture; target := input_target; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height; fixedsamplelocations := input_fixedsamplelocations)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7599)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b65c34763b513b2).

- [`image\gpu\glTextureStorage3D`](../../docs/core_catalog/bindings/image.lm2#L36874)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureStorage3D(texture := input_texture; levels := input_levels; internalformat := input_internalformat; width := input_width; height := input_height; depth := input_depth)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3066)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14cb2c6906b66861).

- [`image\gpu\glTextureStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L30640)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureStorage3DEXT(texture := input_texture; target := input_target; levels := input_levels; internalformat := input_internalformat; width := input_width; height := input_height; depth := input_depth)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7598)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_244b78ac088e02ab).

- [`image\gpu\glTextureStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L36922)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureStorage3DMultisample(texture := input_texture; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height; depth := input_depth; fixedsamplelocations := input_fixedsamplelocations)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3068)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc8e671850650568).

- [`image\gpu\glTextureStorage3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L30664)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureStorage3DMultisampleEXT(texture := input_texture; target := input_target; samples := input_samples; internalformat := input_internalformat; width := input_width; height := input_height; depth := input_depth; fixedsamplelocations := input_fixedsamplelocations)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7600)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3e15853b3fc7097c).

- [`image\gpu\glTextureStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L36988)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureStorageMem1DEXT(texture := input_texture; levels := input_levels; internalFormat := input_internalFormat; width := input_width; memory := input_memory; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8092)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce3099a4527088ce).

- [`image\gpu\glTextureStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L36968)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureStorageMem2DEXT(texture := input_texture; levels := input_levels; internalFormat := input_internalFormat; width := input_width; height := input_height; memory := input_memory; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8086)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28ff63d491eb7562).

- [`image\gpu\glTextureStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L36854)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureStorageMem2DMultisampleEXT(texture := input_texture; samples := input_samples; internalFormat := input_internalFormat; width := input_width; height := input_height; fixedSampleLocations := input_fixedSampleLocations; memory := input_memory; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8087)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d62abb6dfa20ba7d).

- [`image\gpu\glTextureStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L36946)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureStorageMem3DEXT(texture := input_texture; levels := input_levels; internalFormat := input_internalFormat; width := input_width; height := input_height; depth := input_depth; memory := input_memory; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8088)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6382b4dd43a5736).

- [`image\gpu\glTextureStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L36900)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureStorageMem3DMultisampleEXT(texture := input_texture; samples := input_samples; internalFormat := input_internalFormat; width := input_width; height := input_height; depth := input_depth; fixedSampleLocations := input_fixedSampleLocations; memory := input_memory; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8089)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3abe885e6df743a9).

- [`image\gpu\glTextureStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L29277)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureStorageSparseAMD(texture := input_texture; target := input_target; internalFormat := input_internalFormat; width := input_width; height := input_height; depth := input_depth; layers := input_layers; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6055)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_50bc7dd6092abd58).

- [`image\gpu\sg_alloc_image`](../../docs/core_catalog/bindings/image.lm2#L54283)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_alloc_image()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gfx.h:6392](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6392)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8c88be59670521a9).

- [`image\gpu\sg_alloc_sampler`](../../docs/core_catalog/bindings/image.lm2#L54315)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_alloc_sampler()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gfx.h:6393](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6393)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7a597791f21655cb).

- [`image\gpu\sg_dealloc_image`](../../docs/core_catalog/bindings/image.lm2#L51721)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_dealloc_image(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6398](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6398)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e64146c6302a9b9b).

- [`image\gpu\sg_dealloc_sampler`](../../docs/core_catalog/bindings/image.lm2#L51913)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_dealloc_sampler(smp := input_smp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6399](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6399)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3c36098b6bbc2f48).

- [`image\gpu\sg_destroy_image`](../../docs/core_catalog/bindings/image.lm2#L51726)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_destroy_image(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6304](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6304)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_798d598ceb158854).

- [`image\gpu\sg_destroy_sampler`](../../docs/core_catalog/bindings/image.lm2#L51918)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_destroy_sampler(smp := input_smp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6305](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6305)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e462f309b0f61cec).

- [`image\gpu\sg_fail_image`](../../docs/core_catalog/bindings/image.lm2#L51731)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_fail_image(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6416](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6416)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1b26ca9499806324).

- [`image\gpu\sg_fail_sampler`](../../docs/core_catalog/bindings/image.lm2#L51923)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_fail_sampler(smp := input_smp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6417](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6417)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c8deac8957defbb8).

- [`image\gpu\sg_init_image`](../../docs/core_catalog/bindings/image.lm2#L53302)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_init_image(img := input_img; desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6404](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6404)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bf8bf5c38ced686b).

- [`image\gpu\sg_init_sampler`](../../docs/core_catalog/bindings/image.lm2#L53354)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_init_sampler(smg := input_smg; desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6405](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6405)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_acf346912ad5c88d).

- [`image\gpu\sg_make_image`](../../docs/core_catalog/bindings/image.lm2#L51056)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_make_image(desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6298](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6298)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_cce7d56c35ad349b).

- [`image\gpu\sg_make_sampler`](../../docs/core_catalog/bindings/image.lm2#L51114)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_make_sampler(desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6299](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6299)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_cbc97fa46b0773bf).

- [`image\gpu\sg_uninit_image`](../../docs/core_catalog/bindings/image.lm2#L51741)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_uninit_image(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6410](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6410)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_55480fb33cc4b4a7).

- [`image\gpu\sg_uninit_sampler`](../../docs/core_catalog/bindings/image.lm2#L51928)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_uninit_sampler(smp := input_smp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6411](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6411)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bf5c4c73be54a675).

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

- [`image\gpu\glTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L34871)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureSubImage1D(texture := input_texture; level := input_level; xoffset := input_xoffset; width := input_width; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3069)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_238befc4d7da98df).

- [`image\gpu\glTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L30346)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureSubImage1DEXT(texture := input_texture; target := input_target; level := input_level; xoffset := input_xoffset; width := input_width; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7378)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc5e2d2997732484).

- [`image\gpu\glTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L34849)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureSubImage2D(texture := input_texture; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; width := input_width; height := input_height; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3070)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2bec1fa1a94467e).

- [`image\gpu\glTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L30322)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureSubImage2DEXT(texture := input_texture; target := input_target; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; width := input_width; height := input_height; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7379)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b4531bd815a6bc28).

- [`image\gpu\glTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L34628)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureSubImage3D(texture := input_texture; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; zoffset := input_zoffset; width := input_width; height := input_height; depth := input_depth; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3071)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cf682fa7f4514273).

- [`image\gpu\glTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L30103)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureSubImage3DEXT(texture := input_texture; target := input_target; level := input_level; xoffset := input_xoffset; yoffset := input_yoffset; zoffset := input_zoffset; width := input_width; height := input_height; depth := input_depth; format := input_format; type := input_type; pixels := input_pixels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7390)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad69710383329f3a).

- [`image\gpu\sg_copy_buffer_to_image`](../../docs/core_catalog/bindings/image.lm2#L51027)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_copy_buffer_to_image(desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6335](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6335)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c78ffec26a83a3f8).

- [`image\gpu\sg_copy_image_to_image`](../../docs/core_catalog/bindings/image.lm2#L51036)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_copy_image_to_image(desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6336](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6336)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9ae0a1c3111dc8ee).

- [`image\gpu\sg_seal_image`](../../docs/core_catalog/bindings/image.lm2#L51736)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_seal_image(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6333](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6333)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1f2fd7aa907fe1c5).

- [`image\gpu\sg_write_image_transient`](../../docs/core_catalog/bindings/image.lm2#L51195)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_write_image_transient(desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6329](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6329)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3697aeb466c2e525).

- [`image\gpu\sg_write_image_unsealed`](../../docs/core_catalog/bindings/image.lm2#L51200)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_write_image_unsealed(desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6331](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6331)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5682a9234617a733).

<a id="family-textures-sampling"></a>
### Sampler, фильтрация и параметры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `pname`, `param`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |

- [`image\gpu\glTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L29433)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureParameterIivEXT(texture := input_texture; target := input_target; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7491)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73f632c85379eb00).

- [`image\gpu\glTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L31844)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureParameterIuiv(texture := input_texture; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3082)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ddb8099dd7330a88).

- [`image\gpu\glTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L29457)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureParameterIuivEXT(texture := input_texture; target := input_target; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7492)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a5e192bc1902db8).

- [`image\gpu\glTextureParameterf`](../../docs/core_catalog/bindings/image.lm2#L29650)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureParameterf(texture := input_texture; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3078)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98060faf93e8e81c).

- [`image\gpu\glTextureParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L29237)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureParameterfEXT(texture := input_texture; target := input_target; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7372)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_254d160454d5ae87).

- [`image\gpu\glTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L31664)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureParameterfv(texture := input_texture; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3079)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8a046e2eb8223061).

- [`image\gpu\glTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L29417)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureParameterfvEXT(texture := input_texture; target := input_target; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7373)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a83c529014e2891a).

- [`image\gpu\glTextureParameteri`](../../docs/core_catalog/bindings/image.lm2#L29776)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureParameteri(texture := input_texture; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3080)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c18d3d6875742974).

- [`image\gpu\glTextureParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L29253)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureParameteriEXT(texture := input_texture; target := input_target; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7374)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f0ef095d9325bab).

- [`image\gpu\glTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L31770)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureParameteriv(texture := input_texture; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3083)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2db7bd4fd8ec7049).

- [`image\gpu\glTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L29441)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureParameterivEXT(texture := input_texture; target := input_target; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7375)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b2bf296c859957ec).

<a id="family-textures-binding"></a>
### Подключение текстур

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `smp` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `tex_view` | Представление текстуры, подключаемое к текущему слоту Sokol. |

- [`image\gpu\sgl_disable_texture`](../../docs/core_catalog/bindings/image.lm2#L54665)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_disable_texture()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:868](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L868)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_79db40655edb8ff9).

- [`image\gpu\sgl_enable_texture`](../../docs/core_catalog/bindings/image.lm2#L54676)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_enable_texture()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:867](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L867)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4c60d2dc2d5237eb).

- [`image\gpu\sgl_texture`](../../docs/core_catalog/bindings/image.lm2#L53387)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_texture(tex_view := input_tex_view; smp := input_smp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:869](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L869)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_63736a25f4896659).

<a id="family-textures-coordinates"></a>
### Текстурные координаты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texunit` | Текстурный слот или объект, для которого задаются/читаются координаты. |
| `buffer`, `offset`, `stride`, `size`, `type`, `vaobj` | Массив координат либо буфер со смещением; size задаёт число компонентов, type — их тип, stride — шаг записи в байтах. vaobj выбирает vertex array. |

- [`image\gpu\glVertexArrayMultiTexCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L38516)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayMultiTexCoordOffsetEXT(vaobj := input_vaobj; buffer := input_buffer; texunit := input_texunit; size := input_size; type := input_type; stride := input_stride; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7558)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb5a66b9ca7cf6d7).

- [`image\gpu\glVertexArrayTexCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L39109)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVertexArrayTexCoordOffsetEXT(vaobj := input_vaobj; buffer := input_buffer; size := input_size; type := input_type; stride := input_stride; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7557)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a55b8dc5755e54f).

<a id="family-textures-access"></a>
### Доступ к пикселям и обновление

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `level` | Текстура, mip-уровень и изменяемая область; surface получает поверхность для записи пикселей. |

- [`image\gpu\glUnmapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L33518)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUnmapTexture2DINTEL(texture := input_texture; level := input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9589)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87136b564bbba322).

<a id="family-textures-view"></a>
### Представления и размещение памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `internalformat` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `length`, `pointer` | Буфер/объект памяти, смещение и длина диапазона в байтах; pointer — адрес внешней памяти. |
| `origtexture`, `minlevel`, `numlevels`, `minlayer`, `numlayers` | Исходная текстура и диапазоны mip-уровней/слоёв, доступные через новое представление. |

- [`image\gpu\glTextureRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L20451)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureRangeAPPLE(target := input_target; length := input_length; pointer := input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6244)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b58885d84629ca16).

- [`image\gpu\glTextureView`](../../docs/core_catalog/bindings/image.lm2#L31021)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureView(texture := input_texture; target := input_target; origtexture := input_origtexture; internalformat := input_internalformat; minlevel := input_minlevel; numlevels := input_numlevels; minlayer := input_minlayer; numlayers := input_numlayers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2795)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ec77b60f321b6cf1).

- [`image\gpu\glTextureViewEXT`](../../docs/core_catalog/bindings/image.lm2#L30986)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureViewEXT(texture := input_texture; target := input_target; origtexture := input_origtexture; internalformat := input_internalformat; minlevel := input_minlevel; numlevels := input_numlevels; minlayer := input_minlayer; numlayers := input_numlayers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:2338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7adbfe4a5358e152).

- [`image\gpu\glTextureViewOES`](../../docs/core_catalog/bindings/image.lm2#L30998)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTextureViewOES(texture := input_texture; target := input_target; origtexture := input_origtexture; internalformat := input_internalformat; minlevel := input_minlevel; numlevels := input_numlevels; minlayer := input_minlayer; numlayers := input_numlayers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L731)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40b7fa0519843a76).

<a id="family-textures-coordinates-extra"></a>
### Координаты и матрица текстуры

**Аргументы**

Аргументов нет: метод выбирает стек матрицы текстуры для следующих матричных операций.

- [`image\gpu\sgl_matrix_mode_texture`](../../docs/core_catalog/bindings/image.lm2#L54708)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sgl_matrix_mode_texture()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:881](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L881)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fe1209c2f68adfdf).

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
