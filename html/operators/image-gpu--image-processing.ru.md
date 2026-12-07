# Обработка пикселей и свёртки

Обработка пикселей и свёртки — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2707) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-image-processing"></a>
## Обработка пикселей и свёртки

Операции обработки пикселей задают преобразование цветовых компонентов, таблицы значений и свёртки. Для свёртки отдельно задаются ядро и область данных; параметры обработки выбираются до команды, которая использует изображение.

<a id="family-image-processing-convolution"></a>
### Свёртки и фильтры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `format`, `internalformat`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `image`, `row`, `column`, `span` | Ядро двумерной свёртки либо отдельные массивы строкового/столбцового ядра. Get записывает коэффициенты в выходные массивы. |
| `width`, `height`, `x`, `y` | Размеры ядра или область framebuffer, из которой оно копируется. |
| `bufSize`, `rowBufSize`, `columnBufSize` | Ёмкости выходных массивов в байтах. |
| `pname`, `param`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |

- [`image\gpu\glConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L16247)

  **Форма вызова [`glConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L16247):**

  ```lm2
  image\gpu\sdl\glConvolutionFilter1D(input_target input_internalformat input_width input_format input_type input_image)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2439) · [glConvolutionFilter1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionFilter1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40aff3262b07d807).

- [`image\gpu\glConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L16181)

  **Форма вызова [`glConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L16181):**

  ```lm2
  image\gpu\sdl\glConvolutionFilter1DEXT(input_target input_internalformat input_width input_format input_type input_image)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6947) · [glConvolutionFilter1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionFilter1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d65286cf25187603).

- [`image\gpu\glConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L16437)

  **Форма вызова [`glConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L16437):**

  ```lm2
  image\gpu\sdl\glConvolutionFilter2D(input_target input_internalformat input_width input_height input_format input_type input_image)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2443) · [glConvolutionFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionFilter2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d04013a81cce44bf).

- [`image\gpu\glConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L16362)

  **Форма вызова [`glConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L16362):**

  ```lm2
  image\gpu\sdl\glConvolutionFilter2DEXT(input_target input_internalformat input_width input_height input_format input_type input_image)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6948) · [glConvolutionFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionFilter2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92ddceb37c936c81).

- [`image\gpu\glConvolutionParameterf`](../../docs/core_catalog/bindings/image.lm2#L15136)

  **Форма вызова [`glConvolutionParameterf`](../../docs/core_catalog/bindings/image.lm2#L15136):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterf(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2447) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f84a7c2d36311dde).

- [`image\gpu\glConvolutionParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L15117)

  **Форма вызова [`glConvolutionParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L15117):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterfEXT(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6949) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_705e18a3c1f06665).

- [`image\gpu\glConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L18448)

  **Форма вызова [`glConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L18448):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterfv(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2450) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb9e343117bffb09).

- [`image\gpu\glConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L18399)

  **Форма вызова [`glConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L18399):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterfvEXT(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6950) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_929e63f51f3db604).

- [`image\gpu\glConvolutionParameteri`](../../docs/core_catalog/bindings/image.lm2#L15334)

  **Форма вызова [`glConvolutionParameteri`](../../docs/core_catalog/bindings/image.lm2#L15334):**

  ```lm2
  image\gpu\sdl\glConvolutionParameteri(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2453) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fc403473f719fa17).

- [`image\gpu\glConvolutionParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L15315)

  **Форма вызова [`glConvolutionParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L15315):**

  ```lm2
  image\gpu\sdl\glConvolutionParameteriEXT(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6951) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e976906f544e5f71).

- [`image\gpu\glConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L18656)

  **Форма вызова [`glConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L18656):**

  ```lm2
  image\gpu\sdl\glConvolutionParameteriv(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2456) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d4072e58145085c).

- [`image\gpu\glConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L18577)

  **Форма вызова [`glConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L18577):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterivEXT(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6952) · [glConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6289c0a44c065b7a).

- [`image\gpu\glConvolutionParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L14958)

  **Форма вызова [`glConvolutionParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L14958):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterxOES(input_target input_pname input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5567)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e8352fe355c8975).

- [`image\gpu\glConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L18267)

  **Форма вызова [`glConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L18267):**

  ```lm2
  image\gpu\sdl\glConvolutionParameterxvOES(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5568)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8840d4e7a087860).

