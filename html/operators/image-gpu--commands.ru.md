# Команды и графические pipeline

Команды и графические pipeline — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L54962) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2661) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-commands"></a>
## Команды и графические pipeline

Pipeline объединяет настройки прохода, а командный буфер сохраняет последовательность действий для GPU. Подготовьте ресурсы, запишите команды в нужном порядке и отправьте их на выполнение.

<a id="family-commands-record"></a>
### Запись и отправка команд

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `cb`, `command_buffer`, `desc` | Командный буфер либо описание его создания/отправки. |
| `state`, `states`, `n`, `size`, `tokenID`, `mode` | Объект/массив состояний, количество записей, размер команды и код её вида. |

- [`image\gpu\glCreateStatesNV`](../../docs/core_catalog/bindings/image.lm2#L29588)

  **Форма вызова [`glCreateStatesNV`](../../docs/core_catalog/bindings/image.lm2#L29588):**

  ```lm2
  image\gpu\sdl\glCreateStatesNV(input_n input_states)
  ```

  Источник: [SDL_opengl_glext.h:10036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10036) · [Адаптер LMX: image.lm2:29581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29581) · [gl.xml:10522](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61504481a477b1fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteStatesNV`](../../docs/core_catalog/bindings/image.lm2#L29998)

  **Форма вызова [`glDeleteStatesNV`](../../docs/core_catalog/bindings/image.lm2#L29998):**

  ```lm2
  image\gpu\sdl\glDeleteStatesNV(input_n input_states)
  ```

  Источник: [SDL_opengl_glext.h:10037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10037) · [Адаптер LMX: image.lm2:29991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29991) · [gl.xml:10892](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10892)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1bee1c983f9a3a29).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCommandHeaderNV`](../../docs/core_catalog/bindings/image.lm2#L23026)

  **Форма вызова [`glGetCommandHeaderNV`](../../docs/core_catalog/bindings/image.lm2#L23026):**

  ```lm2
  image\gpu\sdl\glGetCommandHeaderNV(input_tokenID input_size)
  ```

  Источник: [SDL_opengl_glext.h:10040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10040) · [Адаптер LMX: image.lm2:23019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23019) · [gl.xml:13415](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13415)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c596e1873e1dff2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsStateNV`](../../docs/core_catalog/bindings/image.lm2#L9159)

  **Форма вызова [`glIsStateNV`](../../docs/core_catalog/bindings/image.lm2#L9159):**

  ```lm2
  image\gpu\sdl\glIsStateNV(input_state)
  ```

  Источник: [SDL_opengl_glext.h:10038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10038) · [Адаптер LMX: image.lm2:9154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9154) · [gl.xml:17065](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0bf4aec05381329b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStateCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L31148)

  **Форма вызова [`glStateCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L31148):**

  ```lm2
  image\gpu\sdl\glStateCaptureNV(input_state input_mode)
  ```

  Источник: [SDL_opengl_glext.h:10039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10039) · [Адаптер LMX: image.lm2:31141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31141) · [gl.xml:23599](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23599)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8636e275507803aa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\scb_destroy_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L57975)

  уничтожить object cmdbuf

  **Форма вызова [`scb_destroy_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L57975):**

  ```lm2
  image\gpu\sokol\scb_destroy_cmdbuf(input_cb)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1284) · [Адаптер LMX: image.lm2:57970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57970)

  Источник: [sokol_cmdbuf.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-410) · [Адаптер LMX: image.lm2:57970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57970) · [sokol_cmdbuf.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-411) · [Адаптер LMX: image.lm2:57970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57970)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_62571f3d562178bd).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\scb_make_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L57405)

  создать object cmdbuf

  **Форма вызова [`scb_make_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L57405):**

  ```lm2
  image\gpu\sokol\scb_make_cmdbuf(input_desc)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1270) · [Адаптер LMX: image.lm2:57399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57399)

  Источник: [sokol_cmdbuf.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-408) · [Адаптер LMX: image.lm2:57399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57399) · [sokol_cmdbuf.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-409) · [Адаптер LMX: image.lm2:57399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57399)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6dbac76ff62de967).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_commit`](../../docs/core_catalog/bindings/image.lm2#L57197)

  **Форма вызова [`sg_commit`](../../docs/core_catalog/bindings/image.lm2#L57197):**

  ```lm2
  image\gpu\sokol\sg_commit()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29857) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_gfx.h:6325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6325) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e1680854d18b5ae7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6325 (sokol: sg_commit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6325) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

- [`image\gpu\sg_mtl_command_queue`](../../docs/core_catalog/bindings/image.lm2#L56600)

  Металл: вернуть __bridge, преобразованный MTLCommandQueue

  **Форма вызова [`sg_mtl_command_queue`](../../docs/core_catalog/bindings/image.lm2#L56600):**

  ```lm2
  image\gpu\sokol\sg_mtl_command_queue()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30696) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  Источник: [sokol_gfx.h:6569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6569) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522) · [sokol_gfx.h:6570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6570) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d13017f1192edad6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6570 (sokol: sg_mtl_command_queue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6570) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

- [`image\gpu\sg_mtl_compute_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L56606)

  Metal: возвращает MTLComputeCommandEncoder, преобразованный в __bridge, при выполнении внутри прохода вычислений (в противном случае — ноль).

  **Форма вызова [`sg_mtl_compute_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L56606):**

  ```lm2
  image\gpu\sokol\sg_mtl_compute_command_encoder()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30684) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  Источник: [sokol_gfx.h:6567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6567) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522) · [sokol_gfx.h:6568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6568) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_53d1e166447e156b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6568 (sokol: sg_mtl_compute_command_encoder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6568) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

- [`image\gpu\sg_reset_state_cache`](../../docs/core_catalog/bindings/image.lm2#L57223)

  **Форма вызова [`sg_reset_state_cache`](../../docs/core_catalog/bindings/image.lm2#L57223):**

  ```lm2
  image\gpu\sokol\sg_reset_state_cache()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29868) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_gfx.h:6289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6289) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b34ef914245948fc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6289 (sokol: sg_reset_state_cache)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6289) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

- [`image\gpu\sg_wgpu_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L56624)

  WebGPU: вернуть WGPUCommandEncoder этого frame

  **Форма вызова [`sg_wgpu_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L56624):**

  ```lm2
  image\gpu\sokol\sg_wgpu_command_encoder()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30826) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  Источник: [sokol_gfx.h:6586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6586) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522) · [sokol_gfx.h:6587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6587) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_522afd885b313bbe).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6587 (sokol: sg_wgpu_command_encoder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6587) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

