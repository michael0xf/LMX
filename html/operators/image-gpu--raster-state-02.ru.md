# Цвет, глубина и raster state — 2

Цвет, глубина и raster state — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L56224) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2633) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-raster-state"></a>
## Цвет, глубина и raster state

Состояние растеризации определяет, какие фрагменты проходят проверки и как их цвет записывается в результат. Настройки цвета, смешивания, глубины и stencil действуют вместе с выбранной геометрией и целью рисования.

<a id="family-raster-state-depth"></a>
### Глубина и stencil

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `func`, `frontfunc`, `backfunc`, `face` | Функция сравнения depth/stencil и сторона примитива. frontfunc/backfunc задают отдельные проверки двух сторон. |
| `ref`, `mask` | Опорное stencil-значение и маска сравниваемых либо записываемых битов. |
| `sfail`, `dpfail`, `dppass`, `fail`, `zfail`, `zpass` | Действие над stencil при провале stencil-проверки, провале depth-проверки и успешном прохождении обеих. |
| `value`, `stencilClearTag`, `stencilTagBits` | Значение очистки depth/stencil или тег и число его битов для расширения очистки. |

- [`image\gpu\glStencilClearTagEXT`](../../docs/core_catalog/bindings/image.lm2#L30137)

  **Форма вызова [`glStencilClearTagEXT`](../../docs/core_catalog/bindings/image.lm2#L30137):**

  ```lm2
  image\gpu\sdl\glStencilClearTagEXT(input_stencilTagBits input_stencilClearTag)
  ```

  Источник: [SDL_opengl_glext.h:8555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8555) · [Адаптер LMX: image.lm2:30130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30130) · [gl.xml:23604](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_349acff02622c621).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilFunc`](../../docs/core_catalog/bindings/image.lm2#L21282)

  Трафарет

  **Форма вызова [`glStencilFunc`](../../docs/core_catalog/bindings/image.lm2#L21282):**

  ```lm2
  image\gpu\sdl\glStencilFunc(input_func input_ref input_mask)
  ```

  Источник: [SDL_opengl.h:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1267) · [Адаптер LMX: image.lm2:21269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21269) · [SDL_opengl.h:1271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1271) · [Адаптер LMX: image.lm2:21269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21269)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dcedef29b0bbc262).

  **По теме:** [DevDocs: glStencilFunc](https://devdocs.io/opengl~4/glstencilfunc.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilFuncSeparate`](../../docs/core_catalog/bindings/image.lm2#L15570)

  **Форма вызова [`glStencilFuncSeparate`](../../docs/core_catalog/bindings/image.lm2#L15570):**

  ```lm2
  image\gpu\sdl\glStencilFuncSeparate(input_face input_func input_ref input_mask)
  ```

  Источник: [SDL_opengl_glext.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1043) · [Адаптер LMX: image.lm2:15555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15555) · [glStencilFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilFuncSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b506428b3421efce).

  **По теме:** [DevDocs: glStencilFuncSeparate](https://devdocs.io/opengl~4/glstencilfuncseparate.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilFuncSeparateATI`](../../docs/core_catalog/bindings/image.lm2#L15585)

  **Форма вызова [`glStencilFuncSeparateATI`](../../docs/core_catalog/bindings/image.lm2#L15585):**

  ```lm2
  image\gpu\sdl\glStencilFuncSeparateATI(input_frontfunc input_backfunc input_ref input_mask)
  ```

  Источник: [SDL_opengl_glext.h:6573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6573) · [Адаптер LMX: image.lm2:15574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15574) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_634ee5458463a777).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilMask`](../../docs/core_catalog/bindings/image.lm2#L8883)

  **Форма вызова [`glStencilMask`](../../docs/core_catalog/bindings/image.lm2#L8883):**

  ```lm2
  image\gpu\sdl\glStencilMask(input_mask)
  ```

  Источник: [SDL_opengl.h:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1273) · [Адаптер LMX: image.lm2:8871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8871) · [glStencilMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilMask.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2ba503513477260f).

  **По теме:** [DevDocs: glStencilMask](https://devdocs.io/opengl~4/glstencilmask.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilMaskSeparate`](../../docs/core_catalog/bindings/image.lm2#L23437)

  **Форма вызова [`glStencilMaskSeparate`](../../docs/core_catalog/bindings/image.lm2#L23437):**

  ```lm2
  image\gpu\sdl\glStencilMaskSeparate(input_face input_mask)
  ```

  <a id="worked-capi_a0963318e37df099"></a>
  **Пример на LMX · `glStencilMaskSeparate`**

  Посчитаем вызовы `glStencilMaskSeparate` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glStencilMaskSeparate(face mask)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1044) · [Адаптер LMX: image.lm2:23428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23428) · [glStencilMaskSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilMaskSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a0963318e37df099).

  **По теме:** [DevDocs: glStencilMaskSeparate](https://devdocs.io/opengl~4/glstencilmaskseparate.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilOp`](../../docs/core_catalog/bindings/image.lm2#L4796)

  **Форма вызова [`glStencilOp`](../../docs/core_catalog/bindings/image.lm2#L4796):**

  ```lm2
  image\gpu\sdl\glStencilOp(input_fail input_zfail input_zpass)
  ```

  Источник: [SDL_opengl.h:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1275) · [Адаптер LMX: image.lm2:4782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4782) · [glStencilOp.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilOp.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_215cd45de4aa08da).

  **По теме:** [DevDocs: glStencilOp](https://devdocs.io/opengl~4/glstencilop.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilOpSeparate`](../../docs/core_catalog/bindings/image.lm2#L4744)

  **Форма вызова [`glStencilOpSeparate`](../../docs/core_catalog/bindings/image.lm2#L4744):**

  ```lm2
  image\gpu\sdl\glStencilOpSeparate(input_face input_sfail input_dpfail input_dppass)
  ```

  Источник: [SDL_opengl_glext.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1042) · [Адаптер LMX: image.lm2:4727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4727) · [glStencilOpSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilOpSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88125d134d51b3b4).

  **По теме:** [DevDocs: glStencilOpSeparate](https://devdocs.io/opengl~4/glstencilopseparate.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilOpSeparateATI`](../../docs/core_catalog/bindings/image.lm2#L4758)

  **Форма вызова [`glStencilOpSeparateATI`](../../docs/core_catalog/bindings/image.lm2#L4758):**

  ```lm2
  image\gpu\sdl\glStencilOpSeparateATI(input_face input_sfail input_dpfail input_dppass)
  ```

  Источник: [SDL_opengl_glext.h:6572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6572) · [Адаптер LMX: image.lm2:4727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4727) · [glStencilOpSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilOpSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98fe1563e0d68ab3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilOpValueAMD`](../../docs/core_catalog/bindings/image.lm2#L23448)

  **Форма вызова [`glStencilOpValueAMD`](../../docs/core_catalog/bindings/image.lm2#L23448):**

  ```lm2
  image\gpu\sdl\glStencilOpValueAMD(input_face input_value)
  ```

  Источник: [SDL_opengl_glext.h:6067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6067) · [Адаптер LMX: image.lm2:23441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23441) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_715f86be713d4b0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-lighting"></a>
### Освещение и материалы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mode` | Модель освещения/тумана и координата или значение тумана. |

- [`image\gpu\glShadeModel`](../../docs/core_catalog/bindings/image.lm2#L4988)

  Освещение

  **Форма вызова [`glShadeModel`](../../docs/core_catalog/bindings/image.lm2#L4988):**

  ```lm2
  image\gpu\sdl\glShadeModel(input_mode)
  ```

  <a id="worked-capi_1fcba6aaf5014fb6"></a>
  **Пример на LMX · `glShadeModel`**

  Вызовем `glShadeModel` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glShadeModel(mode)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl.h:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1192) · [Адаптер LMX: image.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4932) · [SDL_opengl.h:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1196) · [Адаптер LMX: image.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4932)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1fcba6aaf5014fb6).

  **По теме:** [DevDocs: glShadeModel](https://devdocs.io/opengl~2.1/glshademodel.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-raster"></a>
### Растеризация и multisampling

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `pname`, `index`, `val` | Выбранный параметр raster/sample state, его индекс и значение или выходной массив. |

- [`image\gpu\glSetMultisamplefvAMD`](../../docs/core_catalog/bindings/image.lm2#L25565)

  **Форма вызова [`glSetMultisamplefvAMD`](../../docs/core_catalog/bindings/image.lm2#L25565):**

  ```lm2
  image\gpu\sdl\glSetMultisamplefvAMD(input_pname input_index input_val)
  ```

  <a id="worked-capi_28cb27ca66634b1b"></a>
  **Пример на LMX · `glSetMultisamplefvAMD`**

  Вызовем `glSetMultisamplefvAMD` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glSetMultisamplefvAMD(pname index val)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl_glext.h:6004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6004) · [Адаптер LMX: image.lm2:25556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25556) · [gl.xml:23428](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23428)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28cb27ca66634b1b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-color"></a>
### Цвета и маски записи

**Аргументы**

Packed-формы `*P*ui` передают один `uint`, `*P*uiv` — его адрес; `type` задаёт упаковку.

| Параметры | Назначение и использование |
| --- | --- |
| `r`, `g`, `b`, `a`, `red`, `green`, `blue`, `rgba`, `color`, `v` | Цвет отдельными компонентами, вектором или упакованным значением. В ColorMask компоненты являются разрешениями записи соответствующих каналов. |
| `type` | Цветовая таблица/её свойство и формат передаваемых компонентов. |
| `size`, `stride` | Массив цветов, число/размер записей, шаг в байтах, ёмкость результата и область копирования. |
| `color_a`, `color_b`, `amount`, `scale` | Два исходных цвета, доля интерполяции либо масштаб компонентов цвета. |

- [`image\gpu\glSecondaryColor3dEXT`](../../docs/core_catalog/bindings/image.lm2#L4286)

  **Форма вызова [`glSecondaryColor3dEXT`](../../docs/core_catalog/bindings/image.lm2#L4286):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3dEXT(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:8359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8359) · [Адаптер LMX: image.lm2:4270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4270) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5697c9d7fa9a79ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3dv`](../../docs/core_catalog/bindings/image.lm2#L49167)

  **Форма вызова [`glSecondaryColor3dv`](../../docs/core_catalog/bindings/image.lm2#L49167):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3dv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-728) · [Адаптер LMX: image.lm2:49157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49157) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c7ef31a91bb40ffe).

  **По теме:** [DevDocs: glSecondaryColor3dv](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L49172)

  **Форма вызова [`glSecondaryColor3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L49172):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3dvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:8360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8360) · [Адаптер LMX: image.lm2:49157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49157) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd22ac468be9fd47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3f`](../../docs/core_catalog/bindings/image.lm2#L6310)

  **Форма вызова [`glSecondaryColor3f`](../../docs/core_catalog/bindings/image.lm2#L6310):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3f(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-729) · [Адаптер LMX: image.lm2:6301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6301) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0eb990846874e456).

  **По теме:** [DevDocs: glSecondaryColor3f](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3fEXT`](../../docs/core_catalog/bindings/image.lm2#L6317)

  **Форма вызова [`glSecondaryColor3fEXT`](../../docs/core_catalog/bindings/image.lm2#L6317):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3fEXT(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8361) · [Адаптер LMX: image.lm2:6301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6301) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee1aea88b10776d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3fv`](../../docs/core_catalog/bindings/image.lm2#L49634)

  **Форма вызова [`glSecondaryColor3fv`](../../docs/core_catalog/bindings/image.lm2#L49634):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3fv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-730) · [Адаптер LMX: image.lm2:49624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49624) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_50abb27f8e0d069c).

  **По теме:** [DevDocs: glSecondaryColor3fv](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L49639)

  **Форма вызова [`glSecondaryColor3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L49639):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3fvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:8362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8362) · [Адаптер LMX: image.lm2:49624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49624) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eb8f402949254571).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L6900)

  **Форма вызова [`glSecondaryColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L6900):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3hNV(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:10615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10615) · [Адаптер LMX: image.lm2:6884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6884) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_22ecd7588b0fe163).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L49810)

  **Форма вызова [`glSecondaryColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L49810):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3hvNV(input_v)
  ```

  Источник: [SDL_opengl_glext.h:10616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10616) · [Адаптер LMX: image.lm2:49790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49790) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7387fab40bfb3e96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3i`](../../docs/core_catalog/bindings/image.lm2#L7345)

  **Форма вызова [`glSecondaryColor3i`](../../docs/core_catalog/bindings/image.lm2#L7345):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3i(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-731) · [Адаптер LMX: image.lm2:7336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7336) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d67b87501e007c89).

  **По теме:** [DevDocs: glSecondaryColor3i](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3i) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7352)

  **Форма вызова [`glSecondaryColor3iEXT`](../../docs/core_catalog/bindings/image.lm2#L7352):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3iEXT(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:8363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8363) · [Адаптер LMX: image.lm2:7336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7336) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ac5b58597e9d30b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3iv`](../../docs/core_catalog/bindings/image.lm2#L49890)

  **Форма вызова [`glSecondaryColor3iv`](../../docs/core_catalog/bindings/image.lm2#L49890):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3iv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-732) · [Адаптер LMX: image.lm2:49880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49880) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f17d73a6a8780006).

  **По теме:** [DevDocs: glSecondaryColor3iv](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3iv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L49895)

  **Форма вызова [`glSecondaryColor3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L49895):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ivEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:8364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8364) · [Адаптер LMX: image.lm2:49880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-49880) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3a83249fd59d058).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3s`](../../docs/core_catalog/bindings/image.lm2#L7714)

  **Форма вызова [`glSecondaryColor3s`](../../docs/core_catalog/bindings/image.lm2#L7714):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3s(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-733) · [Адаптер LMX: image.lm2:7705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7705) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c0916cd9cc7ba3c3).

  **По теме:** [DevDocs: glSecondaryColor3s](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3s) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3sEXT`](../../docs/core_catalog/bindings/image.lm2#L7721)

  **Форма вызова [`glSecondaryColor3sEXT`](../../docs/core_catalog/bindings/image.lm2#L7721):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3sEXT(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:8365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8365) · [Адаптер LMX: image.lm2:7705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7705) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f3c022a9f4938a53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3sv`](../../docs/core_catalog/bindings/image.lm2#L50059)

  **Форма вызова [`glSecondaryColor3sv`](../../docs/core_catalog/bindings/image.lm2#L50059):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3sv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-734) · [Адаптер LMX: image.lm2:50049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50049) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f1a75dda308597b).

  **По теме:** [DevDocs: glSecondaryColor3sv](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3sv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3svEXT`](../../docs/core_catalog/bindings/image.lm2#L50064)

  **Форма вызова [`glSecondaryColor3svEXT`](../../docs/core_catalog/bindings/image.lm2#L50064):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3svEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:8366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8366) · [Адаптер LMX: image.lm2:50049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50049) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_59d98091a81cfb7b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3ub`](../../docs/core_catalog/bindings/image.lm2#L8133)

  **Форма вызова [`glSecondaryColor3ub`](../../docs/core_catalog/bindings/image.lm2#L8133):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ub(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-735) · [Адаптер LMX: image.lm2:8124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8124) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa4ec0c90d140ee8).

  **По теме:** [DevDocs: glSecondaryColor3ub](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3ub) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3ubEXT`](../../docs/core_catalog/bindings/image.lm2#L8140)

  **Форма вызова [`glSecondaryColor3ubEXT`](../../docs/core_catalog/bindings/image.lm2#L8140):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ubEXT(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:8367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8367) · [Адаптер LMX: image.lm2:8124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8124) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55b779fcf4e148c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L50232)

  **Форма вызова [`glSecondaryColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L50232):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ubv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-736) · [Адаптер LMX: image.lm2:50227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50227) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_384f6359ad786681).

  **По теме:** [DevDocs: glSecondaryColor3ubv](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3ubv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L50237)

  **Форма вызова [`glSecondaryColor3ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L50237):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ubvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:8368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8368) · [Адаптер LMX: image.lm2:50227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50227) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe06901bd4b3d5f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3ui`](../../docs/core_catalog/bindings/image.lm2#L9203)

  **Форма вызова [`glSecondaryColor3ui`](../../docs/core_catalog/bindings/image.lm2#L9203):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3ui(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-737) · [Адаптер LMX: image.lm2:9194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9194) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c04c104a13f7aa5d).

  **По теме:** [DevDocs: glSecondaryColor3ui](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3ui) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9210)

  **Форма вызова [`glSecondaryColor3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9210):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3uiEXT(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:8369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8369) · [Адаптер LMX: image.lm2:9194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9194) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb17315c0dd5a0a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L50272)

  **Форма вызова [`glSecondaryColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L50272):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3uiv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-738) · [Адаптер LMX: image.lm2:50267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50267) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e70f7849a02072e9).

  **По теме:** [DevDocs: glSecondaryColor3uiv](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3uiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L50277)

  **Форма вызова [`glSecondaryColor3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L50277):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3uivEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:8370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8370) · [Адаптер LMX: image.lm2:50267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50267) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a5e0af2e0b14a57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3us`](../../docs/core_catalog/bindings/image.lm2#L9657)

  **Форма вызова [`glSecondaryColor3us`](../../docs/core_catalog/bindings/image.lm2#L9657):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3us(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-739) · [Адаптер LMX: image.lm2:9648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9648) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5eba27ef87712d77).

  **По теме:** [DevDocs: glSecondaryColor3us](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3us) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3usEXT`](../../docs/core_catalog/bindings/image.lm2#L9664)

  **Форма вызова [`glSecondaryColor3usEXT`](../../docs/core_catalog/bindings/image.lm2#L9664):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3usEXT(input_red input_green input_blue)
  ```

  Источник: [SDL_opengl_glext.h:8371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8371) · [Адаптер LMX: image.lm2:9648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9648) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ccac57d5762a3c9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3usv`](../../docs/core_catalog/bindings/image.lm2#L50312)

  **Форма вызова [`glSecondaryColor3usv`](../../docs/core_catalog/bindings/image.lm2#L50312):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3usv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-740) · [Адаптер LMX: image.lm2:50307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50307) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11146f7164637bb6).

  **По теме:** [DevDocs: glSecondaryColor3usv](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3usv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3usvEXT`](../../docs/core_catalog/bindings/image.lm2#L50317)

  **Форма вызова [`glSecondaryColor3usvEXT`](../../docs/core_catalog/bindings/image.lm2#L50317):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3usvEXT(input_v)
  ```

  Источник: [SDL_opengl_glext.h:8372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8372) · [Адаптер LMX: image.lm2:50307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-50307) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a0898448d36f9364).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L27785)

  **Форма вызова [`glSecondaryColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L27785):**

  ```lm2
  image\gpu\sdl\glSecondaryColorFormatNV(input_size input_type input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11924) · [Адаптер LMX: image.lm2:27769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27769) · [gl.xml:23311](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23311)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_18e1f8baf5543c33).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L23813)

  **Форма вызова [`glSecondaryColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L23813):**

  ```lm2
  image\gpu\sdl\glSecondaryColorP3ui(input_type input_color)
  ```

  Источник: [SDL_opengl_glext.h:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1924) · [Адаптер LMX: image.lm2:23794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23794) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_945a08486802df6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L27278)

  **Форма вызова [`glSecondaryColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L27278):**

  ```lm2
  image\gpu\sdl\glSecondaryColorP3uiv(input_type input_color)
  ```

  Источник: [SDL_opengl_glext.h:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1925) · [Адаптер LMX: image.lm2:27259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27259) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8f1c849af55d371).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sg_color_lerp`](../../docs/core_catalog/bindings/image.lm2#L57393)

  **Форма вызова [`sg_color_lerp`](../../docs/core_catalog/bindings/image.lm2#L57393):**

  ```lm2
  image\gpu\sokol\sg_color_lerp(input_color_a input_color_b input_amount)
  ```

  **Реализация в заголовке:** [sokol_color.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1114) · [Адаптер LMX: image.lm2:57384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57384)

  Источник: [sokol_color.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-157) · [Адаптер LMX: image.lm2:57384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57384) · [sokol_color.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-157) · [Адаптер LMX: image.lm2:57384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57384)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f135ca15f0fa0ae5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_color_lerp_precise`](../../docs/core_catalog/bindings/image.lm2#L57400)

  **Форма вызова [`sg_color_lerp_precise`](../../docs/core_catalog/bindings/image.lm2#L57400):**

  ```lm2
  image\gpu\sokol\sg_color_lerp_precise(input_color_a input_color_b input_amount)
  ```

  **Реализация в заголовке:** [sokol_color.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1126) · [Адаптер LMX: image.lm2:57384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57384)

  Источник: [sokol_color.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-158) · [Адаптер LMX: image.lm2:57384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57384) · [sokol_color.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-158) · [Адаптер LMX: image.lm2:57384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57384)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_47d704b9cc76d005).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_color_multiply`](../../docs/core_catalog/bindings/image.lm2#L57379)

  **Форма вызова [`sg_color_multiply`](../../docs/core_catalog/bindings/image.lm2#L57379):**

  ```lm2
  image\gpu\sokol\sg_color_multiply(input_color input_scale)
  ```

  **Реализация в заголовке:** [sokol_color.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1138) · [Адаптер LMX: image.lm2:57372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57372)

  Источник: [sokol_color.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-159) · [Адаптер LMX: image.lm2:57372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57372) · [sokol_color.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-159) · [Адаптер LMX: image.lm2:57372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57372)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_487ac5882f456983).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_make_color`](../../docs/core_catalog/bindings/image.lm2#L61431)

  **Форма вызова [`sg_make_color`](../../docs/core_catalog/bindings/image.lm2#L61431):**

  ```lm2
  image\gpu\sokol\sg_make_color(input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_color.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1043) · [Адаптер LMX: image.lm2:61420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61420)

  Источник: [sokol_color.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1043) · [Адаптер LMX: image.lm2:61420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61420)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_63b3246c7935454a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_make_color_1i`](../../docs/core_catalog/bindings/image.lm2#L61315)

  **Форма вызова [`sg_make_color_1i`](../../docs/core_catalog/bindings/image.lm2#L61315):**

  ```lm2
  image\gpu\sokol\sg_make_color_1i(input_rgba)
  ```

  <a id="worked-capi_847faeaf4c70010c"></a>
  **Пример на LMX · `sg_make_color_1i`**

  Соберём входные данные для `sg_make_color_1i` в одном описании метода.

  ```lm2
  ReadSgMakeColor1i:
      uint32_t: rgba
      return: image\gpu\sokol\sg_color
      run:
          return: image\gpu\sokol\sg_make_color_1i(rgba)
  ```

  При вызове `run` получим значение типа `sg_color`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [sokol_color.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1105) · [Адаптер LMX: image.lm2:61310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61310)

  Источник: [sokol_color.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-156) · [Адаптер LMX: image.lm2:61310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61310)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_847faeaf4c70010c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_make_color_4b`](../../docs/core_catalog/bindings/image.lm2#L61439)

  **Форма вызова [`sg_make_color_4b`](../../docs/core_catalog/bindings/image.lm2#L61439):**

  ```lm2
  image\gpu\sokol\sg_make_color_4b(input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_color.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-1096) · [Адаптер LMX: image.lm2:61420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61420)

  Источник: [sokol_color.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_color.h&lang=ru#line-155) · [Адаптер LMX: image.lm2:61420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61420)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_17b988bbf92b4c34).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sgl_c3b`](../../docs/core_catalog/bindings/image.lm2#L61416)

  **Форма вызова [`sgl_c3b`](../../docs/core_catalog/bindings/image.lm2#L61416):**

  ```lm2
  image\gpu\sokol\sgl_c3b(input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4139) · [Адаптер LMX: image.lm2:61400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61400)

  Источник: [sokol_gl.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-901) · [Адаптер LMX: image.lm2:61400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61400)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_62abe40058fd790c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:901 (sokol: sgl_c3b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-901) · [Адаптер LMX: image.lm2:61400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61400)

- [`image\gpu\sgl_c3f`](../../docs/core_catalog/bindings/image.lm2#L56517)

  **Форма вызова [`sgl_c3f`](../../docs/core_catalog/bindings/image.lm2#L56517):**

  ```lm2
  image\gpu\sokol\sgl_c3f(input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4125) · [Адаптер LMX: image.lm2:56502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56502)

  Источник: [sokol_gl.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-899) · [Адаптер LMX: image.lm2:56502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56502)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7f47b2c9c7242c45).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:899 (sokol: sgl_c3f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-899) · [Адаптер LMX: image.lm2:56502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56502)

- [`image\gpu\sgl_c4b`](../../docs/core_catalog/bindings/image.lm2#L61476)

  **Форма вызова [`sgl_c4b`](../../docs/core_catalog/bindings/image.lm2#L61476):**

  ```lm2
  image\gpu\sokol\sgl_c4b(input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4146) · [Адаптер LMX: image.lm2:61458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61458)

  Источник: [sokol_gl.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-902) · [Адаптер LMX: image.lm2:61458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61458)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_be05953a21f7e275).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:902 (sokol: sgl_c4b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-902) · [Адаптер LMX: image.lm2:61458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61458)

- [`image\gpu\sgl_c4f`](../../docs/core_catalog/bindings/image.lm2#L56555)

  **Форма вызова [`sgl_c4f`](../../docs/core_catalog/bindings/image.lm2#L56555):**

  ```lm2
  image\gpu\sokol\sgl_c4f(input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4132) · [Адаптер LMX: image.lm2:56537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56537)

  Источник: [sokol_gl.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-900) · [Адаптер LMX: image.lm2:56537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56537)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8118c21883364acc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:900 (sokol: sgl_c4f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-900) · [Адаптер LMX: image.lm2:56537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56537)

<a id="family-raster-state-extra-color"></a>
### Цвет и маски записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `rgba` | Упакованный цвет текущей вершины. |
| `res`, `in`, `outX`, `outY`, `outZ`, `outW` | Регистр результата, источник и маски записи его компонентов. |

- [`image\gpu\glWriteMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L42381)

  **Форма вызова [`glWriteMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L42381):**

  ```lm2
  image\gpu\sdl\glWriteMaskEXT(input_res input_in input_outX input_outY input_outZ input_outW)
  ```

  Источник: [SDL_opengl_glext.h:9294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9294) · [Адаптер LMX: image.lm2:42356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42356) · [gl.xml:29687](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39fc351cf33824f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sgl_c1i`](../../docs/core_catalog/bindings/image.lm2#L61328)

  **Форма вызова [`sgl_c1i`](../../docs/core_catalog/bindings/image.lm2#L61328):**

  ```lm2
  image\gpu\sokol\sgl_c1i(input_rgba)
  ```

  <a id="worked-capi_f47f52aeae8533b4"></a>
  **Пример на LMX · `sgl_c1i`**

  Посчитаем вызовы `sgl_c1i` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sokol\sgl_c1i(rgba)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [sokol_gl.h:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4153) · [Адаптер LMX: image.lm2:61319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61319)

  Источник: [sokol_gl.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-903) · [Адаптер LMX: image.lm2:61319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61319) · [sokol_gl.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-903) · [Адаптер LMX: image.lm2:61319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61319)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f47f52aeae8533b4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:903 (sokol: sgl_c1i)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-903) · [Адаптер LMX: image.lm2:61319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61319)

<a id="family-raster-state-precision"></a>
### Плитки, спрайты и субпиксельная точность

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `width`, `height`, `preserveMask` | Прямоугольник плиточного рисования и маска содержимого, сохраняемого при начале/завершении. |
| `pname`, `param`, `params` | Свойство спрайта и его значение/массив. |
| `xbits`, `ybits` | Количество битов субпиксельной точности по каждой оси. |

- [`image\gpu\glSpriteParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L18646)

  **Форма вызова [`glSpriteParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L18646):**

  ```lm2
  image\gpu\sdl\glSpriteParameterfSGIX(input_pname input_param)
  ```

  <a id="worked-capi_7e77be3a9512010b"></a>
  **Пример на LMX · `glSpriteParameterfSGIX`**

  Посчитаем вызовы `glSpriteParameterfSGIX` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glSpriteParameterfSGIX(pname param)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:12886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12886) · [Адаптер LMX: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18587)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e77be3a9512010b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSpriteParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L26644)

  **Форма вызова [`glSpriteParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L26644):**

  ```lm2
  image\gpu\sdl\glSpriteParameterfvSGIX(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12887) · [Адаптер LMX: image.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26587)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_109ff5a38a2ac1f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSpriteParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L19177)

  **Форма вызова [`glSpriteParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L19177):**

  ```lm2
  image\gpu\sdl\glSpriteParameteriSGIX(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12888) · [Адаптер LMX: image.lm2:19120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05621d297c56e77d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSpriteParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L26876)

  **Форма вызова [`glSpriteParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L26876):**

  ```lm2
  image\gpu\sdl\glSpriteParameterivSGIX(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12889) · [Адаптер LMX: image.lm2:26835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26835)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92d15f496e5dc9b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStartTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L43752)

  **Форма вызова [`glStartTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L43752):**

  ```lm2
  image\gpu\sdl\glStartTilingQCOM(input_x input_y input_width input_height input_preserveMask)
  ```

  Источник: [SDL_opengles2_gl2ext.h:4014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-4014) · [Адаптер LMX: image.lm2:43739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43739) · [gl.xml:23591](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23591)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88bdcb0da48a6d6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSubpixelPrecisionBiasNV`](../../docs/core_catalog/bindings/image.lm2#L9586)

  **Форма вызова [`glSubpixelPrecisionBiasNV`](../../docs/core_catalog/bindings/image.lm2#L9586):**

  ```lm2
  image\gpu\sdl\glSubpixelPrecisionBiasNV(input_xbits input_ybits)
  ```

  Источник: [SDL_opengl_glext.h:10088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10088) · [Адаптер LMX: image.lm2:9579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9579) · [gl.xml:23750](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23750)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9de870c347138979).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