- [`image\gpu\glCopyConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L15797)

  **Форма вызова [`glCopyConvolutionFilter1D`](../../docs/core_catalog/bindings/image.lm2#L15797):**

  ```lm2
  image\gpu\sdl\glCopyConvolutionFilter1D(input_target input_internalformat input_x input_y input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2459) · [glCopyConvolutionFilter1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyConvolutionFilter1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9cbd3a49d973ca3f).

- [`image\gpu\glCopyConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15756)

  **Форма вызова [`glCopyConvolutionFilter1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15756):**

  ```lm2
  image\gpu\sdl\glCopyConvolutionFilter1DEXT(input_target input_internalformat input_x input_y input_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6953) · [glCopyConvolutionFilter1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyConvolutionFilter1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d446edd8910c021).

- [`image\gpu\glCopyConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L15922)

  **Форма вызова [`glCopyConvolutionFilter2D`](../../docs/core_catalog/bindings/image.lm2#L15922):**

  ```lm2
  image\gpu\sdl\glCopyConvolutionFilter2D(input_target input_internalformat input_x input_y input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2462) · [glCopyConvolutionFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyConvolutionFilter2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed0726e09e321f76).

- [`image\gpu\glCopyConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15897)

  **Форма вызова [`glCopyConvolutionFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15897):**

  ```lm2
  image\gpu\sdl\glCopyConvolutionFilter2DEXT(input_target input_internalformat input_x input_y input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6954) · [glCopyConvolutionFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyConvolutionFilter2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_849f3295877aab55).

- [`image\gpu\glGetConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L14698)

  **Форма вызова [`glGetConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L14698):**

  ```lm2
  image\gpu\sdl\glGetConvolutionFilter(input_target input_format input_type input_image)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2466) · [glGetConvolutionFilter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetConvolutionFilter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_768535b0256e78aa).

- [`image\gpu\glGetConvolutionFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L14488)

  **Форма вызова [`glGetConvolutionFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L14488):**

  ```lm2
  image\gpu\sdl\glGetConvolutionFilterEXT(input_target input_format input_type input_image)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6955) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a17e5ea4ac650c63).

- [`image\gpu\glGetConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17566)

  **Форма вызова [`glGetConvolutionParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17566):**

  ```lm2
  image\gpu\sdl\glGetConvolutionParameterfv(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2469) · [glGetConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc9cdc7cd83845ed).

- [`image\gpu\glGetConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17503)

  **Форма вызова [`glGetConvolutionParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17503):**

  ```lm2
  image\gpu\sdl\glGetConvolutionParameterfvEXT(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6956)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c7cb6367c3cd4ee).

- [`image\gpu\glGetConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17960)

  **Форма вызова [`glGetConvolutionParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17960):**

  ```lm2
  image\gpu\sdl\glGetConvolutionParameteriv(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2472) · [glGetConvolutionParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetConvolutionParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5986d1467c9de350).

- [`image\gpu\glGetConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17803)

  **Форма вызова [`glGetConvolutionParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17803):**

  ```lm2
  image\gpu\sdl\glGetConvolutionParameterivEXT(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6957)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d166008647256215).

- [`image\gpu\glGetConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L17312)

  **Форма вызова [`glGetConvolutionParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L17312):**

  ```lm2
  image\gpu\sdl\glGetConvolutionParameterxvOES(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5574)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a32c7f1052fbf2b).

- [`image\gpu\glGetSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L14745)

  **Форма вызова [`glGetSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L14745):**

  ```lm2
  image\gpu\sdl\glGetSeparableFilter(input_target input_format input_type input_row input_column input_span)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2479) · [glGetSeparableFilter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetSeparableFilter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7266c7cf7b9aa8d0).

- [`image\gpu\glGetSeparableFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L14765)

  **Форма вызова [`glGetSeparableFilterEXT`](../../docs/core_catalog/bindings/image.lm2#L14765):**

  ```lm2
  image\gpu\sdl\glGetSeparableFilterEXT(input_target input_format input_type input_row input_column input_span)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6958) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84cf2b8988aae0a7).

- [`image\gpu\glGetnConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L14064)

  **Форма вызова [`glGetnConvolutionFilter`](../../docs/core_catalog/bindings/image.lm2#L14064):**

  ```lm2
  image\gpu\sdl\glGetnConvolutionFilter(input_target input_format input_type input_bufSize input_image)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3134) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09287445bf02503e).

- [`image\gpu\glGetnConvolutionFilterARB`](../../docs/core_catalog/bindings/image.lm2#L14073)

  **Форма вызова [`glGetnConvolutionFilterARB`](../../docs/core_catalog/bindings/image.lm2#L14073):**

  ```lm2
  image\gpu\sdl\glGetnConvolutionFilterARB(input_target input_format input_type input_bufSize input_image)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4275) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e978c02a04888c77).

- [`image\gpu\glGetnSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L14167)

  **Форма вызова [`glGetnSeparableFilter`](../../docs/core_catalog/bindings/image.lm2#L14167):**

  ```lm2
  image\gpu\sdl\glGetnSeparableFilter(input_target input_format input_type input_rowBufSize input_row input_columnBufSize input_column input_span)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3135) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05bcda8aa4c316a6).

- [`image\gpu\glGetnSeparableFilterARB`](../../docs/core_catalog/bindings/image.lm2#L14179)

  **Форма вызова [`glGetnSeparableFilterARB`](../../docs/core_catalog/bindings/image.lm2#L14179):**

  ```lm2
  image\gpu\sdl\glGetnSeparableFilterARB(input_target input_format input_type input_rowBufSize input_row input_columnBufSize input_column input_span)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4276) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7c8d229ab5d70f9).