- [`image\gpu\sgl_end`](../../docs/core_catalog/bindings/image.lm2#L57286)

  **Форма вызова [`sgl_end`](../../docs/core_catalog/bindings/image.lm2#L57286):**

  ```lm2
  image\gpu\sokol\sgl_end()
  ```

  **Реализация в заголовке:** [sokol_gl.h:4046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4046) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_gl.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-937) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ede828c53c755b2d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:937 (sokol: sgl_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-937) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

- [`image\gpu\sgl_num_commands`](../../docs/core_catalog/bindings/image.lm2#L56746)

  **Форма вызова [`sgl_num_commands`](../../docs/core_catalog/bindings/image.lm2#L56746):**

  ```lm2
  image\gpu\sokol\sgl_num_commands()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3786) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  Источник: [sokol_gl.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-848) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a6dc6bb289b51c75).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:848 (sokol: sgl_num_commands)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-848) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

- [`image\gpu\AcquireGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L46980)

  Получите командный buffer.

  **Результат:** command buffer или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AcquireGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L46980):**

  ```lm2
  image\gpu\sdl\AcquireGPUCommandBuffer(input_device)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот командный buffer управляется реализацией и не должен освобождаться пользователем. command buffer можно использовать только в том thread, в котором он был получен. command buffer должен быть отправлен в thread, в котором он был получен.

  Допустимо одновременное получение нескольких command buffer в одном thread.
  Фактически, общепринятым шаблоном проектирования является получение двух командных buffer на frame, один из которых предназначен для рендеринга и вычислений, а другой — для копирования и других подготовительных работ, таких как создание MIP-карт. Чередование команд между двумя command buffer уменьшает общее количество проходов, что повышает производительность рендеринга.

  Командный buffer

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SubmitGPUCommandBuffer
  са: SDL_SubmitGPUCommandBufferAndAcquireFence

  </details>

  **Реализация C:** [SDL_gpu.c:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1644)

  Источник: [SDL_gpu.c:1642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1642) · [SDL_gpu.h:3151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3151) · [Адаптер LMX: image.lm2:46973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46973)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f819a397c0fc9d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_AcquireGPUCommandBuffer](https://wiki.libsdl.org/SDL3/SDL_AcquireGPUCommandBuffer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CancelGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L46864)

  Отменяет command buffer.

  **Результат:** true в случае успеха, false в случае ошибки; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CancelGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L46864):**

  ```lm2
  image\gpu\sdl\CancelGPUCommandBuffer(input_command_buffer)
  ```

  <a id="worked-capi_3164a13a9eee4575"></a>
  **Пример на LMX · `SDL_CancelGPUCommandBuffer`**

  Сохраним ответ `CancelGPUCommandBuffer` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\CancelGPUCommandBuffer(command_buffer)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ни одна из команд, поставленных в очередь, не выполняется.

  Вызов этой function после получения texture цепочки обмена является ошибкой.

  Это должно быть вызвано из thread, в котором был получен командный buffer.

  Вы не должны ссылаться на command buffer после вызова этой function.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_WaitAndAcquireGPUSwapchainTexture
  са: SDL_AcquireGPUCommandBuffer
  са: SDL_AcquireGPUSwapchainTexture

  </details>

  **Реализация C:** [SDL_gpu.c:3476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3476)

  Источник: [SDL_gpu.h:4418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4418) · [Адаптер LMX: image.lm2:46857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46857) · [SDL_gpu.h:4440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4440) · [Адаптер LMX: image.lm2:46857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46857)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3164a13a9eee4575).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_CancelGPUCommandBuffer](https://wiki.libsdl.org/SDL3/SDL_CancelGPUCommandBuffer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SubmitGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L46871)

  Отправляет command buffer, чтобы его команды могли быть обработаны на GPU.

  **Результат:** true в случае успеха, false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_SubmitGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L46871):**

  ```lm2
  image\gpu\sdl\SubmitGPUCommandBuffer(input_command_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Недопустимо использовать командный buffer после его вызова.

  Это должно быть вызвано из thread, в котором был получен командный buffer.

  Все команды в отправке гарантированно начнут выполняться до начала выполнения любой команды в последующей отправке.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AcquireGPUCommandBuffer
  са: SDL_WaitAndAcquireGPUSwapchainTexture
  са: SDL_AcquireGPUSwapchainTexture
  са: SDL_SubmitGPUCommandBufferAndAcquireFence

  </details>

  **Реализация C:** [SDL_gpu.c:3422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3422)

  Источник: [SDL_gpu.h:4367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4367) · [Адаптер LMX: image.lm2:46857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46857) · [SDL_gpu.h:4388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4388) · [Адаптер LMX: image.lm2:46857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46857)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e116e81882fc4655).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_SubmitGPUCommandBuffer](https://wiki.libsdl.org/SDL3/SDL_SubmitGPUCommandBuffer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-commands-bindings"></a>
### Выбор ресурсов и состояния

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `cb`, `bindings` | Командный буфер и описание подключаемых vertex/index-буферов, изображений и sampler. |

- [`image\gpu\glGetGraphicsResetStatus`](../../docs/core_catalog/bindings/image.lm2#L46437)

  **Форма вызова [`glGetGraphicsResetStatus`](../../docs/core_catalog/bindings/image.lm2#L46437):**

  ```lm2
  image\gpu\sdl\glGetGraphicsResetStatus()
  ```

  Источник: [SDL_opengl_glext.h:3118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3118) · [Адаптер LMX: image.lm2:46432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46432)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_209741b799e677d0).

  **По теме:** [DevDocs: glGetGraphicsResetStatus](https://devdocs.io/opengl~4/glgetgraphicsresetstatus.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetGraphicsResetStatusARB`](../../docs/core_catalog/bindings/image.lm2#L46442)

  **Форма вызова [`glGetGraphicsResetStatusARB`](../../docs/core_catalog/bindings/image.lm2#L46442):**

  ```lm2
  image\gpu\sdl\glGetGraphicsResetStatusARB()
  ```

  Источник: [SDL_opengl_glext.h:4259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4259) · [Адаптер LMX: image.lm2:46432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46432)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b418ebf97445fa19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetGraphicsResetStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L46739)

  **Форма вызова [`glGetGraphicsResetStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L46739):**

  ```lm2
  image\gpu\sdl\glGetGraphicsResetStatusEXT()
  ```

  Источник: [SDL_opengles2_gl2ext.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1776) · [Адаптер LMX: image.lm2:46734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46734)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_330a09c7b2109ea6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetGraphicsResetStatusKHR`](../../docs/core_catalog/bindings/image.lm2#L46744)

  **Форма вызова [`glGetGraphicsResetStatusKHR`](../../docs/core_catalog/bindings/image.lm2#L46744):**

  ```lm2
  image\gpu\sdl\glGetGraphicsResetStatusKHR()
  ```

  Источник: [SDL_opengles2_gl2ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-173) · [Адаптер LMX: image.lm2:46734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46734)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ffa7bd32f5000a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\scb_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L56172)

  записать команду применения привязок

  **Форма вызова [`scb_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L56172):**

  ```lm2
  image\gpu\sokol\scb_apply_bindings(input_cb input_bindings)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1373) · [Адаптер LMX: image.lm2:56165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56165)

  Источник: [sokol_cmdbuf.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-427) · [Адаптер LMX: image.lm2:56165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56165) · [sokol_cmdbuf.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-428) · [Адаптер LMX: image.lm2:56165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56165)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_00feed6ad57d195a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\scb_reset`](../../docs/core_catalog/bindings/image.lm2#L57981)

  сбросить записанный command buffer, отбросив его содержимое

  **Форма вызова [`scb_reset`](../../docs/core_catalog/bindings/image.lm2#L57981):**

  ```lm2
  image\gpu\sokol\scb_reset(input_cb)
  ```

  <a id="worked-capi_f70805c15cb5d53d"></a>
  **Пример на LMX · `scb_reset`**

  Вызовем `scb_reset` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\gpu\sokol\scb_reset(cb)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация в заголовке:** [sokol_cmdbuf.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1512) · [Адаптер LMX: image.lm2:57970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57970)

  Источник: [sokol_cmdbuf.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-414) · [Адаптер LMX: image.lm2:57970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57970) · [sokol_cmdbuf.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-415) · [Адаптер LMX: image.lm2:57970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57970)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f70805c15cb5d53d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L57489)

  **Форма вызова [`sg_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L57489):**

  ```lm2
  image\gpu\sokol\sg_apply_bindings(input_bindings)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29628) · [Адаптер LMX: image.lm2:57485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57485)

  Источник: [sokol_gfx.h:6317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6317) · [Адаптер LMX: image.lm2:57485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57485)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5ef6423c728e1edd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6317 (sokol: sg_apply_bindings)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6317) · [Адаптер LMX: image.lm2:57485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57485)

<a id="family-commands-query"></a>
### Чтение текущих параметров

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target`, `pname`, `index`, `name`, `identifier`, `objectType`, `obj`, `program`, `query`, `queryId`, `counterId`, `video_slot`, `shadertype` | Объект/счётчик, его индекс и выбранное свойство. |
| `params`, `v`, `value`, `values`, `result`, `data`, `type`, `types`, `format`, `internalformat` | Выходное значение или массив; type/format задаёт представление результата. |
| `bufSize`, `maxLength`, `length`, `count`, `infoLog`, `counterName`, `counterNameLength`, `counterDesc`, `counterDescLength` | Буферы строк/журнала, их ёмкости и фактические длины/количества. |
| `counterOffset`, `counterDataSize`, `counterTypeEnum`, `counterDataTypeEnum`, `rawCounterMaxValue` | Выходное описание счётчика: положение/размер в записи, вид, тип данных и максимальное исходное значение. |
| `reset` | Разрешение обнулить накопленные данные после чтения. |

- [`image\gpu\glGetBooleanIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L24357)

  **Форма вызова [`glGetBooleanIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L24357):**

  ```lm2
  image\gpu\sdl\glGetBooleanIndexedvEXT(input_target input_index input_data)
  ```

  Источник: [SDL_opengl_glext.h:7438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7438) · [Адаптер LMX: image.lm2:24347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24347) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a89499e7f98a1bbd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetBooleani_v`](../../docs/core_catalog/bindings/image.lm2#L24365)

  **Форма вызова [`glGetBooleani_v`](../../docs/core_catalog/bindings/image.lm2#L24365):**

  ```lm2
  image\gpu\sdl\glGetBooleani_v(input_target input_index input_data)
  ```

  Источник: [SDL_opengl_glext.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1503) · [Адаптер LMX: image.lm2:24347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24347) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a74944d99a68efc).

  **По теме:** [DevDocs: glGetBooleani_v](https://devdocs.io/opengl~4/glget.xhtml#glGetBooleani_v) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetBooleanv`](../../docs/core_catalog/bindings/image.lm2#L25089)

  **Форма вызова [`glGetBooleanv`](../../docs/core_catalog/bindings/image.lm2#L25089):**

  ```lm2
  image\gpu\sdl\glGetBooleanv(input_pname input_params)
  ```

  Источник: [SDL_opengl.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-847) · [Адаптер LMX: image.lm2:25081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25081) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b785777db3c81cc5).

  **По теме:** [DevDocs: glGetBooleanv](https://devdocs.io/opengl~4/glget.xhtml#glGetBooleanv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetDoubleIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L24394)

  **Форма вызова [`glGetDoubleIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L24394):**

  ```lm2
  image\gpu\sdl\glGetDoubleIndexedvEXT(input_target input_index input_data)
  ```

  Источник: [SDL_opengl_glext.h:7432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7432) · [Адаптер LMX: image.lm2:24384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24384) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24399e151d394652).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetDoublei_v`](../../docs/core_catalog/bindings/image.lm2#L24402)

  **Форма вызова [`glGetDoublei_v`](../../docs/core_catalog/bindings/image.lm2#L24402):**

  ```lm2
  image\gpu\sdl\glGetDoublei_v(input_target input_index input_data)
  ```

  Источник: [SDL_opengl_glext.h:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2317) · [Адаптер LMX: image.lm2:24384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24384) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a9d91bb1db21a9b8).

  **По теме:** [DevDocs: glGetDoublei_v](https://devdocs.io/opengl~4/glget.xhtml#glGetDoublei_v) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetDoublei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24380)

  **Форма вызова [`glGetDoublei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24380):**

  ```lm2
  image\gpu\sdl\glGetDoublei_vEXT(input_pname input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:7519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7519) · [Адаптер LMX: image.lm2:24370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24370) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d728b30c36e0806c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetDoublev`](../../docs/core_catalog/bindings/image.lm2#L25127)

  **Форма вызова [`glGetDoublev`](../../docs/core_catalog/bindings/image.lm2#L25127):**

  ```lm2
  image\gpu\sdl\glGetDoublev(input_pname input_params)
  ```

  Источник: [SDL_opengl.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-849) · [Адаптер LMX: image.lm2:25119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25119) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a51ed5aee7bd4d70).

  **По теме:** [DevDocs: glGetDoublev](https://devdocs.io/opengl~4/glget.xhtml#glGetDoublev) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFixedvOES`](../../docs/core_catalog/bindings/image.lm2#L25150)

  **Форма вызова [`glGetFixedvOES`](../../docs/core_catalog/bindings/image.lm2#L25150):**

  ```lm2
  image\gpu\sdl\glGetFixedvOES(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5535) · [Адаптер LMX: image.lm2:25143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25143) · [gl.xml:13650](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13650)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4589fe4bfd740e82).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFloatIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L24471)

  **Форма вызова [`glGetFloatIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L24471):**

  ```lm2
  image\gpu\sdl\glGetFloatIndexedvEXT(input_target input_index input_data)
  ```

  Источник: [SDL_opengl_glext.h:7431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7431) · [Адаптер LMX: image.lm2:24461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24461) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39c5b7df00d330ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFloati_v`](../../docs/core_catalog/bindings/image.lm2#L24479)

  **Форма вызова [`glGetFloati_v`](../../docs/core_catalog/bindings/image.lm2#L24479):**

  ```lm2
  image\gpu\sdl\glGetFloati_v(input_target input_index input_data)
  ```

  Источник: [SDL_opengl_glext.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2316) · [Адаптер LMX: image.lm2:24461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24461) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa86b8bf00dc24e9).

  **По теме:** [DevDocs: glGetFloati_v](https://devdocs.io/opengl~4/glget.xhtml#glGetFloati_v) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFloati_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24437)

  **Форма вызова [`glGetFloati_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24437):**

  ```lm2
  image\gpu\sdl\glGetFloati_vEXT(input_pname input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:7518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7518) · [Адаптер LMX: image.lm2:24427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24427) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fcce6350b55086a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFloati_vNV`](../../docs/core_catalog/bindings/image.lm2#L24493)

  **Форма вызова [`glGetFloati_vNV`](../../docs/core_catalog/bindings/image.lm2#L24493):**

  ```lm2
  image\gpu\sdl\glGetFloati_vNV(input_target input_index input_data)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3744) · [Адаптер LMX: image.lm2:24483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24483) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4cb6a29ded258858).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFloati_vOES`](../../docs/core_catalog/bindings/image.lm2#L24501)

  **Форма вызова [`glGetFloati_vOES`](../../docs/core_catalog/bindings/image.lm2#L24501):**

  ```lm2
  image\gpu\sdl\glGetFloati_vOES(input_target input_index input_data)
  ```

  Источник: [SDL_opengles2_gl2ext.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-784) · [Адаптер LMX: image.lm2:24483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24483) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a3659b6f73140ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFloatv`](../../docs/core_catalog/bindings/image.lm2#L25215)

  **Форма вызова [`glGetFloatv`](../../docs/core_catalog/bindings/image.lm2#L25215):**

  ```lm2
  image\gpu\sdl\glGetFloatv(input_pname input_params)
  ```

  Источник: [SDL_opengl.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-851) · [Адаптер LMX: image.lm2:25207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25207) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f52d410ffbd24d7).

  **По теме:** [DevDocs: glGetFloatv](https://devdocs.io/opengl~4/glget.xhtml#glGetFloatv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragDataIndex`](../../docs/core_catalog/bindings/image.lm2#L42550)

  **Форма вызова [`glGetFragDataIndex`](../../docs/core_catalog/bindings/image.lm2#L42550):**

  ```lm2
  image\gpu\sdl\glGetFragDataIndex(input_program input_name)
  ```

  Источник: [SDL_opengl_glext.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1869) · [Адаптер LMX: image.lm2:42536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42536) · [gl.xml:13699](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13699)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78bd1a6eb729b93c).

  **По теме:** [DevDocs: glGetFragDataIndex](https://devdocs.io/opengl~4/glgetfragdataindex.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragDataIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L42597)

  **Форма вызова [`glGetFragDataIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L42597):**

  ```lm2
  image\gpu\sdl\glGetFragDataIndexEXT(input_program input_name)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1137) · [Адаптер LMX: image.lm2:42590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42590) · [gl.xml:13704](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13704)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f24e0e99b0a47c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetHandleARB`](../../docs/core_catalog/bindings/image.lm2#L5211)

  **Форма вызова [`glGetHandleARB`](../../docs/core_catalog/bindings/image.lm2#L5211):**

  ```lm2
  image\gpu\sdl\glGetHandleARB(input_pname)
  ```

  <a id="worked-capi_cfa098b432ccc1ea"></a>
  **Пример на LMX · `glGetHandleARB`**

  Соберём входные данные для `glGetHandleARB` в одном описании метода.

  ```lm2
  ReadGlGetHandleARB:
      image\gpu\sdl\GLenum: pname
      return: image\gpu\sdl\GLAPI_GLhandleARB_APIENTRY
      run:
          return: image\gpu\sdl\glGetHandleARB(pname)
  ```

  При вызове `run` получим значение типа `GLAPI_GLhandleARB_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:4451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4451) · [Адаптер LMX: image.lm2:5206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5206)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cfa098b432ccc1ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInfoLogARB`](../../docs/core_catalog/bindings/image.lm2#L26651)

  **Форма вызова [`glGetInfoLogARB`](../../docs/core_catalog/bindings/image.lm2#L26651):**

  ```lm2
  image\gpu\sdl\glGetInfoLogARB(input_obj input_maxLength input_length input_infoLog)
  ```

  Источник: [SDL_opengl_glext.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4482) · [Адаптер LMX: image.lm2:26640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26640) · [gl.xml:13900](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13900)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2bea27df27f6578e).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInteger64i_v`](../../docs/core_catalog/bindings/image.lm2#L24592)

  **Форма вызова [`glGetInteger64i_v`](../../docs/core_catalog/bindings/image.lm2#L24592):**

  ```lm2
  image\gpu\sdl\glGetInteger64i_v(input_target input_index input_data)
  ```

  Источник: [SDL_opengl_glext.h:1781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1781) · [Адаптер LMX: image.lm2:24582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24582) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_75d5434c2729a1d5).

  **По теме:** [DevDocs: glGetInteger64i_v](https://devdocs.io/opengl~4/glget.xhtml#glGetInteger64i_v) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInteger64v`](../../docs/core_catalog/bindings/image.lm2#L25280)

  **Форма вызова [`glGetInteger64v`](../../docs/core_catalog/bindings/image.lm2#L25280):**

  ```lm2
  image\gpu\sdl\glGetInteger64v(input_pname input_data)
  ```

  Источник: [SDL_opengl_glext.h:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1779) · [Адаптер LMX: image.lm2:25272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25272) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5653ecf5db8fa12).

  **По теме:** [DevDocs: glGetInteger64v](https://devdocs.io/opengl~4/glget.xhtml#glGetInteger64v) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInteger64vAPPLE`](../../docs/core_catalog/bindings/image.lm2#L25304)

  **Форма вызова [`glGetInteger64vAPPLE`](../../docs/core_catalog/bindings/image.lm2#L25304):**

  ```lm2
  image\gpu\sdl\glGetInteger64vAPPLE(input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1017) · [Адаптер LMX: image.lm2:25296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25296) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_27fc76203dc0b3e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInteger64vEXT`](../../docs/core_catalog/bindings/image.lm2#L25292)

  **Форма вызова [`glGetInteger64vEXT`](../../docs/core_catalog/bindings/image.lm2#L25292):**

  ```lm2
  image\gpu\sdl\glGetInteger64vEXT(input_pname input_data)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1307) · [Адаптер LMX: image.lm2:25284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25284) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ea739eb0be3aae6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetIntegerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L24536)

  **Форма вызова [`glGetIntegerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L24536):**

  ```lm2
  image\gpu\sdl\glGetIntegerIndexedvEXT(input_target input_index input_data)
  ```

  Источник: [SDL_opengl_glext.h:7437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7437) · [Адаптер LMX: image.lm2:24526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24526) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4268b7ffdb7c75d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetIntegeri_v`](../../docs/core_catalog/bindings/image.lm2#L24544)

  **Форма вызова [`glGetIntegeri_v`](../../docs/core_catalog/bindings/image.lm2#L24544):**

  ```lm2
  image\gpu\sdl\glGetIntegeri_v(input_target input_index input_data)
  ```

  Источник: [SDL_opengl_glext.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1504) · [Адаптер LMX: image.lm2:24526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24526) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6edb090d87855b2f).

  **По теме:** [DevDocs: glGetIntegeri_v](https://devdocs.io/opengl~4/glget.xhtml#glGetIntegeri_v) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24557)

  **Форма вызова [`glGetIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24557):**

  ```lm2
  image\gpu\sdl\glGetIntegeri_vEXT(input_target input_index input_data)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1672) · [Адаптер LMX: image.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24548) · [gl.xml:13948](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13948)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86b7fe368634c3d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetIntegerui64i_vNV`](../../docs/core_catalog/bindings/image.lm2#L24667)

  **Форма вызова [`glGetIntegerui64i_vNV`](../../docs/core_catalog/bindings/image.lm2#L24667):**

  ```lm2
  image\gpu\sdl\glGetIntegerui64i_vNV(input_value input_index input_result)
  ```

  Источник: [SDL_opengl_glext.h:11928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11928) · [Адаптер LMX: image.lm2:24658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24658) · [gl.xml:13954](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13954)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c007a7505aafd70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetIntegerui64vNV`](../../docs/core_catalog/bindings/image.lm2#L25342)

  **Форма вызова [`glGetIntegerui64vNV`](../../docs/core_catalog/bindings/image.lm2#L25342):**

  ```lm2
  image\gpu\sdl\glGetIntegerui64vNV(input_value input_result)
  ```

  Источник: [SDL_opengl_glext.h:11400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11400) · [Адаптер LMX: image.lm2:25335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25335) · [gl.xml:13960](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13960)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_692c02be82fb0035).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetIntegerv`](../../docs/core_catalog/bindings/image.lm2#L25267)

  **Форма вызова [`glGetIntegerv`](../../docs/core_catalog/bindings/image.lm2#L25267):**

  ```lm2
  image\gpu\sdl\glGetIntegerv(input_pname input_params)
  ```

  Источник: [SDL_opengl.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-853) · [Адаптер LMX: image.lm2:25259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25259) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e59f2ac1ea2fe3fc).

  **По теме:** [DevDocs: glGetIntegerv](https://devdocs.io/opengl~4/glget.xhtml#glGetIntegerv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInternalformati64v`](../../docs/core_catalog/bindings/image.lm2#L13563)

  **Форма вызова [`glGetInternalformati64v`](../../docs/core_catalog/bindings/image.lm2#L13563):**

  ```lm2
  image\gpu\sdl\glGetInternalformati64v(input_target input_internalformat input_pname input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:2776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2776) · [Адаптер LMX: image.lm2:13548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13548) · [glGetInternalformat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetInternalformat.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a120f37fe03c960b).

  **По теме:** [DevDocs: glGetInternalformati64v](https://devdocs.io/opengl~4/glgetinternalformat.xhtml#glGetInternalformati64v) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInternalformativ`](../../docs/core_catalog/bindings/image.lm2#L13543)

  **Форма вызова [`glGetInternalformativ`](../../docs/core_catalog/bindings/image.lm2#L13543):**

  ```lm2
  image\gpu\sdl\glGetInternalformativ(input_target input_internalformat input_pname input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:2451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2451) · [Адаптер LMX: image.lm2:13528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13528) · [glGetInternalformat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetInternalformat.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f93326311622dc9).

  **По теме:** [DevDocs: glGetInternalformativ](https://devdocs.io/opengl~4/glgetinternalformat.xhtml#glGetInternalformativ) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L16662)

  **Форма вызова [`glGetMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L16662):**

  ```lm2
  image\gpu\sdl\glGetMapParameterfvNV(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10230) · [Адаптер LMX: image.lm2:16614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16614)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70e407c056276ac2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L16965)

  **Форма вызова [`glGetMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L16965):**

  ```lm2
  image\gpu\sdl\glGetMapParameterivNV(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10229) · [Адаптер LMX: image.lm2:16886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16886)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d2ec76366a54ce35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapdv`](../../docs/core_catalog/bindings/image.lm2#L16424)

  **Форма вызова [`glGetMapdv`](../../docs/core_catalog/bindings/image.lm2#L16424):**

  ```lm2
  image\gpu\sdl\glGetMapdv(input_target input_query input_v)
  ```

  Источник: [SDL_opengl.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1420) · [Адаптер LMX: image.lm2:16411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16411) · [glGetMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_59869dbff33b80c2).

  **По теме:** [DevDocs: glGetMapdv](https://devdocs.io/opengl~2.1/glgetmap.xml#glGetMapdv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapfv`](../../docs/core_catalog/bindings/image.lm2#L16766)

  **Форма вызова [`glGetMapfv`](../../docs/core_catalog/bindings/image.lm2#L16766):**

  ```lm2
  image\gpu\sdl\glGetMapfv(input_target input_query input_v)
  ```

  Источник: [SDL_opengl.h:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1421) · [Адаптер LMX: image.lm2:16753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16753) · [glGetMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53a78ea1c4db4c9c).

  **По теме:** [DevDocs: glGetMapfv](https://devdocs.io/opengl~2.1/glgetmap.xml#glGetMapfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapiv`](../../docs/core_catalog/bindings/image.lm2#L17178)

  **Форма вызова [`glGetMapiv`](../../docs/core_catalog/bindings/image.lm2#L17178):**

  ```lm2
  image\gpu\sdl\glGetMapiv(input_target input_query input_v)
  ```

  Источник: [SDL_opengl.h:1422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1422) · [Адаптер LMX: image.lm2:17165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17165) · [glGetMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_184e9a5efd320591).

  **По теме:** [DevDocs: glGetMapiv](https://devdocs.io/opengl~2.1/glgetmap.xml#glGetMapiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapxvOES`](../../docs/core_catalog/bindings/image.lm2#L16494)

  **Форма вызова [`glGetMapxvOES`](../../docs/core_catalog/bindings/image.lm2#L16494):**

  ```lm2
  image\gpu\sdl\glGetMapxvOES(input_target input_query input_v)
  ```

  Источник: [SDL_opengl_glext.h:5577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5577) · [Адаптер LMX: image.lm2:16486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16486) · [gl.xml:14133](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53175003e11fc451).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMinmax`](../../docs/core_catalog/bindings/image.lm2#L12796)

  **Форма вызова [`glGetMinmax`](../../docs/core_catalog/bindings/image.lm2#L12796):**

  ```lm2
  image\gpu\sdl\glGetMinmax(input_target input_reset input_format input_types input_values)
  ```

  Источник: [SDL_opengl.h:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2429) · [Адаптер LMX: image.lm2:12777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12777) · [glGetMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMinmax.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b448011cdbb7c9ef).

  **По теме:** [DevDocs: glGetMinmax](https://devdocs.io/opengl~2.1/glgetminmax.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L12749)

  **Форма вызова [`glGetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L12749):**

  ```lm2
  image\gpu\sdl\glGetMinmaxEXT(input_target input_reset input_format input_type input_values)
  ```

  Источник: [SDL_opengl_glext.h:7972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7972) · [Адаптер LMX: image.lm2:12728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12728) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bde0f2d8816c239b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMinmaxParameterfv`](../../docs/core_catalog/bindings/image.lm2#L16719)

  **Форма вызова [`glGetMinmaxParameterfv`](../../docs/core_catalog/bindings/image.lm2#L16719):**

  ```lm2
  image\gpu\sdl\glGetMinmaxParameterfv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2433) · [Адаптер LMX: image.lm2:16680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16680) · [glGetMinmaxParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMinmaxParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad167bcf914e6d95).

  **По теме:** [DevDocs: glGetMinmaxParameterfv](https://devdocs.io/opengl~2.1/glgetminmaxparameter.xml#glGetMinmaxParameterfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMinmaxParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L16669)

  **Форма вызова [`glGetMinmaxParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L16669):**

  ```lm2
  image\gpu\sdl\glGetMinmaxParameterfvEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7973) · [Адаптер LMX: image.lm2:16614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16614)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f38e407db84aa35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMinmaxParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17101)

  **Форма вызова [`glGetMinmaxParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17101):**

  ```lm2
  image\gpu\sdl\glGetMinmaxParameteriv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2436) · [Адаптер LMX: image.lm2:17062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17062) · [glGetMinmaxParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMinmaxParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_395f06c24952bdd8).

  **По теме:** [DevDocs: glGetMinmaxParameteriv](https://devdocs.io/opengl~2.1/glgetminmaxparameter.xml#glGetMinmaxParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMinmaxParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L16972)

  **Форма вызова [`glGetMinmaxParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L16972):**

  ```lm2
  image\gpu\sdl\glGetMinmaxParameterivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7974) · [Адаптер LMX: image.lm2:16886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16886)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76ec04a4df6fd07b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetObjectParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L26593)

  **Форма вызова [`glGetObjectParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L26593):**

  ```lm2
  image\gpu\sdl\glGetObjectParameterfvARB(input_obj input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:4480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4480) · [Адаптер LMX: image.lm2:26584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26584) · [gl.xml:14529](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14529)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef74ff3b93dc5823).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetObjectParameterivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23310)

  **Форма вызова [`glGetObjectParameterivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23310):**

  ```lm2
  image\gpu\sdl\glGetObjectParameterivAPPLE(input_objectType input_name input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6210) · [Адаптер LMX: image.lm2:23299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23299) · [gl.xml:14535](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14535)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d02211b8814166c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetObjectParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L26607)

  **Форма вызова [`glGetObjectParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L26607):**

  ```lm2
  image\gpu\sdl\glGetObjectParameterivARB(input_obj input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:4481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4481) · [Адаптер LMX: image.lm2:26598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26598) · [gl.xml:14542](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14542)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ac79d96647af90b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPerfCounterInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L42207)

  **Форма вызова [`glGetPerfCounterInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L42207):**

  ```lm2
  image\gpu\sdl\glGetPerfCounterInfoINTEL(input_queryId input_counterId input_counterNameLength input_counterName input_counterDescLength input_counterDesc input_counterOffset input_counterDataSize input_counterTypeEnum input_counterDataTypeEnum input_rawCounterMaxValue)
  ```

  Источник: [SDL_opengl_glext.h:9652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9652) · [Адаптер LMX: image.lm2:42187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42187) · [gl.xml:14662](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14662)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f21b57ff3483819f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetStageIndexNV`](../../docs/core_catalog/bindings/image.lm2#L5328)

  **Форма вызова [`glGetStageIndexNV`](../../docs/core_catalog/bindings/image.lm2#L5328):**

  ```lm2
  image\gpu\sdl\glGetStageIndexNV(input_shadertype)
  ```

  Источник: [SDL_opengl_glext.h:10041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10041) · [Адаптер LMX: image.lm2:5323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5323) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e98c9e850ec58a53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUnsignedBytei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24606)

  **Форма вызова [`glGetUnsignedBytei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24606):**

  ```lm2
  image\gpu\sdl\glGetUnsignedBytei_vEXT(input_target input_index input_data)
  ```

  Источник: [SDL_opengl_glext.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8075) · [Адаптер LMX: image.lm2:24597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24597) · [gl.xml:15915](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15915)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90eb663c9feb25de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetUnsignedBytevEXT`](../../docs/core_catalog/bindings/image.lm2#L25316)

  **Форма вызова [`glGetUnsignedBytevEXT`](../../docs/core_catalog/bindings/image.lm2#L25316):**

  ```lm2
  image\gpu\sdl\glGetUnsignedBytevEXT(input_pname input_data)
  ```

  Источник: [SDL_opengl_glext.h:8074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8074) · [Адаптер LMX: image.lm2:25309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25309) · [gl.xml:15910](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15910)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f15e21583c74f26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoi64vNV`](../../docs/core_catalog/bindings/image.lm2#L34765)

  **Форма вызова [`glGetVideoi64vNV`](../../docs/core_catalog/bindings/image.lm2#L34765):**

  ```lm2
  image\gpu\sdl\glGetVideoi64vNV(input_video_slot input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11166) · [Адаптер LMX: image.lm2:34756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34756) · [gl.xml:16194](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16194)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_60223b5561a83f7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoivNV`](../../docs/core_catalog/bindings/image.lm2#L34679)

  **Форма вызова [`glGetVideoivNV`](../../docs/core_catalog/bindings/image.lm2#L34679):**

  ```lm2
  image\gpu\sdl\glGetVideoivNV(input_video_slot input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11164) · [Адаптер LMX: image.lm2:34670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34670) · [gl.xml:16200](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16200)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ead5e78a8955e0a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoui64vNV`](../../docs/core_catalog/bindings/image.lm2#L35021)

  **Форма вызова [`glGetVideoui64vNV`](../../docs/core_catalog/bindings/image.lm2#L35021):**

  ```lm2
  image\gpu\sdl\glGetVideoui64vNV(input_video_slot input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11167) · [Адаптер LMX: image.lm2:35012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35012) · [gl.xml:16206](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16206)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d7d6acf832acd06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideouivNV`](../../docs/core_catalog/bindings/image.lm2#L34932)

  **Форма вызова [`glGetVideouivNV`](../../docs/core_catalog/bindings/image.lm2#L34932):**

  ```lm2
  image\gpu\sdl\glGetVideouivNV(input_video_slot input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11165) · [Адаптер LMX: image.lm2:34923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34923) · [gl.xml:16212](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16212)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e26051c6b747af55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVkProcAddrNV`](../../docs/core_catalog/bindings/image.lm2#L47364)

  **Форма вызова [`glGetVkProcAddrNV`](../../docs/core_catalog/bindings/image.lm2#L47364):**

  ```lm2
  image\gpu\sdl\glGetVkProcAddrNV(input_name)
  ```

  Источник: [SDL_opengl_glext.h:10182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10182) · [Адаптер LMX: image.lm2:47359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47359) · [gl.xml:29710](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29710)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2fe065a8399d5f68).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnMapdv`](../../docs/core_catalog/bindings/image.lm2#L15729)

  **Форма вызова [`glGetnMapdv`](../../docs/core_catalog/bindings/image.lm2#L15729):**

  ```lm2
  image\gpu\sdl\glGetnMapdv(input_target input_query input_bufSize input_v)
  ```

  Источник: [SDL_opengl_glext.h:3126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3126) · [Адаптер LMX: image.lm2:15719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15719) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_549289d9cf88a044).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnMapdvARB`](../../docs/core_catalog/bindings/image.lm2#L15737)

  **Форма вызова [`glGetnMapdvARB`](../../docs/core_catalog/bindings/image.lm2#L15737):**

  ```lm2
  image\gpu\sdl\glGetnMapdvARB(input_target input_query input_bufSize input_v)
  ```

  Источник: [SDL_opengl_glext.h:4267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4267) · [Адаптер LMX: image.lm2:15719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15719) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5dd8429a27e5f220).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnMapfv`](../../docs/core_catalog/bindings/image.lm2#L15752)

  **Форма вызова [`glGetnMapfv`](../../docs/core_catalog/bindings/image.lm2#L15752):**

  ```lm2
  image\gpu\sdl\glGetnMapfv(input_target input_query input_bufSize input_v)
  ```

  Источник: [SDL_opengl_glext.h:3127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3127) · [Адаптер LMX: image.lm2:15742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15742) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c4c452aaa87db29c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L15760)

  **Форма вызова [`glGetnMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L15760):**

  ```lm2
  image\gpu\sdl\glGetnMapfvARB(input_target input_query input_bufSize input_v)
  ```

  Источник: [SDL_opengl_glext.h:4268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4268) · [Адаптер LMX: image.lm2:15742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15742) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fea42da6e1a3ca73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnMapiv`](../../docs/core_catalog/bindings/image.lm2#L15775)

  **Форма вызова [`glGetnMapiv`](../../docs/core_catalog/bindings/image.lm2#L15775):**

  ```lm2
  image\gpu\sdl\glGetnMapiv(input_target input_query input_bufSize input_v)
  ```

  Источник: [SDL_opengl_glext.h:3128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3128) · [Адаптер LMX: image.lm2:15765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15765) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f3f19c3d89a6af7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnMapivARB`](../../docs/core_catalog/bindings/image.lm2#L15783)

  **Форма вызова [`glGetnMapivARB`](../../docs/core_catalog/bindings/image.lm2#L15783):**

  ```lm2
  image\gpu\sdl\glGetnMapivARB(input_target input_query input_bufSize input_v)
  ```

  Источник: [SDL_opengl_glext.h:4269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4269) · [Адаптер LMX: image.lm2:15765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15765) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f6c8f6c9ce896898).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnMinmax`](../../docs/core_catalog/bindings/image.lm2#L12713)

  **Форма вызова [`glGetnMinmax`](../../docs/core_catalog/bindings/image.lm2#L12713):**

  ```lm2
  image\gpu\sdl\glGetnMinmax(input_target input_reset input_format input_type input_bufSize input_values)
  ```

  Источник: [SDL_opengl_glext.h:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3137) · [Адаптер LMX: image.lm2:12679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12679) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d30e321c933474f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnMinmaxARB`](../../docs/core_catalog/bindings/image.lm2#L12723)

  **Форма вызова [`glGetnMinmaxARB`](../../docs/core_catalog/bindings/image.lm2#L12723):**

  ```lm2
  image\gpu\sdl\glGetnMinmaxARB(input_target input_reset input_format input_type input_bufSize input_values)
  ```

  Источник: [SDL_opengl_glext.h:4278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4278) · [Адаптер LMX: image.lm2:12679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12679) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe7ae71d09c90c70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsNameAMD`](../../docs/core_catalog/bindings/image.lm2#L22695)

  **Форма вызова [`glIsNameAMD`](../../docs/core_catalog/bindings/image.lm2#L22695):**

  ```lm2
  image\gpu\sdl\glIsNameAMD(input_identifier input_name)
  ```

  Источник: [SDL_opengl_glext.h:5935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5935) · [Адаптер LMX: image.lm2:22688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22688) · [gl.xml:16960](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16960)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2197c95ff40548af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sgl_get_context`](../../docs/core_catalog/bindings/image.lm2#L57078)

  **Форма вызова [`sgl_get_context`](../../docs/core_catalog/bindings/image.lm2#L57078):**

  ```lm2
  image\gpu\sokol\sgl_get_context()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3767) · [Адаптер LMX: image.lm2:57068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57068)

  Источник: [sokol_gl.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-843) · [Адаптер LMX: image.lm2:57068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57068)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_959fe8d6c4661cbd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:843 (sokol: sgl_get_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-843) · [Адаптер LMX: image.lm2:57068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57068)

<a id="family-commands-lifetime"></a>
### Подготовка и завершение контекста

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `desc`, `view` | Контекст графической подсистемы, его настройки или представление ресурса. Setup/Make получает описание; Destroy/Shutdown завершает соответствующее состояние. |

- [`image\gpu\scb_setup`](../../docs/core_catalog/bindings/image.lm2#L57415)

  настройка sokol-cmdbuf

  **Форма вызова [`scb_setup`](../../docs/core_catalog/bindings/image.lm2#L57415):**

  ```lm2
  image\gpu\sokol\scb_setup(input_desc)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1254) · [Адаптер LMX: image.lm2:57410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57410)

  Источник: [sokol_cmdbuf.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-403) · [Адаптер LMX: image.lm2:57410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57410) · [sokol_cmdbuf.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-404) · [Адаптер LMX: image.lm2:57410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57410)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f2d045ae349cc935).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\scb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L57152)

  завершение работы sokol-cmdbuf

  **Форма вызова [`scb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L57152):**

  ```lm2
  image\gpu\sokol\scb_shutdown()
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1263) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_cmdbuf.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-405) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111) · [sokol_cmdbuf.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-406) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2688487161835955).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_alloc_view`](../../docs/core_catalog/bindings/image.lm2#L57065)

  **Форма вызова [`sg_alloc_view`](../../docs/core_catalog/bindings/image.lm2#L57065):**

  ```lm2
  image\gpu\sokol\sg_alloc_view()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28950) · [Адаптер LMX: image.lm2:57060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57060)

  Источник: [sokol_gfx.h:6396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6396) · [Адаптер LMX: image.lm2:57060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57060)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_20c05f0bb70312b2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6396 (sokol: sg_alloc_view)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6396) · [Адаптер LMX: image.lm2:57060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57060)

- [`image\gpu\sg_dealloc_view`](../../docs/core_catalog/bindings/image.lm2#L59687)

  **Форма вызова [`sg_dealloc_view`](../../docs/core_catalog/bindings/image.lm2#L59687):**

  ```lm2
  image\gpu\sokol\sg_dealloc_view(input_view)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29022) · [Адаптер LMX: image.lm2:59683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59683)

  Источник: [sokol_gfx.h:6402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6402) · [Адаптер LMX: image.lm2:59683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59683)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_549f65daf73ae24c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6402 (sokol: sg_dealloc_view)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6402) · [Адаптер LMX: image.lm2:59683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59683)

- [`image\gpu\sg_destroy_view`](../../docs/core_catalog/bindings/image.lm2#L59692)

  **Форма вызова [`sg_destroy_view`](../../docs/core_catalog/bindings/image.lm2#L59692):**

  ```lm2
  image\gpu\sokol\sg_destroy_view(input_view)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29505) · [Адаптер LMX: image.lm2:59683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59683)

  Источник: [sokol_gfx.h:6308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6308) · [Адаптер LMX: image.lm2:59683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59683)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fef051df395644fd).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6308 (sokol: sg_destroy_view)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6308) · [Адаптер LMX: image.lm2:59683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59683)

- [`image\gpu\sg_fail_view`](../../docs/core_catalog/bindings/image.lm2#L59697)

  **Форма вызова [`sg_fail_view`](../../docs/core_catalog/bindings/image.lm2#L59697):**

  ```lm2
  image\gpu\sokol\sg_fail_view(input_view)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29280) · [Адаптер LMX: image.lm2:59683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59683)

  Источник: [sokol_gfx.h:6420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6420) · [Адаптер LMX: image.lm2:59683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59683)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c95080c32278c875).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6420 (sokol: sg_fail_view)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6420) · [Адаптер LMX: image.lm2:59683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59683)

- [`image\gpu\sg_init_view`](../../docs/core_catalog/bindings/image.lm2#L56378)

  **Форма вызова [`sg_init_view`](../../docs/core_catalog/bindings/image.lm2#L56378):**

  ```lm2
  image\gpu\sokol\sg_init_view(input_view input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29115) · [Адаптер LMX: image.lm2:56372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56372)

  Источник: [sokol_gfx.h:6408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6408) · [Адаптер LMX: image.lm2:56372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56372)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_500ff17eb1bddbbf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6408 (sokol: sg_init_view)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6408) · [Адаптер LMX: image.lm2:56372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56372)

- [`image\gpu\sg_make_view`](../../docs/core_catalog/bindings/image.lm2#L57667)

  **Форма вызова [`sg_make_view`](../../docs/core_catalog/bindings/image.lm2#L57667):**

  ```lm2
  image\gpu\sokol\sg_make_view(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29410) · [Адаптер LMX: image.lm2:57662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57662)

  Источник: [sokol_gfx.h:6302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6302) · [Адаптер LMX: image.lm2:57662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57662)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c9ca93e6bdaa04fd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6302 (sokol: sg_make_view)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6302) · [Адаптер LMX: image.lm2:57662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57662)

- [`image\gpu\sg_setup`](../../docs/core_catalog/bindings/image.lm2#L57551)

  настройки и различные function

  **Форма вызова [`sg_setup`](../../docs/core_catalog/bindings/image.lm2#L57551):**

  ```lm2
  image\gpu\sokol\sg_setup(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28793) · [Адаптер LMX: image.lm2:57545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57545)

  Источник: [sokol_gfx.h:6285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6285) · [Адаптер LMX: image.lm2:57545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57545) · [sokol_gfx.h:6286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6286) · [Адаптер LMX: image.lm2:57545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57545)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5ba4459c1b7e019e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6286 (sokol: sg_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6286) · [Адаптер LMX: image.lm2:57545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57545)

- [`image\gpu\sg_shutdown`](../../docs/core_catalog/bindings/image.lm2#L57228)

  **Форма вызова [`sg_shutdown`](../../docs/core_catalog/bindings/image.lm2#L57228):**

  ```lm2
  image\gpu\sokol\sg_shutdown()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28809) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_gfx.h:6287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6287) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_09a464e7d00e3bb1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6287 (sokol: sg_shutdown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6287) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

- [`image\gpu\sg_uninit_view`](../../docs/core_catalog/bindings/image.lm2#L59702)

  **Форма вызова [`sg_uninit_view`](../../docs/core_catalog/bindings/image.lm2#L59702):**

  ```lm2
  image\gpu\sokol\sg_uninit_view(input_view)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29201) · [Адаптер LMX: image.lm2:59683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59683)

  Источник: [sokol_gfx.h:6414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6414) · [Адаптер LMX: image.lm2:59683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59683)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b2fa4220d459b45c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6414 (sokol: sg_uninit_view)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6414) · [Адаптер LMX: image.lm2:59683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59683)

- [`image\gpu\sgl_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L59869)

  **Форма вызова [`sgl_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L59869):**

  ```lm2
  image\gpu\sokol\sgl_destroy_context(input_ctx)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3744) · [Адаптер LMX: image.lm2:59860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59860)

  Источник: [sokol_gl.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-841) · [Адаптер LMX: image.lm2:59860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59860)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1b036cec16ffaf27).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:841 (sokol: sgl_destroy_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-841) · [Адаптер LMX: image.lm2:59860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59860)

- [`image\gpu\sgl_make_context`](../../docs/core_catalog/bindings/image.lm2#L57719)

  контекстные function

  **Форма вызова [`sgl_make_context`](../../docs/core_catalog/bindings/image.lm2#L57719):**

  ```lm2
  image\gpu\sokol\sgl_make_context(input_desc)
  ```

  <a id="worked-capi_2424232952d893dd"></a>
  **Пример на LMX · `sgl_make_context`**

  Соберём входные данные для `sgl_make_context` в одном описании метода.

  ```lm2
  ReadSglMakeContext:
      const: @image\gpu\sokol\sgl_context_desc_t: desc
      return: image\gpu\sokol\sgl_context
      run:
          return: image\gpu\sokol\sgl_make_context(desc)
  ```

  При вызове `run` получим значение типа `sgl_context`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [sokol_gl.h:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3739) · [Адаптер LMX: image.lm2:57712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57712)

  Источник: [sokol_gl.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-839) · [Адаптер LMX: image.lm2:57712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57712) · [sokol_gl.h:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-840) · [Адаптер LMX: image.lm2:57712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57712)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2424232952d893dd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:840 (sokol: sgl_make_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-840) · [Адаптер LMX: image.lm2:57712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57712)

- [`image\gpu\sgl_setup`](../../docs/core_catalog/bindings/image.lm2#L57729)

  настройка/выключение/разное

  **Форма вызова [`sgl_setup`](../../docs/core_catalog/bindings/image.lm2#L57729):**

  ```lm2
  image\gpu\sokol\sgl_setup(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3676) · [Адаптер LMX: image.lm2:57724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57724)

  Источник: [sokol_gl.h:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-831) · [Адаптер LMX: image.lm2:57724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57724) · [sokol_gl.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-832) · [Адаптер LMX: image.lm2:57724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57724)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a220f83c6ade6f9e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:832 (sokol: sgl_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-832) · [Адаптер LMX: image.lm2:57724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57724)

- [`image\gpu\sgl_shutdown`](../../docs/core_catalog/bindings/image.lm2#L57338)

  **Форма вызова [`sgl_shutdown`](../../docs/core_catalog/bindings/image.lm2#L57338):**

  ```lm2
  image\gpu\sokol\sgl_shutdown()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3690) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_gl.h:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-833) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_92e388445e1634fc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:833 (sokol: sgl_shutdown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-833) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

<a id="family-commands-storage"></a>
### Разрешение освобождения памяти объектов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `objectType`, `name` | Вид объекта и его идентификатор. |
| `option` | Режим, разрешающий освобождение backing storage либо задающий требование восстановления его содержимого. Возвращаемое состояние сообщает, сохранились ли данные. |

- [`image\gpu\glObjectPurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23169)

  **Форма вызова [`glObjectPurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23169):**

  ```lm2
  image\gpu\sdl\glObjectPurgeableAPPLE(input_objectType input_name input_option)
  ```

  <a id="worked-capi_2e67777a98137c46"></a>
  **Пример на LMX · `glObjectPurgeableAPPLE`**

  Соберём входные данные для `glObjectPurgeableAPPLE` в одном описании метода.

  ```lm2
  ReadGlObjectPurgeableAPPLE:
      image\gpu\sdl\GLenum: objectType
      image\gpu\sdl\GLuint: name
      image\gpu\sdl\GLenum: option
      return: image\gpu\sdl\GLAPI_GLenum_APIENTRY
      run:
          return: image\gpu\sdl\glObjectPurgeableAPPLE(objectType name option)
  ```

  При вызове `run` получим значение типа `GLAPI_GLenum_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:6208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6208) · [Адаптер LMX: image.lm2:23160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23160) · [gl.xml:19928](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19928)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2e67777a98137c46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glObjectUnpurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23176)

  **Форма вызова [`glObjectUnpurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23176):**

  ```lm2
  image\gpu\sdl\glObjectUnpurgeableAPPLE(input_objectType input_name input_option)
  ```

  Источник: [SDL_opengl_glext.h:6209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6209) · [Адаптер LMX: image.lm2:23160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23160) · [gl.xml:19934](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19934)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bead1b42371a10a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-commands-submit"></a>
### Отправка записанных команд

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `cb` | Командный буфер с ранее записанными командами для отправки GPU. |

- [`image\gpu\scb_submit`](../../docs/core_catalog/bindings/image.lm2#L57987)

  отправить командный buffer в sokol-gfx и перемотать командный buffer (вызов внутри прохода sokol-gfx)

  **Форма вызова [`scb_submit`](../../docs/core_catalog/bindings/image.lm2#L57987):**

  ```lm2
  image\gpu\sokol\scb_submit(input_cb)
  ```

  <a id="worked-capi_9473501d55c3ffb2"></a>
  **Пример на LMX · `scb_submit`**

  Посчитаем вызовы `scb_submit` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sokol\scb_submit(cb)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [sokol_cmdbuf.h:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1445) · [Адаптер LMX: image.lm2:57970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57970)

  Источник: [sokol_cmdbuf.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-412) · [Адаптер LMX: image.lm2:57970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57970) · [sokol_cmdbuf.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-413) · [Адаптер LMX: image.lm2:57970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57970)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9473501d55c3ffb2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

<a id="family-commands-trace"></a>
### Наблюдение за вызовами

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `trace_hooks` | Структура обработчиков трассировки вызовов Sokol. Установка возвращает предыдущий набор обработчиков. |

- [`image\gpu\sg_install_trace_hooks`](../../docs/core_catalog/bindings/image.lm2#L57657)

  **Форма вызова [`sg_install_trace_hooks`](../../docs/core_catalog/bindings/image.lm2#L57657):**

  ```lm2
  image\gpu\sokol\sg_install_trace_hooks(input_trace_hooks)
  ```

  <a id="worked-capi_fc707a7d40365aa3"></a>
  **Пример на LMX · `sg_install_trace_hooks`**

  Соберём входные данные для `sg_install_trace_hooks` в одном описании метода.

  ```lm2
  ReadSgInstallTraceHooks:
      const: @image\gpu\sokol\sg_trace_hooks: trace_hooks
      return: image\gpu\sokol\sg_trace_hooks
      run:
          return: image\gpu\sokol\sg_install_trace_hooks(trace_hooks)
  ```

  При вызове `run` получим значение типа `sg_trace_hooks`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [sokol_gfx.h:28901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28901) · [Адаптер LMX: image.lm2:57652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57652)

  Источник: [sokol_gfx.h:6290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6290) · [Адаптер LMX: image.lm2:57652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57652) · [sokol_gfx.h:6290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6290) · [Адаптер LMX: image.lm2:57652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57652)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fc707a7d40365aa3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6290 (sokol: sg_install_trace_hooks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6290) · [Адаптер LMX: image.lm2:57652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57652)

<a id="family-commands-native"></a>
### Нативная очередь и кодировщик команд

**Аргументы**

Аргументов нет: методы возвращают очередь WebGPU или кодировщик текущего compute-pass из активного контекста Sokol.

- [`image\gpu\sg_wgpu_compute_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L56630)

  WebGPU: возвращает WGPUComputePassEncoder текущего прохода (возвращает 0 при внешнем проходе или в проходе рендеринга)

  **Форма вызова [`sg_wgpu_compute_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L56630):**

  ```lm2
  image\gpu\sokol\sg_wgpu_compute_pass_encoder()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30842) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  Источник: [sokol_gfx.h:6590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6590) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522) · [sokol_gfx.h:6591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6591) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b441dc324649bf94).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6591 (sokol: sg_wgpu_compute_pass_encoder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6591) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

- [`image\gpu\sg_wgpu_queue`](../../docs/core_catalog/bindings/image.lm2#L56642)

  WebGPU: вернуть object WGPUQueue

  **Форма вызова [`sg_wgpu_queue`](../../docs/core_catalog/bindings/image.lm2#L56642):**

  ```lm2
  image\gpu\sokol\sg_wgpu_queue()
  ```

  <a id="worked-capi_c0bac260a452ffbb"></a>
  **Пример на LMX · `sg_wgpu_queue`**

  Сохраним адрес, возвращённый `sg_wgpu_queue`, и проверим его перед обращением к данным.

  ```lm2
  const: @: address := image\gpu\sokol\sg_wgpu_queue()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [sokol_gfx.h:30818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30818) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  Источник: [sokol_gfx.h:6584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6584) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522) · [sokol_gfx.h:6585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6585) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c0bac260a452ffbb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6585 (sokol: sg_wgpu_queue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6585) · [Адаптер LMX: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56522)

<a id="family-commands-context"></a>
### Контекст, слой и размер очереди

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `layer_id` | Контекст или номер слоя, для которого запрашивается состояние очереди либо выполняется рисование. |

- [`image\gpu\sgl_default_context`](../../docs/core_catalog/bindings/image.lm2#L57073)

  **Форма вызова [`sgl_default_context`](../../docs/core_catalog/bindings/image.lm2#L57073):**

  ```lm2
  image\gpu\sokol\sgl_default_context()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3772) · [Адаптер LMX: image.lm2:57068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57068)

  Источник: [sokol_gl.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-844) · [Адаптер LMX: image.lm2:57068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57068)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1df259ab971c3aaa).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:844 (sokol: sgl_default_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-844) · [Адаптер LMX: image.lm2:57068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57068)

- [`image\gpu\sgl_defaults`](../../docs/core_catalog/bindings/image.lm2#L57265)

  рендеринг function состояния

  **Форма вызова [`sgl_defaults`](../../docs/core_catalog/bindings/image.lm2#L57265):**

  ```lm2
  image\gpu\sokol\sgl_defaults()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3870) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_gl.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-861) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111) · [sokol_gl.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-862) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ff35791416f95e1d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:862 (sokol: sgl_defaults)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-862) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

- [`image\gpu\sgl_layer`](../../docs/core_catalog/bindings/image.lm2#L55575)

  **Форма вызова [`sgl_layer`](../../docs/core_catalog/bindings/image.lm2#L55575):**

  ```lm2
  image\gpu\sokol\sgl_layer(input_layer_id)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3891) · [Адаптер LMX: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55555)

  Источник: [sokol_gl.h:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-870) · [Адаптер LMX: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55555) · [sokol_gl.h:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-870) · [Адаптер LMX: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55555)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e7867dcf1ed726f9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:870 (sokol: sgl_layer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-870) · [Адаптер LMX: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55555)

- [`image\gpu\sgl_num_vertices`](../../docs/core_catalog/bindings/image.lm2#L56752)

  получить информацию о записанных vertex и командах в текущем context

  **Форма вызова [`sgl_num_vertices`](../../docs/core_catalog/bindings/image.lm2#L56752):**

  ```lm2
  image\gpu\sokol\sgl_num_vertices()
  ```

  <a id="worked-capi_1f329286b6de9c34"></a>
  **Пример на LMX · `sgl_num_vertices`**

  Сравним результат `sgl_num_vertices` с порогом 16, включая саму границу.

  ```lm2
  int: measured := image\gpu\sokol\sgl_num_vertices(), atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [sokol_gl.h:3776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3776) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  Источник: [sokol_gl.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-846) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687) · [sokol_gl.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-847) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1f329286b6de9c34).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:847 (sokol: sgl_num_vertices)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-847) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

- [`image\gpu\sgl_set_context`](../../docs/core_catalog/bindings/image.lm2#L59874)

  **Форма вызова [`sgl_set_context`](../../docs/core_catalog/bindings/image.lm2#L59874):**

  ```lm2
  image\gpu\sokol\sgl_set_context(input_ctx)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3756) · [Адаптер LMX: image.lm2:59860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59860)

  Источник: [sokol_gl.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-842) · [Адаптер LMX: image.lm2:59860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59860)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_44240057f52ebd0d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:842 (sokol: sgl_set_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-842) · [Адаптер LMX: image.lm2:59860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-59860)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