- [`image\gpu\glSeparableFilter2D`](../../docs/core_catalog/bindings/image.lm2#L16477)

  **Форма вызова [`glSeparableFilter2D`](../../docs/core_catalog/bindings/image.lm2#L16477):**

  ```lm2
  image\gpu\sdl\glSeparableFilter2D(input_target input_internalformat input_width input_height input_format input_type input_row input_column)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2475) · [glSeparableFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSeparableFilter2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_313fef4d55f82327).

- [`image\gpu\glSeparableFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L16402)

  **Форма вызова [`glSeparableFilter2DEXT`](../../docs/core_catalog/bindings/image.lm2#L16402):**

  ```lm2
  image\gpu\sdl\glSeparableFilter2DEXT(input_target input_internalformat input_width input_height input_format input_type input_row input_column)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6959) · [glSeparableFilter2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSeparableFilter2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04e50cdbafe31358).

<a id="family-image-processing-statistics"></a>
### Гистограммы и диапазоны

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `format`, `internalformat`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `width` | Число столбцов гистограммы. |
| `sink`, `reset` | sink прекращает дальнейшую обработку после накопления статистики; reset очищает её после чтения. |
| `values`, `bufSize` | Выходные счётчики/минимумы/максимумы и ёмкость массива в байтах. |
| `pname`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |

- [`image\gpu\glGetHistogram`](../../docs/core_catalog/bindings/image.lm2#L13270)

  **Форма вызова [`glGetHistogram`](../../docs/core_catalog/bindings/image.lm2#L13270):**

  ```lm2
  image\gpu\sdl\glGetHistogram(input_target input_reset input_format input_type input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2414) · [glGetHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetHistogram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_939bea9051aaa795).

- [`image\gpu\glGetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L13236)

  **Форма вызова [`glGetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L13236):**

  ```lm2
  image\gpu\sdl\glGetHistogramEXT(input_target input_reset input_format input_type input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7969) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f5069c7c43b3b0e).

- [`image\gpu\glGetHistogramParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17575)

  **Форма вызова [`glGetHistogramParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17575):**

  ```lm2
  image\gpu\sdl\glGetHistogramParameterfv(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2418) · [glGetHistogramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetHistogramParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c17ee84cddc64b60).

- [`image\gpu\glGetHistogramParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17510)

  **Форма вызова [`glGetHistogramParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17510):**

  ```lm2
  image\gpu\sdl\glGetHistogramParameterfvEXT(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7970)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41f3625c54cead90).

- [`image\gpu\glGetHistogramParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17969)

  **Форма вызова [`glGetHistogramParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17969):**

  ```lm2
  image\gpu\sdl\glGetHistogramParameteriv(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2421) · [glGetHistogramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetHistogramParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4fe47eaa352910d1).

- [`image\gpu\glGetHistogramParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17825)

  **Форма вызова [`glGetHistogramParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17825):**

  ```lm2
  image\gpu\sdl\glGetHistogramParameterivEXT(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7971)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb9cc84a91766b04).

- [`image\gpu\glGetHistogramParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L17319)

  **Форма вызова [`glGetHistogramParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L17319):**

  ```lm2
  image\gpu\sdl\glGetHistogramParameterxvOES(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5575)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb7077d2a8c88bba).

- [`image\gpu\glGetnHistogram`](../../docs/core_catalog/bindings/image.lm2#L13188)

  **Форма вызова [`glGetnHistogram`](../../docs/core_catalog/bindings/image.lm2#L13188):**

  ```lm2
  image\gpu\sdl\glGetnHistogram(input_target input_reset input_format input_type input_bufSize input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3136) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7172b5d1641f9bb5).

- [`image\gpu\glGetnHistogramARB`](../../docs/core_catalog/bindings/image.lm2#L13198)

  **Форма вызова [`glGetnHistogramARB`](../../docs/core_catalog/bindings/image.lm2#L13198):**

  ```lm2
  image\gpu\sdl\glGetnHistogramARB(input_target input_reset input_format input_type input_bufSize input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4277) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57b9f7c7f5b17350).

- [`image\gpu\glHistogram`](../../docs/core_catalog/bindings/image.lm2#L22391)

  **Форма вызова [`glHistogram`](../../docs/core_catalog/bindings/image.lm2#L22391):**

  ```lm2
  image\gpu\sdl\glHistogram(input_target input_width input_internalformat input_sink)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2409) · [glHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glHistogram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2fe9615a59bc5cb2).

- [`image\gpu\glHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L22370)

  **Форма вызова [`glHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L22370):**

  ```lm2
  image\gpu\sdl\glHistogramEXT(input_target input_width input_internalformat input_sink)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7975) · [glHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glHistogram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ea3dfdc3552995d).

- [`image\gpu\glMinmax`](../../docs/core_catalog/bindings/image.lm2#L13851)

  **Форма вызова [`glMinmax`](../../docs/core_catalog/bindings/image.lm2#L13851):**

  ```lm2
  image\gpu\sdl\glMinmax(input_target input_internalformat input_sink)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2424) · [glMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMinmax.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a0f256639ddb9fbe).

- [`image\gpu\glMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L13833)

  **Форма вызова [`glMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L13833):**

  ```lm2
  image\gpu\sdl\glMinmaxEXT(input_target input_internalformat input_sink)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7976) · [glMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMinmax.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61398d2bfaa869c9).

- [`image\gpu\glResetHistogram`](../../docs/core_catalog/bindings/image.lm2#L5497)

  **Форма вызова [`glResetHistogram`](../../docs/core_catalog/bindings/image.lm2#L5497):**

  ```lm2
  image\gpu\sdl\glResetHistogram(input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2412) · [glResetHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glResetHistogram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4210f0808a6fbf7e).

- [`image\gpu\glResetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L5483)

  **Форма вызова [`glResetHistogramEXT`](../../docs/core_catalog/bindings/image.lm2#L5483):**

  ```lm2
  image\gpu\sdl\glResetHistogramEXT(input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7977) · [glResetHistogram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glResetHistogram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae788baa96c3548b).

- [`image\gpu\glResetMinmax`](../../docs/core_catalog/bindings/image.lm2#L5502)

  **Форма вызова [`glResetMinmax`](../../docs/core_catalog/bindings/image.lm2#L5502):**

  ```lm2
  image\gpu\sdl\glResetMinmax(input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2427) · [glResetMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glResetMinmax.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb0959f3bb3cfce5).

- [`image\gpu\glResetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L5488)

  **Форма вызова [`glResetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L5488):**

  ```lm2
  image\gpu\sdl\glResetMinmaxEXT(input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7978) · [glResetMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glResetMinmax.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76c5236f06ac26e1).

<a id="family-image-processing-lookup"></a>
### Таблицы компонентов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `map` | Выбираемая таблица отображения компонентов. |
| `values`, `mapsize`, `size`, `bufSize` | Массив значений и число элементов; bufSize ограничивает выходной буфер в байтах. |
| `pname`, `param` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |

- [`image\gpu\glGetPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L26437)

  **Форма вызова [`glGetPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L26437):**

  ```lm2
  image\gpu\sdl\glGetPixelMapfv(input_map input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1245) · [glGetPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetPixelMap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_45c673fec975d461).

- [`image\gpu\glGetPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L26603)

  **Форма вызова [`glGetPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L26603):**

  ```lm2
  image\gpu\sdl\glGetPixelMapuiv(input_map input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1246) · [glGetPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetPixelMap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8700688760903394).

- [`image\gpu\glGetPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L26629)

  **Форма вызова [`glGetPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L26629):**

  ```lm2
  image\gpu\sdl\glGetPixelMapusv(input_map input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1247) · [glGetPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetPixelMap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98aec06c4b3813ff).

- [`image\gpu\glGetPixelMapxv`](../../docs/core_catalog/bindings/image.lm2#L21790)

  **Форма вызова [`glGetPixelMapxv`](../../docs/core_catalog/bindings/image.lm2#L21790):**

  ```lm2
  image\gpu\sdl\glGetPixelMapxv(input_map input_size input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5579) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d1e8290b500a2a44).

- [`image\gpu\glGetnPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L23418)

  **Форма вызова [`glGetnPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L23418):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapfv(input_map input_bufSize input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3129) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ec15b63cadc7905b).

- [`image\gpu\glGetnPixelMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L23425)

  **Форма вызова [`glGetnPixelMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L23425):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapfvARB(input_map input_bufSize input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4270) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1307e4bea448ae19).

- [`image\gpu\glGetnPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L23439)

  **Форма вызова [`glGetnPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L23439):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapuiv(input_map input_bufSize input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3130) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7bef97d82982a826).

- [`image\gpu\glGetnPixelMapuivARB`](../../docs/core_catalog/bindings/image.lm2#L23446)

  **Форма вызова [`glGetnPixelMapuivARB`](../../docs/core_catalog/bindings/image.lm2#L23446):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapuivARB(input_map input_bufSize input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4271) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54e6af7a3ad66d25).

- [`image\gpu\glGetnPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L23486)

  **Форма вызова [`glGetnPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L23486):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapusv(input_map input_bufSize input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3131) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3d4dd8be23b211e).

- [`image\gpu\glGetnPixelMapusvARB`](../../docs/core_catalog/bindings/image.lm2#L23493)

  **Форма вызова [`glGetnPixelMapusvARB`](../../docs/core_catalog/bindings/image.lm2#L23493):**

  ```lm2
  image\gpu\sdl\glGetnPixelMapusvARB(input_map input_bufSize input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4272) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efaa756d2519c1ab).

- [`image\gpu\glPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L23572)

  **Форма вызова [`glPixelMapfv`](../../docs/core_catalog/bindings/image.lm2#L23572):**

  ```lm2
  image\gpu\sdl\glPixelMapfv(input_map input_mapsize input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1238) · [glPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelMap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bcb0527f88e3bab6).

- [`image\gpu\glPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L23622)

  **Форма вызова [`glPixelMapuiv`](../../docs/core_catalog/bindings/image.lm2#L23622):**

  ```lm2
  image\gpu\sdl\glPixelMapuiv(input_map input_mapsize input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1240) · [glPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelMap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c38cc7f025dd3a6).

- [`image\gpu\glPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L23667)

  **Форма вызова [`glPixelMapusv`](../../docs/core_catalog/bindings/image.lm2#L23667):**

  ```lm2
  image\gpu\sdl\glPixelMapusv(input_map input_mapsize input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1242) · [glPixelMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelMap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b54218d1b1750353).

- [`image\gpu\glPixelMapx`](../../docs/core_catalog/bindings/image.lm2#L21858)

  **Форма вызова [`glPixelMapx`](../../docs/core_catalog/bindings/image.lm2#L21858):**

  ```lm2
  image\gpu\sdl\glPixelMapx(input_map input_size input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5599) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9a92b29c4c85b5f).

- [`image\gpu\glPixelTransferf`](../../docs/core_catalog/bindings/image.lm2#L19119)

  **Форма вызова [`glPixelTransferf`](../../docs/core_catalog/bindings/image.lm2#L19119):**

  ```lm2
  image\gpu\sdl\glPixelTransferf(input_pname input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1235) · [glPixelTransfer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelTransfer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_639f962e5343818d).

- [`image\gpu\glPixelTransferi`](../../docs/core_catalog/bindings/image.lm2#L19655)

  **Форма вызова [`glPixelTransferi`](../../docs/core_catalog/bindings/image.lm2#L19655):**

  ```lm2
  image\gpu\sdl\glPixelTransferi(input_pname input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1236) · [glPixelTransfer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPixelTransfer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f52509aa5460466).

- [`image\gpu\glPixelTransferxOES`](../../docs/core_catalog/bindings/image.lm2#L18889)

  **Форма вызова [`glPixelTransferxOES`](../../docs/core_catalog/bindings/image.lm2#L18889):**

  ```lm2
  image\gpu\sdl\glPixelTransferxOES(input_pname input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5601)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc212fed5b1b98ac).

<a id="family-image-processing-combine"></a>
### Комбинирование и частота shading

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `stage`, `portion`, `variable`, `input`, `mapping`, `componentUsage` | Этап register-combiner, RGB/alpha-часть, входная переменная, источник и способ преобразования его компонентов. |
| `abOutput`, `cdOutput`, `sumOutput`, `abDotProduct`, `cdDotProduct`, `muxSum`, `scale`, `bias` | Регистры результатов AB/CD/суммы, включение скалярного произведения/выбора и масштаб/смещение результата. |
| `rate`, `rates`, `shadingRates`, `combinerOp0`, `combinerOp1` | Частота shading и операции её сочетания с другими источниками частоты. |
| `texture`, `target`, `attachment`, `baseLayer`, `numLayers`, `texelWidth`, `texelHeight` | Текстура частоты shading, её подключение/слои и размер экранной области, обслуживаемой одним текселем. |
| `first`, `count`, `maxCount`, `index`, `entry`, `viewport`, `samples`, `locations`, `location`, `order` | Диапазон записей таблицы частот/положений, viewport, число отсчётов и порядок их обработки. |
| `pname`, `param`, `params`, `synchronize` | Выбранный параметр и значение либо запрос синхронизации изменения частоты shading. |

- [`image\gpu\glBindShadingRateImageNV`](../../docs/core_catalog/bindings/image.lm2#L9498)

  **Форма вызова [`glBindShadingRateImageNV`](../../docs/core_catalog/bindings/image.lm2#L9498):**

  ```lm2
  image\gpu\sdl\glBindShadingRateImageNV(input_texture)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11468) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b982f68bbef9f9a7).

- [`image\gpu\glCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L5298)

  **Форма вызова [`glCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L5298):**

  ```lm2
  image\gpu\sdl\glCombinerInputNV(input_stage input_portion input_variable input_input input_mapping input_componentUsage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11284)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_62d183c7a2e39294).

- [`image\gpu\glCombinerOutputNV`](../../docs/core_catalog/bindings/image.lm2#L13912)

  **Форма вызова [`glCombinerOutputNV`](../../docs/core_catalog/bindings/image.lm2#L13912):**

  ```lm2
  image\gpu\sdl\glCombinerOutputNV(input_stage input_portion input_abOutput input_cdOutput input_sumOutput input_scale input_bias input_abDotProduct input_cdDotProduct input_muxSum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11285)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1fd5cb6d9c29467).

- [`image\gpu\glCombinerParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L19021)

  **Форма вызова [`glCombinerParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L19021):**

  ```lm2
  image\gpu\sdl\glCombinerParameterfNV(input_pname input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11281)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64e9b6a94049f8ad).

- [`image\gpu\glCombinerParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L27010)

  **Форма вызова [`glCombinerParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L27010):**

  ```lm2
  image\gpu\sdl\glCombinerParameterfvNV(input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11280)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9643569bac36c28c).

- [`image\gpu\glCombinerParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L19554)

  **Форма вызова [`glCombinerParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L19554):**

  ```lm2
  image\gpu\sdl\glCombinerParameteriNV(input_pname input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11283)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_840088f3f84e6c0b).

- [`image\gpu\glCombinerParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L27258)

  **Форма вызова [`glCombinerParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L27258):**

  ```lm2
  image\gpu\sdl\glCombinerParameterivNV(input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b50d6fc8c9590903).

- [`image\gpu\glCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L18371)

  **Форма вызова [`glCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L18371):**

  ```lm2
  image\gpu\sdl\glCombinerStageParameterfvNV(input_stage input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11302)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1a858cfaa05ed5a).

- [`image\gpu\glFinalCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L5624)

  **Форма вызова [`glFinalCombinerInputNV`](../../docs/core_catalog/bindings/image.lm2#L5624):**

  ```lm2
  image\gpu\sdl\glFinalCombinerInputNV(input_variable input_input input_mapping input_componentUsage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11286)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be47580ac1a5841b).

- [`image\gpu\glFramebufferShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L16975)

  **Форма вызова [`glFramebufferShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L16975):**

  ```lm2
  image\gpu\sdl\glFramebufferShadingRateEXT(input_target input_attachment input_texture input_baseLayer input_numLayers input_texelWidth input_texelHeight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1458) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af708810269fcf8b).

- [`image\gpu\glGetCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L13950)

  **Форма вызова [`glGetCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L13950):**

  ```lm2
  image\gpu\sdl\glGetCombinerInputParameterfvNV(input_stage input_portion input_variable input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11287)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_65527b1e15a0f5f2).

- [`image\gpu\glGetCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L13968)

  **Форма вызова [`glGetCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L13968):**

  ```lm2
  image\gpu\sdl\glGetCombinerInputParameterivNV(input_stage input_portion input_variable input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11288)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71fdaccbf436811b).

- [`image\gpu\glGetCombinerOutputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L14535)

  **Форма вызова [`glGetCombinerOutputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L14535):**

  ```lm2
  image\gpu\sdl\glGetCombinerOutputParameterfvNV(input_stage input_portion input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11289)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_477800a4ae851fe7).

- [`image\gpu\glGetCombinerOutputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L14589)

  **Форма вызова [`glGetCombinerOutputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L14589):**

  ```lm2
  image\gpu\sdl\glGetCombinerOutputParameterivNV(input_stage input_portion input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5fe6c3136cc2555).

- [`image\gpu\glGetCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17458)

  **Форма вызова [`glGetCombinerStageParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17458):**

  ```lm2
  image\gpu\sdl\glGetCombinerStageParameterfvNV(input_stage input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05416912b76b5760).

- [`image\gpu\glGetFinalCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17656)

  **Форма вызова [`glGetFinalCombinerInputParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17656):**

  ```lm2
  image\gpu\sdl\glGetFinalCombinerInputParameterfvNV(input_variable input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a7fb044682ef5b3).

- [`image\gpu\glGetFinalCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L18081)

  **Форма вызова [`glGetFinalCombinerInputParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L18081):**

  ```lm2
  image\gpu\sdl\glGetFinalCombinerInputParameterivNV(input_variable input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61feee5aa2ba2947).

- [`image\gpu\glGetFragmentShadingRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L30511)

  **Форма вызова [`glGetFragmentShadingRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L30511):**

  ```lm2
  image\gpu\sdl\glGetFragmentShadingRatesEXT(input_samples input_maxCount input_count input_shadingRates)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1455)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9894eda024408d28).

- [`image\gpu\glGetShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L44310)

  **Форма вызова [`glGetShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L44310):**

  ```lm2
  image\gpu\sdl\glGetShadingRateImagePaletteNV(input_viewport input_entry input_rate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11469)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_561bc821ce1409b0).

- [`image\gpu\glGetShadingRateSampleLocationivNV`](../../docs/core_catalog/bindings/image.lm2#L25576)

  **Форма вызова [`glGetShadingRateSampleLocationivNV`](../../docs/core_catalog/bindings/image.lm2#L25576):**

  ```lm2
  image\gpu\sdl\glGetShadingRateSampleLocationivNV(input_rate input_samples input_index input_location)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11470)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26255f9ccbabb0ff).

- [`image\gpu\glShadingRateCombinerOpsEXT`](../../docs/core_catalog/bindings/image.lm2#L4729)

  **Форма вызова [`glShadingRateCombinerOpsEXT`](../../docs/core_catalog/bindings/image.lm2#L4729):**

  ```lm2
  image\gpu\sdl\glShadingRateCombinerOpsEXT(input_combinerOp0 input_combinerOp1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1457)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6a149192578203b6).

- [`image\gpu\glShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L5195)

  **Форма вызова [`glShadingRateEXT`](../../docs/core_catalog/bindings/image.lm2#L5195):**

  ```lm2
  image\gpu\sdl\glShadingRateEXT(input_rate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1456)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bccf0425a7f1d97).

- [`image\gpu\glShadingRateImageBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L3873)

  **Форма вызова [`glShadingRateImageBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L3873):**

  ```lm2
  image\gpu\sdl\glShadingRateImageBarrierNV(input_synchronize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11471)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eb19b50f5ad21e88).

- [`image\gpu\glShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L43838)

  **Форма вызова [`glShadingRateImagePaletteNV`](../../docs/core_catalog/bindings/image.lm2#L43838):**

  ```lm2
  image\gpu\sdl\glShadingRateImagePaletteNV(input_viewport input_first input_count input_rates)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11472)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c018dd4d1ecd9026).

- [`image\gpu\glShadingRateQCOM`](../../docs/core_catalog/bindings/image.lm2#L5200)

  **Форма вызова [`glShadingRateQCOM`](../../docs/core_catalog/bindings/image.lm2#L5200):**

  ```lm2
  image\gpu\sdl\glShadingRateQCOM(input_rate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3949)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7b24c7880724e3f2).

- [`image\gpu\glShadingRateSampleOrderCustomNV`](../../docs/core_catalog/bindings/image.lm2#L26045)

  **Форма вызова [`glShadingRateSampleOrderCustomNV`](../../docs/core_catalog/bindings/image.lm2#L26045):**

  ```lm2
  image\gpu\sdl\glShadingRateSampleOrderCustomNV(input_rate input_samples input_locations)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11474)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0e87cb3adc043e94).

- [`image\gpu\glShadingRateSampleOrderNV`](../../docs/core_catalog/bindings/image.lm2#L5111)

  **Форма вызова [`glShadingRateSampleOrderNV`](../../docs/core_catalog/bindings/image.lm2#L5111):**

  ```lm2
  image\gpu\sdl\glShadingRateSampleOrderNV(input_order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11473)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_671f932b99c3ebd6).

<a id="family-image-processing-transfer"></a>
### Размещение, чтение и копирование пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `format`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `pname`, `param` | Правило pixel-store, например выравнивание строк, и его значение. |
| `x`, `y`, `width`, `height` | Область исходного framebuffer. |
| `pixels`, `data`, `pointer`, `bufSize`, `length` | Пиксельная память или адрес буфера и доступный размер в байтах. Read заполняет назначение; PixelDataRange описывает диапазон клиентской памяти. |

- [`image\gpu\glCopyPixels`](../../docs/core_catalog/bindings/image.lm2#L28820)

  **Форма вызова [`glCopyPixels`](../../docs/core_catalog/bindings/image.lm2#L28820):**

  ```lm2
  image\gpu\sdl\glCopyPixels(input_x input_y input_width input_height input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1263) · [glCopyPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyPixels.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ddd7d7463f7e591e).

- [`image\gpu\glPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L23349)

  **Форма вызова [`glPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L23349):**

  ```lm2
  image\gpu\sdl\glPixelDataRangeNV(input_target input_length input_pointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11129)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_993043cf9982003b).

- [`image\gpu\glPixelStoref`](../../docs/core_catalog/bindings/image.lm2#L19110)

  **Форма вызова [`glPixelStoref`](../../docs/core_catalog/bindings/image.lm2#L19110):**

  ```lm2
  image\gpu\sdl\glPixelStoref(input_pname input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1232) · [glPixelStore.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPixelStore.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9876334cf0c2d219).

- [`image\gpu\glPixelStorei`](../../docs/core_catalog/bindings/image.lm2#L19646)

  **Форма вызова [`glPixelStorei`](../../docs/core_catalog/bindings/image.lm2#L19646):**

  ```lm2
  image\gpu\sdl\glPixelStorei(input_pname input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1233) · [glPixelStore.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPixelStore.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c8c9a7d05d8bd2d).

- [`image\gpu\glPixelStorex`](../../docs/core_catalog/bindings/image.lm2#L18883)

  **Форма вызова [`glPixelStorex`](../../docs/core_catalog/bindings/image.lm2#L18883):**

  ```lm2
  image\gpu\sdl\glPixelStorex(input_pname input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5600) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41b219d463ccaf39).

- [`image\gpu\glReadPixels`](../../docs/core_catalog/bindings/image.lm2#L28973)

  **Форма вызова [`glReadPixels`](../../docs/core_catalog/bindings/image.lm2#L28973):**

  ```lm2
  image\gpu\sdl\glReadPixels(input_x input_y input_width input_height input_format input_type input_pixels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1254) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86d327e64961b097).

- [`image\gpu\glReadnPixels`](../../docs/core_catalog/bindings/image.lm2#L28856)

  **Форма вызова [`glReadnPixels`](../../docs/core_catalog/bindings/image.lm2#L28856):**

  ```lm2
  image\gpu\sdl\glReadnPixels(input_x input_y input_width input_height input_format input_type input_bufSize input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3125) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6875f23c624c554a).

- [`image\gpu\glReadnPixelsARB`](../../docs/core_catalog/bindings/image.lm2#L28880)

  **Форма вызова [`glReadnPixelsARB`](../../docs/core_catalog/bindings/image.lm2#L28880):**

  ```lm2
  image\gpu\sdl\glReadnPixelsARB(input_x input_y input_width input_height input_format input_type input_bufSize input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4261) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_abd22a11d5ddb20d).

- [`image\gpu\glReadnPixelsEXT`](../../docs/core_catalog/bindings/image.lm2#L28915)

  **Форма вызова [`glReadnPixelsEXT`](../../docs/core_catalog/bindings/image.lm2#L28915):**

  ```lm2
  image\gpu\sdl\glReadnPixelsEXT(input_x input_y input_width input_height input_format input_type input_bufSize input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1777) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_66af7b5d8741ccd1).

- [`image\gpu\glReadnPixelsKHR`](../../docs/core_catalog/bindings/image.lm2#L28939)

  **Форма вызова [`glReadnPixelsKHR`](../../docs/core_catalog/bindings/image.lm2#L28939):**

  ```lm2
  image\gpu\sdl\glReadnPixelsKHR(input_x input_y input_width input_height input_format input_type input_bufSize input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L174) · [glReadPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadPixels.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_496d7d311e921bb8).

<a id="family-image-processing-transform"></a>
### Преобразования и масштаб пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `pname`, `param`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `factor`, `xfactor`, `yfactor` | Коэффициент передачи компонента либо независимый масштаб пикселей по двум осям. |

- [`image\gpu\glFrameZoomSGIX`](../../docs/core_catalog/bindings/image.lm2#L7211)

  **Форма вызова [`glFrameZoomSGIX`](../../docs/core_catalog/bindings/image.lm2#L7211):**

  ```lm2
  image\gpu\sdl\glFrameZoomSGIX(input_factor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12732)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0dd99b4e16c8c64a).

- [`image\gpu\glGetPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17538)

  **Форма вызова [`glGetPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17538):**

  ```lm2
  image\gpu\sdl\glGetPixelTransformParameterfvEXT(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8253)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55daccdc90d9ab30).

- [`image\gpu\glGetPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17853)

  **Форма вызова [`glGetPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17853):**

  ```lm2
  image\gpu\sdl\glGetPixelTransformParameterivEXT(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8252)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e89b2421ef0e9eaa).

- [`image\gpu\glPixelTransformParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L15066)

  **Форма вызова [`glPixelTransformParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L15066):**

  ```lm2
  image\gpu\sdl\glPixelTransformParameterfEXT(input_target input_pname input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8249)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_25a7fe56e5a9e1a7).

- [`image\gpu\glPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L18420)

  **Форма вызова [`glPixelTransformParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L18420):**

  ```lm2
  image\gpu\sdl\glPixelTransformParameterfvEXT(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8251)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76a84020b9e8c75f).

- [`image\gpu\glPixelTransformParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L15251)

  **Форма вызова [`glPixelTransformParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L15251):**

  ```lm2
  image\gpu\sdl\glPixelTransformParameteriEXT(input_target input_pname input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8248)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c5afae256bc4a8c).

- [`image\gpu\glPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L18598)

  **Форма вызова [`glPixelTransformParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L18598):**

  ```lm2
  image\gpu\sdl\glPixelTransformParameterivEXT(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8250)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b37831c45480ef1).

- [`image\gpu\glPixelZoom`](../../docs/core_catalog/bindings/image.lm2#L6758)

  Растровые function

  **Форма вызова [`glPixelZoom`](../../docs/core_catalog/bindings/image.lm2#L6758):**

  ```lm2
  image\gpu\sdl\glPixelZoom(input_xfactor input_yfactor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1226) · [SDL_opengl.h:1230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1230)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7f39706bcc5ff65).

- [`image\gpu\glPixelZoomxOES`](../../docs/core_catalog/bindings/image.lm2#L5926)

  **Форма вызова [`glPixelZoomxOES`](../../docs/core_catalog/bindings/image.lm2#L5926):**

  ```lm2
  image\gpu\sdl\glPixelZoomxOES(input_xfactor input_yfactor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5602)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ebfab6832e113a1).

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
