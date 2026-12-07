# Координаты и преобразования

Координаты и преобразования — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L50695) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2277) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-transforms"></a>
## Координаты и преобразования

Преобразования меняют систему координат; viewport задаёт область вывода, scissor ограничивает запись прямоугольником. Матрицу, размер области и единицы координат выбирайте согласованно.

Значения для viewport 800 × 600 и вложенной области scissor. Эти структуры содержат параметры, которые затем получает графический метод.

```lmx
Viewport:
    int: x 0
    int: y 0
    int: width 800
    int: height 600

Scissor:
    int: x 100
    int: y 50
    int: width 200
    int: height 150
```

<a id="family-transforms-viewport"></a>
### Viewport и scissor

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `width`, `height`, `w`, `h`, `left`, `bottom`, `v`, `viewport`, `scissor` | Начало и размеры viewport/scissor, отдельно или в структуре/массиве. Они задаются в координатах цели рисования. |
| `first`, `count`, `index`, `gpu` | Первый viewport, число последовательных областей, индекс одной области или GPU. |
| `render_pass`, `cb`, `origin_top_left` | Графический проход/командный буфер и выбор начала координат в левом верхнем углу. |
| `xcoeff`, `ycoeff` | Коэффициенты коррекции viewport по двум осям. |

- [`image\gpu\SetGPUScissor`](../../docs/core_catalog/bindings/image.lm2#L42680)

  Устанавливает текущее состояние ножниц в командном buffer.

  **Форма вызова [`SDL_SetGPUScissor`](../../docs/core_catalog/bindings/image.lm2#L42680):**

  ```lm2
  image\gpu\sdl\SetGPUScissor(input_render_pass input_scissor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_gpu.h:3316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3316) · [SDL_gpu.h:3324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3324)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_351edea5ef675107).

- [`image\gpu\SetGPUViewport`](../../docs/core_catalog/bindings/image.lm2#L42654)

  Устанавливает текущее состояние viewport в command buffer.

  **Форма вызова [`SDL_SetGPUViewport`](../../docs/core_catalog/bindings/image.lm2#L42654):**

  ```lm2
  image\gpu\sdl\SetGPUViewport(input_render_pass input_viewport)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_gpu.h:3304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3304) · [SDL_gpu.h:3312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3312)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_990fc23d2f0fa137).

- [`image\gpu\glMulticastScissorArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L39391)

  **Форма вызова [`glMulticastScissorArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L39391):**

  ```lm2
  image\gpu\sdl\glMulticastScissorArrayvNVX(input_gpu input_first input_count input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9816)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be8af08240e28906).

- [`image\gpu\glMulticastViewportArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L39375)

  **Форма вызова [`glMulticastViewportArrayvNVX`](../../docs/core_catalog/bindings/image.lm2#L39375):**

  ```lm2
  image\gpu\sdl\glMulticastViewportArrayvNVX(input_gpu input_first input_count input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9814)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f6cc2075399c7de).

- [`image\gpu\glMulticastViewportPositionWScaleNVX`](../../docs/core_catalog/bindings/image.lm2#L38898)

  **Форма вызова [`glMulticastViewportPositionWScaleNVX`](../../docs/core_catalog/bindings/image.lm2#L38898):**

  ```lm2
  image\gpu\sdl\glMulticastViewportPositionWScaleNVX(input_gpu input_index input_xcoeff input_ycoeff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9815)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_744ff04aff94a034).

- [`image\gpu\glScissor`](../../docs/core_catalog/bindings/image.lm2#L25353)

  **Форма вызова [`glScissor`](../../docs/core_catalog/bindings/image.lm2#L25353):**

  ```lm2
  image\gpu\sdl\glScissor(input_x input_y input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L825) · [glScissor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76b1bb012cfefc12).

- [`image\gpu\glScissorArrayv`](../../docs/core_catalog/bindings/image.lm2#L37449)

  **Форма вызова [`glScissorArrayv`](../../docs/core_catalog/bindings/image.lm2#L37449):**

  ```lm2
  image\gpu\sdl\glScissorArrayv(input_first input_count input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2311) · [glScissorArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_59ad89ba04c3e047).

- [`image\gpu\glScissorArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L37469)

  **Форма вызова [`glScissorArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L37469):**

  ```lm2
  image\gpu\sdl\glScissorArrayvNV(input_first input_count input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3739) · [glScissorArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09c69453404b3d1c).

- [`image\gpu\glScissorArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L37476)

  **Форма вызова [`glScissorArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L37476):**

  ```lm2
  image\gpu\sdl\glScissorArrayvOES(input_first input_count input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L779) · [glScissorArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d857a4fbd25c24fa).

- [`image\gpu\glScissorExclusiveArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L37456)

  **Форма вызова [`glScissorExclusiveArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L37456):**

  ```lm2
  image\gpu\sdl\glScissorExclusiveArrayvNV(input_first input_count input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11349)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_74e10a321ac06215).

- [`image\gpu\glScissorExclusiveNV`](../../docs/core_catalog/bindings/image.lm2#L25338)

  **Форма вызова [`glScissorExclusiveNV`](../../docs/core_catalog/bindings/image.lm2#L25338):**

  ```lm2
  image\gpu\sdl\glScissorExclusiveNV(input_x input_y input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11348)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4ae57719af57dbb).

- [`image\gpu\glScissorIndexed`](../../docs/core_catalog/bindings/image.lm2#L34911)

  **Форма вызова [`glScissorIndexed`](../../docs/core_catalog/bindings/image.lm2#L34911):**

  ```lm2
  image\gpu\sdl\glScissorIndexed(input_index input_left input_bottom input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2312) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09f0ae7c91b1d2b2).

- [`image\gpu\glScissorIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L34928)

  **Форма вызова [`glScissorIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L34928):**

  ```lm2
  image\gpu\sdl\glScissorIndexedNV(input_index input_left input_bottom input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3740) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a56ddfaf95a65b0a).

- [`image\gpu\glScissorIndexedOES`](../../docs/core_catalog/bindings/image.lm2#L34937)

  **Форма вызова [`glScissorIndexedOES`](../../docs/core_catalog/bindings/image.lm2#L34937):**

  ```lm2
  image\gpu\sdl\glScissorIndexedOES(input_index input_left input_bottom input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L780) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71aefafcdde57300).

- [`image\gpu\glScissorIndexedv`](../../docs/core_catalog/bindings/image.lm2#L40539)

  **Форма вызова [`glScissorIndexedv`](../../docs/core_catalog/bindings/image.lm2#L40539):**

  ```lm2
  image\gpu\sdl\glScissorIndexedv(input_index input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2313) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efef9609c2e2c68d).

- [`image\gpu\glScissorIndexedvNV`](../../docs/core_catalog/bindings/image.lm2#L40622)

  **Форма вызова [`glScissorIndexedvNV`](../../docs/core_catalog/bindings/image.lm2#L40622):**

  ```lm2
  image\gpu\sdl\glScissorIndexedvNV(input_index input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3741) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7e46c86e270cc1c).

- [`image\gpu\glScissorIndexedvOES`](../../docs/core_catalog/bindings/image.lm2#L40628)

  **Форма вызова [`glScissorIndexedvOES`](../../docs/core_catalog/bindings/image.lm2#L40628):**

  ```lm2
  image\gpu\sdl\glScissorIndexedvOES(input_index input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L781) · [glScissorIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissorIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8aad921febdd29a2).

- [`image\gpu\glViewport`](../../docs/core_catalog/bindings/image.lm2#L25361)

  **Форма вызова [`glViewport`](../../docs/core_catalog/bindings/image.lm2#L25361):**

  ```lm2
  image\gpu\sdl\glViewport(input_x input_y input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L915) · [glViewport.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewport.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea06f3e35a61e3f5).

- [`image\gpu\glViewportArrayv`](../../docs/core_catalog/bindings/image.lm2#L37319)

  **Форма вызова [`glViewportArrayv`](../../docs/core_catalog/bindings/image.lm2#L37319):**

  ```lm2
  image\gpu\sdl\glViewportArrayv(input_first input_count input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2308) · [glViewportArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32f4ea19a7d44d17).

- [`image\gpu\glViewportArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L37346)

  **Форма вызова [`glViewportArrayvNV`](../../docs/core_catalog/bindings/image.lm2#L37346):**

  ```lm2
  image\gpu\sdl\glViewportArrayvNV(input_first input_count input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3736) · [glViewportArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54646a04d2e1c014).

- [`image\gpu\glViewportArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L37353)

  **Форма вызова [`glViewportArrayvOES`](../../docs/core_catalog/bindings/image.lm2#L37353):**

  ```lm2
  image\gpu\sdl\glViewportArrayvOES(input_first input_count input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L776) · [glViewportArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportArray.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_85747f09a58eb85a).

- [`image\gpu\glViewportIndexedf`](../../docs/core_catalog/bindings/image.lm2#L33187)

  **Форма вызова [`glViewportIndexedf`](../../docs/core_catalog/bindings/image.lm2#L33187):**

  ```lm2
  image\gpu\sdl\glViewportIndexedf(input_index input_x input_y input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2309) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_306402e52fc437c1).

- [`image\gpu\glViewportIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L33204)

  **Форма вызова [`glViewportIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L33204):**

  ```lm2
  image\gpu\sdl\glViewportIndexedfNV(input_index input_x input_y input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3737) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c478ee3a85295a3).

- [`image\gpu\glViewportIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L33213)

  **Форма вызова [`glViewportIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L33213):**

  ```lm2
  image\gpu\sdl\glViewportIndexedfOES(input_index input_x input_y input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L777) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db7ac86be835a5f3).

- [`image\gpu\glViewportIndexedfv`](../../docs/core_catalog/bindings/image.lm2#L40439)

  **Форма вызова [`glViewportIndexedfv`](../../docs/core_catalog/bindings/image.lm2#L40439):**

  ```lm2
  image\gpu\sdl\glViewportIndexedfv(input_index input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2310) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86dcef32980d62e3).

- [`image\gpu\glViewportIndexedfvNV`](../../docs/core_catalog/bindings/image.lm2#L40450)

  **Форма вызова [`glViewportIndexedfvNV`](../../docs/core_catalog/bindings/image.lm2#L40450):**

  ```lm2
  image\gpu\sdl\glViewportIndexedfvNV(input_index input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3738) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73c3083a2e9ae903).

- [`image\gpu\glViewportIndexedfvOES`](../../docs/core_catalog/bindings/image.lm2#L40456)

  **Форма вызова [`glViewportIndexedfvOES`](../../docs/core_catalog/bindings/image.lm2#L40456):**

  ```lm2
  image\gpu\sdl\glViewportIndexedfvOES(input_index input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L778) · [glViewportIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0da1d044b089a2d4).

- [`image\gpu\glViewportPositionWScaleNV`](../../docs/core_catalog/bindings/image.lm2#L33109)

  **Форма вызова [`glViewportPositionWScaleNV`](../../docs/core_catalog/bindings/image.lm2#L33109):**

  ```lm2
  image\gpu\sdl\glViewportPositionWScaleNV(input_index input_xcoeff input_ycoeff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9993)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bbb46f0171d8c85e).

- [`image\gpu\scb_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L53182)

  записать команду apply-viewport (integer вариант)

  **Форма вызова [`scb_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L53182):**

  ```lm2
  image\gpu\sokol\scb_apply_viewport(input_cb input_x input_y input_width input_height input_origin_top_left)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_cmdbuf.h:417](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L417) · [sokol_cmdbuf.h:418](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5d0e3812176532b4).

- [`image\gpu\scb_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L53106)

  записать команду apply-viewport (вариант float)

  **Форма вызова [`scb_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L53106):**

  ```lm2
  image\gpu\sokol\scb_apply_viewportf(input_cb input_x input_y input_width input_height input_origin_top_left)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_cmdbuf.h:419](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L419) · [sokol_cmdbuf.h:420](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8f6b065fa88c7568).

- [`image\gpu\sg_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L53836)

  **Форма вызова [`sg_apply_viewport`](../../docs/core_catalog/bindings/image.lm2#L53836):**

  ```lm2
  image\gpu\sokol\sg_apply_viewport(input_x input_y input_width input_height input_origin_top_left)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6312](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6312)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fbde6b549d6a895c).

- [`image\gpu\sg_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L53618)

  **Форма вызова [`sg_apply_viewportf`](../../docs/core_catalog/bindings/image.lm2#L53618):**

  ```lm2
  image\gpu\sokol\sg_apply_viewportf(input_x input_y input_width input_height input_origin_top_left)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6313](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6313)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b8ac36f1eb9b01b3).

- [`image\gpu\sgl_viewport`](../../docs/core_catalog/bindings/image.lm2#L53811)

  **Форма вызова [`sgl_viewport`](../../docs/core_catalog/bindings/image.lm2#L53811):**

  ```lm2
  image\gpu\sokol\sgl_viewport(input_x input_y input_w input_h input_origin_top_left)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:863](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L863)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6d7c8c06e2cf9134).

- [`image\gpu\sgl_viewportf`](../../docs/core_catalog/bindings/image.lm2#L53593)

  **Форма вызова [`sgl_viewportf`](../../docs/core_catalog/bindings/image.lm2#L53593):**

  ```lm2
  image\gpu\sokol\sgl_viewportf(input_x input_y input_w input_h input_origin_top_left)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:864](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L864)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ca2b1b2fbbae3085).

<a id="family-transforms-matrix"></a>
### Матрицы и стек преобразований

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `m`, `matrix`, `transform` | Матрица преобразования; варианты Load заменяют текущую матрицу, Mult умножают её на переданную. |
| `mode`, `matrixMode`, `target`, `index`, `indices`, `size`, `address` | Выбор матричного стека/палитры, индекс или массив индексов и адрес матрицы для запроса. |
| `x`, `y`, `z`, `angle` | Перенос/масштаб по осям либо ось и угол поворота. В glRotate угол задаётся в градусах. |
| `left`, `right`, `bottom`, `top`, `zNear`, `zFar` | Границы проекционного объёма. |
| `pname`, `params`, `mantissa`, `exponent` | Выбранная матрица/свойство и выходные компоненты; запрос fixed-point матрицы возвращает мантиссы и показатели отдельно. |

- [`image\gpu\glCurrentPaletteMatrixARB`](../../docs/core_catalog/bindings/image.lm2#L5544)

  **Форма вызова [`glCurrentPaletteMatrixARB`](../../docs/core_catalog/bindings/image.lm2#L5544):**

  ```lm2
  image\gpu\sdl\glCurrentPaletteMatrixARB(input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3980)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4aaacbd352152e81).

- [`image\gpu\glGetTrackMatrixivNV`](../../docs/core_catalog/bindings/image.lm2#L21347)

  **Форма вызова [`glGetTrackMatrixivNV`](../../docs/core_catalog/bindings/image.lm2#L21347):**

  ```lm2
  image\gpu\sdl\glGetTrackMatrixivNV(input_target input_address input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12091)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cada34454d83f9f2).

- [`image\gpu\glLoadIdentity`](../../docs/core_catalog/bindings/image.lm2#L44356)

  **Форма вызова [`glLoadIdentity`](../../docs/core_catalog/bindings/image.lm2#L44356):**

  ```lm2
  image\gpu\sdl\glLoadIdentity()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L922)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cf2c5410693e72f6).

- [`image\gpu\glLoadMatrixd`](../../docs/core_catalog/bindings/image.lm2#L8144)

  **Форма вызова [`glLoadMatrixd`](../../docs/core_catalog/bindings/image.lm2#L8144):**

  ```lm2
  image\gpu\sdl\glLoadMatrixd(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L924) · [glLoadMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92791e268cf7d482).

- [`image\gpu\glLoadMatrixf`](../../docs/core_catalog/bindings/image.lm2#L8516)

  **Форма вызова [`glLoadMatrixf`](../../docs/core_catalog/bindings/image.lm2#L8516):**

  ```lm2
  image\gpu\sdl\glLoadMatrixf(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L925) · [glLoadMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a67a5ce60d961614).

- [`image\gpu\glLoadMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L8404)

  **Форма вызова [`glLoadMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L8404):**

  ```lm2
  image\gpu\sdl\glLoadMatrixxOES(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5543)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_df71ba893e9b1959).

- [`image\gpu\glLoadTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L8083)

  **Форма вызова [`glLoadTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L8083):**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixd(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2792) · [glLoadTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadTransposeMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_990ff1934328b521).

- [`image\gpu\glLoadTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L8130)

  **Форма вызова [`glLoadTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L8130):**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixdARB(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4899) · [glLoadTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadTransposeMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67fab33c3c73495e).

- [`image\gpu\glLoadTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L8440)

  **Форма вызова [`glLoadTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L8440):**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixf(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2794) · [glLoadTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadTransposeMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_020df8f2f183ce73).

- [`image\gpu\glLoadTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L8502)

  **Форма вызова [`glLoadTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L8502):**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixfARB(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4898) · [glLoadTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadTransposeMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_685fa3510c08c6d7).

- [`image\gpu\glLoadTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L8409)

  **Форма вызова [`glLoadTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L8409):**

  ```lm2
  image\gpu\sdl\glLoadTransposeMatrixxOES(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5584)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_322066f797d704d5).

- [`image\gpu\glMatrixFrustumEXT`](../../docs/core_catalog/bindings/image.lm2#L11792)

  **Форма вызова [`glMatrixFrustumEXT`](../../docs/core_catalog/bindings/image.lm2#L11792):**

  ```lm2
  image\gpu\sdl\glMatrixFrustumEXT(input_mode input_left input_right input_bottom input_top input_zNear input_zFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7366) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a93d994a2172bab8).

- [`image\gpu\glMatrixIndexubvARB`](../../docs/core_catalog/bindings/image.lm2#L26550)

  **Форма вызова [`glMatrixIndexubvARB`](../../docs/core_catalog/bindings/image.lm2#L26550):**

  ```lm2
  image\gpu\sdl\glMatrixIndexubvARB(input_size input_indices)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3981)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_01526a460b616017).

- [`image\gpu\glMatrixIndexuivARB`](../../docs/core_catalog/bindings/image.lm2#L26573)

  **Форма вызова [`glMatrixIndexuivARB`](../../docs/core_catalog/bindings/image.lm2#L26573):**

  ```lm2
  image\gpu\sdl\glMatrixIndexuivARB(input_size input_indices)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3983)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_932059093bb0b027).

- [`image\gpu\glMatrixIndexusvARB`](../../docs/core_catalog/bindings/image.lm2#L26596)

  **Форма вызова [`glMatrixIndexusvARB`](../../docs/core_catalog/bindings/image.lm2#L26596):**

  ```lm2
  image\gpu\sdl\glMatrixIndexusvARB(input_size input_indices)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3982)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_50fa55e57783c998).

- [`image\gpu\glMatrixLoad3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L23193)

  **Форма вызова [`glMatrixLoad3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L23193):**

  ```lm2
  image\gpu\sdl\glMatrixLoad3x2fNV(input_matrixMode input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11088)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78b6f6f7978eac17).

- [`image\gpu\glMatrixLoad3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L23199)

  **Форма вызова [`glMatrixLoad3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L23199):**

  ```lm2
  image\gpu\sdl\glMatrixLoad3x3fNV(input_matrixMode input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11089)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c6f7c2a39167ff95).

- [`image\gpu\glMatrixLoadIdentityEXT`](../../docs/core_catalog/bindings/image.lm2#L3465)

  **Форма вызова [`glMatrixLoadIdentityEXT`](../../docs/core_catalog/bindings/image.lm2#L3465):**

  ```lm2
  image\gpu\sdl\glMatrixLoadIdentityEXT(input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7359) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_669d30ebefd91f79).

- [`image\gpu\glMatrixLoadTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L23205)

  **Форма вызова [`glMatrixLoadTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L23205):**

  ```lm2
  image\gpu\sdl\glMatrixLoadTranspose3x3fNV(input_matrixMode input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11090)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd701296980d4978).

- [`image\gpu\glMatrixLoadTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L22995)

  **Форма вызова [`glMatrixLoadTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L22995):**

  ```lm2
  image\gpu\sdl\glMatrixLoadTransposedEXT(input_mode input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7454) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e1ec3fb2f8385c1).

- [`image\gpu\glMatrixLoadTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L23234)

  **Форма вызова [`glMatrixLoadTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L23234):**

  ```lm2
  image\gpu\sdl\glMatrixLoadTransposefEXT(input_mode input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7453) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e2f22b038094880b).

- [`image\gpu\glMatrixLoaddEXT`](../../docs/core_catalog/bindings/image.lm2#L23001)

  **Форма вызова [`glMatrixLoaddEXT`](../../docs/core_catalog/bindings/image.lm2#L23001):**

  ```lm2
  image\gpu\sdl\glMatrixLoaddEXT(input_mode input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7356) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09757bcd16b48d84).

- [`image\gpu\glMatrixLoadfEXT`](../../docs/core_catalog/bindings/image.lm2#L23240)

  **Форма вызова [`glMatrixLoadfEXT`](../../docs/core_catalog/bindings/image.lm2#L23240):**

  ```lm2
  image\gpu\sdl\glMatrixLoadfEXT(input_mode input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7355) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_157d9d7af896c94a).

- [`image\gpu\glMatrixMode`](../../docs/core_catalog/bindings/image.lm2#L3536)

  Трансформация

  **Форма вызова [`glMatrixMode`](../../docs/core_catalog/bindings/image.lm2#L3536):**

  ```lm2
  image\gpu\sdl\glMatrixMode(input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L901) · [SDL_opengl.h:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L905)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_507b59813c4fb107).

- [`image\gpu\glMatrixMult3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L23211)

  **Форма вызова [`glMatrixMult3x2fNV`](../../docs/core_catalog/bindings/image.lm2#L23211):**

  ```lm2
  image\gpu\sdl\glMatrixMult3x2fNV(input_matrixMode input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11091)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b86b99784b4e7f27).

- [`image\gpu\glMatrixMult3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L23217)

  **Форма вызова [`glMatrixMult3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L23217):**

  ```lm2
  image\gpu\sdl\glMatrixMult3x3fNV(input_matrixMode input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11092)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b30e3b9b759da3e).

- [`image\gpu\glMatrixMultTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L23223)

  **Форма вызова [`glMatrixMultTranspose3x3fNV`](../../docs/core_catalog/bindings/image.lm2#L23223):**

  ```lm2
  image\gpu\sdl\glMatrixMultTranspose3x3fNV(input_matrixMode input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11093)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f934e64ea2295729).

- [`image\gpu\glMatrixMultTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L23007)

  **Форма вызова [`glMatrixMultTransposedEXT`](../../docs/core_catalog/bindings/image.lm2#L23007):**

  ```lm2
  image\gpu\sdl\glMatrixMultTransposedEXT(input_mode input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7456) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1743660f19348c8).

- [`image\gpu\glMatrixMultTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L23246)

  **Форма вызова [`glMatrixMultTransposefEXT`](../../docs/core_catalog/bindings/image.lm2#L23246):**

  ```lm2
  image\gpu\sdl\glMatrixMultTransposefEXT(input_mode input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7455) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1af185071ad5ac20).

- [`image\gpu\glMatrixMultdEXT`](../../docs/core_catalog/bindings/image.lm2#L23013)

  **Форма вызова [`glMatrixMultdEXT`](../../docs/core_catalog/bindings/image.lm2#L23013):**

  ```lm2
  image\gpu\sdl\glMatrixMultdEXT(input_mode input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7358) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_173af8ad726e9e85).

- [`image\gpu\glMatrixMultfEXT`](../../docs/core_catalog/bindings/image.lm2#L23252)

  **Форма вызова [`glMatrixMultfEXT`](../../docs/core_catalog/bindings/image.lm2#L23252):**

  ```lm2
  image\gpu\sdl\glMatrixMultfEXT(input_mode input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7357) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5049ff2d685e65cc).

- [`image\gpu\glMatrixOrthoEXT`](../../docs/core_catalog/bindings/image.lm2#L11803)

  **Форма вызова [`glMatrixOrthoEXT`](../../docs/core_catalog/bindings/image.lm2#L11803):**

  ```lm2
  image\gpu\sdl\glMatrixOrthoEXT(input_mode input_left input_right input_bottom input_top input_zNear input_zFar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7367) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7586cd2476c0ba02).

- [`image\gpu\glMatrixPopEXT`](../../docs/core_catalog/bindings/image.lm2#L3470)

  **Форма вызова [`glMatrixPopEXT`](../../docs/core_catalog/bindings/image.lm2#L3470):**

  ```lm2
  image\gpu\sdl\glMatrixPopEXT(input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7368) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_654c1277979658b4).

- [`image\gpu\glMatrixPushEXT`](../../docs/core_catalog/bindings/image.lm2#L3475)

  **Форма вызова [`glMatrixPushEXT`](../../docs/core_catalog/bindings/image.lm2#L3475):**

  ```lm2
  image\gpu\sdl\glMatrixPushEXT(input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7369) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef3b38e471f53ed4).

- [`image\gpu\glMatrixRotatedEXT`](../../docs/core_catalog/bindings/image.lm2#L11727)

  **Форма вызова [`glMatrixRotatedEXT`](../../docs/core_catalog/bindings/image.lm2#L11727):**

  ```lm2
  image\gpu\sdl\glMatrixRotatedEXT(input_mode input_angle input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7361) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_450a6c12ccdac47f).

- [`image\gpu\glMatrixRotatefEXT`](../../docs/core_catalog/bindings/image.lm2#L16717)

  **Форма вызова [`glMatrixRotatefEXT`](../../docs/core_catalog/bindings/image.lm2#L16717):**

  ```lm2
  image\gpu\sdl\glMatrixRotatefEXT(input_mode input_angle input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7360) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa144613950d2b74).

- [`image\gpu\glMatrixScaledEXT`](../../docs/core_catalog/bindings/image.lm2#L11648)

  **Форма вызова [`glMatrixScaledEXT`](../../docs/core_catalog/bindings/image.lm2#L11648):**

  ```lm2
  image\gpu\sdl\glMatrixScaledEXT(input_mode input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7363) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c905a455e4054eb).

- [`image\gpu\glMatrixScalefEXT`](../../docs/core_catalog/bindings/image.lm2#L16638)

  **Форма вызова [`glMatrixScalefEXT`](../../docs/core_catalog/bindings/image.lm2#L16638):**

  ```lm2
  image\gpu\sdl\glMatrixScalefEXT(input_mode input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7362) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2b40cd1ad74f76b).

- [`image\gpu\glMatrixTranslatedEXT`](../../docs/core_catalog/bindings/image.lm2#L11656)

  **Форма вызова [`glMatrixTranslatedEXT`](../../docs/core_catalog/bindings/image.lm2#L11656):**

  ```lm2
  image\gpu\sdl\glMatrixTranslatedEXT(input_mode input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7365) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40518710624739d2).

- [`image\gpu\glMatrixTranslatefEXT`](../../docs/core_catalog/bindings/image.lm2#L16646)

  **Форма вызова [`glMatrixTranslatefEXT`](../../docs/core_catalog/bindings/image.lm2#L16646):**

  ```lm2
  image\gpu\sdl\glMatrixTranslatefEXT(input_mode input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7364) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7099ebf98e674113).

- [`image\gpu\glMultMatrixd`](../../docs/core_catalog/bindings/image.lm2#L8149)

  **Форма вызова [`glMultMatrixd`](../../docs/core_catalog/bindings/image.lm2#L8149):**

  ```lm2
  image\gpu\sdl\glMultMatrixd(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L927) · [glMultMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab110b82618623d8).

- [`image\gpu\glMultMatrixf`](../../docs/core_catalog/bindings/image.lm2#L8521)

  **Форма вызова [`glMultMatrixf`](../../docs/core_catalog/bindings/image.lm2#L8521):**

  ```lm2
  image\gpu\sdl\glMultMatrixf(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L928) · [glMultMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b220b16a5021bee4).

- [`image\gpu\glMultMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L8414)

  **Форма вызова [`glMultMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L8414):**

  ```lm2
  image\gpu\sdl\glMultMatrixxOES(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5546)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51bf0aecbb7b77fb).

- [`image\gpu\glMultTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L8088)

  **Форма вызова [`glMultTransposeMatrixd`](../../docs/core_catalog/bindings/image.lm2#L8088):**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixd(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2796) · [glMultTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultTransposeMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c59bf0e175e4e42).

- [`image\gpu\glMultTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L8135)

  **Форма вызова [`glMultTransposeMatrixdARB`](../../docs/core_catalog/bindings/image.lm2#L8135):**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixdARB(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4901) · [glMultTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultTransposeMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40bc02e251781a05).

- [`image\gpu\glMultTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L8445)

  **Форма вызова [`glMultTransposeMatrixf`](../../docs/core_catalog/bindings/image.lm2#L8445):**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixf(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:2798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2798) · [glMultTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultTransposeMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_21797f4b6f035bc8).

- [`image\gpu\glMultTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L8507)

  **Форма вызова [`glMultTransposeMatrixfARB`](../../docs/core_catalog/bindings/image.lm2#L8507):**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixfARB(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4900) · [glMultTransposeMatrix.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultTransposeMatrix.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9dcca8edbc01055a).

- [`image\gpu\glMultTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L8419)

  **Форма вызова [`glMultTransposeMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L8419):**

  ```lm2
  image\gpu\sdl\glMultTransposeMatrixxOES(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5589)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbf5c53d0e13982a).

- [`image\gpu\glPopMatrix`](../../docs/core_catalog/bindings/image.lm2#L44372)

  **Форма вызова [`glPopMatrix`](../../docs/core_catalog/bindings/image.lm2#L44372):**

  ```lm2
  image\gpu\sdl\glPopMatrix()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl.h:920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L920)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f2adb746e2a86885).

- [`image\gpu\glPushMatrix`](../../docs/core_catalog/bindings/image.lm2#L44382)

  **Форма вызова [`glPushMatrix`](../../docs/core_catalog/bindings/image.lm2#L44382):**

  ```lm2
  image\gpu\sdl\glPushMatrix()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L918)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c56b506bf5f4d16e).

- [`image\gpu\glTrackMatrixNV`](../../docs/core_catalog/bindings/image.lm2#L21212)

  **Форма вызова [`glTrackMatrixNV`](../../docs/core_catalog/bindings/image.lm2#L21212):**

  ```lm2
  image\gpu\sdl\glTrackMatrixNV(input_target input_address input_matrix input_transform)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12105)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f40730b0ef504cb).

- [`image\gpu\sgl_load_identity`](../../docs/core_catalog/bindings/image.lm2#L54692)

  **Форма вызова [`sgl_load_identity`](../../docs/core_catalog/bindings/image.lm2#L54692):**

  ```lm2
  image\gpu\sokol\sgl_load_identity()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:882](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L882)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e6ea5810975c532d).

- [`image\gpu\sgl_load_matrix`](../../docs/core_catalog/bindings/image.lm2#L50840)

  **Форма вызова [`sgl_load_matrix`](../../docs/core_catalog/bindings/image.lm2#L50840):**

  ```lm2
  image\gpu\sokol\sgl_load_matrix(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:883](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L883)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_114204db07b44085).

- [`image\gpu\sgl_load_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L50845)

  **Форма вызова [`sgl_load_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L50845):**

  ```lm2
  image\gpu\sokol\sgl_load_transpose_matrix(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:884](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L884)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_52ab74fe47b08481).

- [`image\gpu\sgl_matrix_mode_modelview`](../../docs/core_catalog/bindings/image.lm2#L54698)

  function матричного stack

  **Форма вызова [`sgl_matrix_mode_modelview`](../../docs/core_catalog/bindings/image.lm2#L54698):**

  ```lm2
  image\gpu\sokol\sgl_matrix_mode_modelview()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:878](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L878) · [sokol_gl.h:879](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L879)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f2c03cdfe2596e14).

- [`image\gpu\sgl_matrix_mode_projection`](../../docs/core_catalog/bindings/image.lm2#L54703)

  **Форма вызова [`sgl_matrix_mode_projection`](../../docs/core_catalog/bindings/image.lm2#L54703):**

  ```lm2
  image\gpu\sokol\sgl_matrix_mode_projection()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:880](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L880)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_80f250092446b22c).

- [`image\gpu\sgl_mult_matrix`](../../docs/core_catalog/bindings/image.lm2#L50850)

  **Форма вызова [`sgl_mult_matrix`](../../docs/core_catalog/bindings/image.lm2#L50850):**

  ```lm2
  image\gpu\sokol\sgl_mult_matrix(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:885](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L885)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1390ad21c9340cb8).

- [`image\gpu\sgl_mult_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L50855)

  **Форма вызова [`sgl_mult_transpose_matrix`](../../docs/core_catalog/bindings/image.lm2#L50855):**

  ```lm2
  image\gpu\sokol\sgl_mult_transpose_matrix(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:886](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L886)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e4783de7923e0a49).

- [`image\gpu\sgl_pop_matrix`](../../docs/core_catalog/bindings/image.lm2#L54713)

  **Форма вызова [`sgl_pop_matrix`](../../docs/core_catalog/bindings/image.lm2#L54713):**

  ```lm2
  image\gpu\sokol\sgl_pop_matrix()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:895](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L895)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ab7cd9c4a2056b1a).

- [`image\gpu\sgl_push_matrix`](../../docs/core_catalog/bindings/image.lm2#L54723)

  **Форма вызова [`sgl_push_matrix`](../../docs/core_catalog/bindings/image.lm2#L54723):**

  ```lm2
  image\gpu\sokol\sgl_push_matrix()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gl.h:894](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L894)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5107f3af15bbc6e2).

- [`image\gpu\glQueryMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L41599)

  **Форма вызова [`glQueryMatrixxOES`](../../docs/core_catalog/bindings/image.lm2#L41599):**

  ```lm2
  image\gpu\sdl\glQueryMatrixxOES(input_mantissa input_exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5635)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5b41173fa916076).

<a id="family-transforms-projection"></a>
### Проекция и преобразование координат

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `left`, `right`, `bottom`, `top`, `l`, `r`, `b`, `t` | Границы левой/правой, нижней/верхней плоскостей проекционного объёма. |
| `near_val`, `far_val`, `z_near`, `z_far`, `n`, `f` | Ближняя и дальняя плоскости отсечения. |
| `fov_y`, `aspect` | Вертикальный угол обзора и отношение ширины viewport к высоте. В sgl_perspective угол задаётся в радианах. |
| `angle`, `angle_rad`, `x`, `y`, `z` | Угол и ось поворота либо компоненты переноса/масштаба. angle_rad — радианы; glRotate принимает градусы. |

- [`image\gpu\glFrustum`](../../docs/core_catalog/bindings/image.lm2#L2886)

  **Форма вызова [`glFrustum`](../../docs/core_catalog/bindings/image.lm2#L2886):**

  ```lm2
  image\gpu\sdl\glFrustum(input_left input_right input_bottom input_top input_near_val input_far_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L911) · [glFrustum.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFrustum.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9347509ba1b2c7f0).

- [`image\gpu\glFrustumfOES`](../../docs/core_catalog/bindings/image.lm2#L4552)

  **Форма вызова [`glFrustumfOES`](../../docs/core_catalog/bindings/image.lm2#L4552):**

  ```lm2
  image\gpu\sdl\glFrustumfOES(input_l input_r input_b input_t input_n input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5657)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9556ab7f07f056f5).

- [`image\gpu\glFrustumxOES`](../../docs/core_catalog/bindings/image.lm2#L4117)

  **Форма вызова [`glFrustumxOES`](../../docs/core_catalog/bindings/image.lm2#L4117):**

  ```lm2
  image\gpu\sdl\glFrustumxOES(input_l input_r input_b input_t input_n input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5533)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be6fa2e16c517a55).

- [`image\gpu\glOrtho`](../../docs/core_catalog/bindings/image.lm2#L2896)

  **Форма вызова [`glOrtho`](../../docs/core_catalog/bindings/image.lm2#L2896):**

  ```lm2
  image\gpu\sdl\glOrtho(input_left input_right input_bottom input_top input_near_val input_far_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L907) · [glOrtho.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glOrtho.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7ae7f750ef3665c).

- [`image\gpu\glOrthofOES`](../../docs/core_catalog/bindings/image.lm2#L4562)

  **Форма вызова [`glOrthofOES`](../../docs/core_catalog/bindings/image.lm2#L4562):**

  ```lm2
  image\gpu\sdl\glOrthofOES(input_l input_r input_b input_t input_n input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5659)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_582d2da20de94d6d).

- [`image\gpu\glOrthoxOES`](../../docs/core_catalog/bindings/image.lm2#L4127)

  **Форма вызова [`glOrthoxOES`](../../docs/core_catalog/bindings/image.lm2#L4127):**

  ```lm2
  image\gpu\sdl\glOrthoxOES(input_l input_r input_b input_t input_n input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5549)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4fcbad0b99a280a6).

- [`image\gpu\glRotated`](../../docs/core_catalog/bindings/image.lm2#L2813)

  **Форма вызова [`glRotated`](../../docs/core_catalog/bindings/image.lm2#L2813):**

  ```lm2
  image\gpu\sdl\glRotated(input_angle input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L930) · [glRotate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRotate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_037d79f0f329f1e3).

- [`image\gpu\glRotatef`](../../docs/core_catalog/bindings/image.lm2#L4415)

  **Форма вызова [`glRotatef`](../../docs/core_catalog/bindings/image.lm2#L4415):**

  ```lm2
  image\gpu\sdl\glRotatef(input_angle input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L932) · [glRotate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRotate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_66b57e5494625f3a).

- [`image\gpu\glRotatexOES`](../../docs/core_catalog/bindings/image.lm2#L4069)

  **Форма вызова [`glRotatexOES`](../../docs/core_catalog/bindings/image.lm2#L4069):**

  ```lm2
  image\gpu\sdl\glRotatexOES(input_angle input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5553)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41abffb3c5d96898).

- [`image\gpu\glScaled`](../../docs/core_catalog/bindings/image.lm2#L3140)

  **Форма вызова [`glScaled`](../../docs/core_catalog/bindings/image.lm2#L3140):**

  ```lm2
  image\gpu\sdl\glScaled(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L935) · [glScale.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glScale.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91dcff622fea147c).

- [`image\gpu\glScalef`](../../docs/core_catalog/bindings/image.lm2#L5189)

  **Форма вызова [`glScalef`](../../docs/core_catalog/bindings/image.lm2#L5189):**

  ```lm2
  image\gpu\sdl\glScalef(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L936) · [glScale.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glScale.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d539f82c917a6273).

- [`image\gpu\glScalexOES`](../../docs/core_catalog/bindings/image.lm2#L4370)

  **Форма вызова [`glScalexOES`](../../docs/core_catalog/bindings/image.lm2#L4370):**

  ```lm2
  image\gpu\sdl\glScalexOES(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5554)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0bb30aaf0543ef61).

- [`image\gpu\glTranslated`](../../docs/core_catalog/bindings/image.lm2#L3147)

  **Форма вызова [`glTranslated`](../../docs/core_catalog/bindings/image.lm2#L3147):**

  ```lm2
  image\gpu\sdl\glTranslated(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L938) · [glTranslate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTranslate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed20c1ae7c563253).

- [`image\gpu\glTranslatef`](../../docs/core_catalog/bindings/image.lm2#L5196)

  **Форма вызова [`glTranslatef`](../../docs/core_catalog/bindings/image.lm2#L5196):**

  ```lm2
  image\gpu\sdl\glTranslatef(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L939) · [glTranslate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTranslate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37e42a9992b101c3).

- [`image\gpu\glTranslatexOES`](../../docs/core_catalog/bindings/image.lm2#L4377)

  **Форма вызова [`glTranslatexOES`](../../docs/core_catalog/bindings/image.lm2#L4377):**

  ```lm2
  image\gpu\sdl\glTranslatexOES(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5559)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57b028184627d62e).

- [`image\gpu\sgl_frustum`](../../docs/core_catalog/bindings/image.lm2#L52456)

  **Форма вызова [`sgl_frustum`](../../docs/core_catalog/bindings/image.lm2#L52456):**

  ```lm2
  image\gpu\sokol\sgl_frustum(input_l input_r input_b input_t input_n input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:890](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L890)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6e054836e5104b3c).

- [`image\gpu\sgl_ortho`](../../docs/core_catalog/bindings/image.lm2#L52466)

  **Форма вызова [`sgl_ortho`](../../docs/core_catalog/bindings/image.lm2#L52466):**

  ```lm2
  image\gpu\sokol\sgl_ortho(input_l input_r input_b input_t input_n input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:891](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L891)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_051856950e7a1a62).

- [`image\gpu\sgl_rotate`](../../docs/core_catalog/bindings/image.lm2#L52365)

  **Форма вызова [`sgl_rotate`](../../docs/core_catalog/bindings/image.lm2#L52365):**

  ```lm2
  image\gpu\sokol\sgl_rotate(input_angle_rad input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:887](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L887)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b373d66068341da0).

- [`image\gpu\sgl_scale`](../../docs/core_catalog/bindings/image.lm2#L52709)

  **Форма вызова [`sgl_scale`](../../docs/core_catalog/bindings/image.lm2#L52709):**

  ```lm2
  image\gpu\sokol\sgl_scale(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:888](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L888)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f57fcb274e8f8044).

- [`image\gpu\sgl_translate`](../../docs/core_catalog/bindings/image.lm2#L52716)

  **Форма вызова [`sgl_translate`](../../docs/core_catalog/bindings/image.lm2#L52716):**

  ```lm2
  image\gpu\sokol\sgl_translate(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:889](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L889)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_76b55558e06d95e2).

- [`image\gpu\sgl_perspective`](../../docs/core_catalog/bindings/image.lm2#L52438)

  **Форма вызова [`sgl_perspective`](../../docs/core_catalog/bindings/image.lm2#L52438):**

  ```lm2
  image\gpu\sokol\sgl_perspective(input_fov_y input_aspect input_z_near input_z_far)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:892](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L892)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c46cb4ddf352ce7a).

<a id="family-transforms-raster-position"></a>
### Положение растровых данных

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w`, `v`, `coords` | Растровая позиция отдельными компонентами или массивом. RasterPos преобразует координаты текущими матрицами; WindowPos задаёт оконные координаты непосредственно. |

- [`image\gpu\glRasterPos2d`](../../docs/core_catalog/bindings/image.lm2#L3087)

  **Форма вызова [`glRasterPos2d`](../../docs/core_catalog/bindings/image.lm2#L3087):**

  ```lm2
  image\gpu\sdl\glRasterPos2d(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1116) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57135c5021e73743).

- [`image\gpu\glRasterPos2dv`](../../docs/core_catalog/bindings/image.lm2#L8257)

  **Форма вызова [`glRasterPos2dv`](../../docs/core_catalog/bindings/image.lm2#L8257):**

  ```lm2
  image\gpu\sdl\glRasterPos2dv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1131) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db2d3fecf672ce7c).

- [`image\gpu\glRasterPos2f`](../../docs/core_catalog/bindings/image.lm2#L5136)

  **Форма вызова [`glRasterPos2f`](../../docs/core_catalog/bindings/image.lm2#L5136):**

  ```lm2
  image\gpu\sdl\glRasterPos2f(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1117) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0068f932eb6330e8).

- [`image\gpu\glRasterPos2fv`](../../docs/core_catalog/bindings/image.lm2#L8706)

  **Форма вызова [`glRasterPos2fv`](../../docs/core_catalog/bindings/image.lm2#L8706):**

  ```lm2
  image\gpu\sdl\glRasterPos2fv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1132) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c7854fc84cfef5b).

- [`image\gpu\glRasterPos2i`](../../docs/core_catalog/bindings/image.lm2#L5835)

  **Форма вызова [`glRasterPos2i`](../../docs/core_catalog/bindings/image.lm2#L5835):**

  ```lm2
  image\gpu\sdl\glRasterPos2i(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1118) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90ba56476e154b1e).

- [`image\gpu\glRasterPos2iv`](../../docs/core_catalog/bindings/image.lm2#L8942)

  **Форма вызова [`glRasterPos2iv`](../../docs/core_catalog/bindings/image.lm2#L8942):**

  ```lm2
  image\gpu\sdl\glRasterPos2iv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1133) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_66d5ad4f62d128c5).

- [`image\gpu\glRasterPos2s`](../../docs/core_catalog/bindings/image.lm2#L6144)

  **Форма вызова [`glRasterPos2s`](../../docs/core_catalog/bindings/image.lm2#L6144):**

  ```lm2
  image\gpu\sdl\glRasterPos2s(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1119) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_929eb8fc947c617a).

- [`image\gpu\glRasterPos2sv`](../../docs/core_catalog/bindings/image.lm2#L9091)

  **Форма вызова [`glRasterPos2sv`](../../docs/core_catalog/bindings/image.lm2#L9091):**

  ```lm2
  image\gpu\sdl\glRasterPos2sv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1134) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7142213d24d27030).

- [`image\gpu\glRasterPos2xOES`](../../docs/core_catalog/bindings/image.lm2#L4344)

  **Форма вызова [`glRasterPos2xOES`](../../docs/core_catalog/bindings/image.lm2#L4344):**

  ```lm2
  image\gpu\sdl\glRasterPos2xOES(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0efa136192d18fa1).

- [`image\gpu\glRasterPos2xvOES`](../../docs/core_catalog/bindings/image.lm2#L8350)

  **Форма вызова [`glRasterPos2xvOES`](../../docs/core_catalog/bindings/image.lm2#L8350):**

  ```lm2
  image\gpu\sdl\glRasterPos2xvOES(input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5605)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d40fa24979b19c88).

- [`image\gpu\glRasterPos3d`](../../docs/core_catalog/bindings/image.lm2#L3133)

  **Форма вызова [`glRasterPos3d`](../../docs/core_catalog/bindings/image.lm2#L3133):**

  ```lm2
  image\gpu\sdl\glRasterPos3d(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1121) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7f8cab4b09448bf).

- [`image\gpu\glRasterPos3dv`](../../docs/core_catalog/bindings/image.lm2#L8262)

  **Форма вызова [`glRasterPos3dv`](../../docs/core_catalog/bindings/image.lm2#L8262):**

  ```lm2
  image\gpu\sdl\glRasterPos3dv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1136) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_601984ca69d1b677).

- [`image\gpu\glRasterPos3f`](../../docs/core_catalog/bindings/image.lm2#L5182)

  **Форма вызова [`glRasterPos3f`](../../docs/core_catalog/bindings/image.lm2#L5182):**

  ```lm2
  image\gpu\sdl\glRasterPos3f(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1122) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fef497fc9e2f6483).

- [`image\gpu\glRasterPos3fv`](../../docs/core_catalog/bindings/image.lm2#L8711)

  **Форма вызова [`glRasterPos3fv`](../../docs/core_catalog/bindings/image.lm2#L8711):**

  ```lm2
  image\gpu\sdl\glRasterPos3fv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1137) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b26866dc3eb243ef).

- [`image\gpu\glRasterPos3i`](../../docs/core_catalog/bindings/image.lm2#L5881)

  **Форма вызова [`glRasterPos3i`](../../docs/core_catalog/bindings/image.lm2#L5881):**

  ```lm2
  image\gpu\sdl\glRasterPos3i(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1123) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11b741d489d00fe3).

- [`image\gpu\glRasterPos3iv`](../../docs/core_catalog/bindings/image.lm2#L8947)

  **Форма вызова [`glRasterPos3iv`](../../docs/core_catalog/bindings/image.lm2#L8947):**

  ```lm2
  image\gpu\sdl\glRasterPos3iv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1138) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_df92b39f5106b15a).

- [`image\gpu\glRasterPos3s`](../../docs/core_catalog/bindings/image.lm2#L6190)

  **Форма вызова [`glRasterPos3s`](../../docs/core_catalog/bindings/image.lm2#L6190):**

  ```lm2
  image\gpu\sdl\glRasterPos3s(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1124) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55811f7fde16d376).

- [`image\gpu\glRasterPos3sv`](../../docs/core_catalog/bindings/image.lm2#L9096)

  **Форма вызова [`glRasterPos3sv`](../../docs/core_catalog/bindings/image.lm2#L9096):**

  ```lm2
  image\gpu\sdl\glRasterPos3sv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1139) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2ee09ce7e3ce85d5).

- [`image\gpu\glRasterPos3xOES`](../../docs/core_catalog/bindings/image.lm2#L4363)

  **Форма вызова [`glRasterPos3xOES`](../../docs/core_catalog/bindings/image.lm2#L4363):**

  ```lm2
  image\gpu\sdl\glRasterPos3xOES(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5606)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5517e3b722dd1ee1).

- [`image\gpu\glRasterPos3xvOES`](../../docs/core_catalog/bindings/image.lm2#L8355)

  **Форма вызова [`glRasterPos3xvOES`](../../docs/core_catalog/bindings/image.lm2#L8355):**

  ```lm2
  image\gpu\sdl\glRasterPos3xvOES(input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5607)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f5b602ff09e0ab2b).

- [`image\gpu\glRasterPos4d`](../../docs/core_catalog/bindings/image.lm2#L3184)

  **Форма вызова [`glRasterPos4d`](../../docs/core_catalog/bindings/image.lm2#L3184):**

  ```lm2
  image\gpu\sdl\glRasterPos4d(input_x input_y input_z input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1126) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4ea488cfc1bc8d9).

- [`image\gpu\glRasterPos4dv`](../../docs/core_catalog/bindings/image.lm2#L8267)

  **Форма вызова [`glRasterPos4dv`](../../docs/core_catalog/bindings/image.lm2#L8267):**

  ```lm2
  image\gpu\sdl\glRasterPos4dv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1141) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_68ac8419540a2598).

- [`image\gpu\glRasterPos4f`](../../docs/core_catalog/bindings/image.lm2#L5233)

  **Форма вызова [`glRasterPos4f`](../../docs/core_catalog/bindings/image.lm2#L5233):**

  ```lm2
  image\gpu\sdl\glRasterPos4f(input_x input_y input_z input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1127) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_776996f869b3aa00).

- [`image\gpu\glRasterPos4fv`](../../docs/core_catalog/bindings/image.lm2#L8716)

  **Форма вызова [`glRasterPos4fv`](../../docs/core_catalog/bindings/image.lm2#L8716):**

  ```lm2
  image\gpu\sdl\glRasterPos4fv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1142) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d48c6d4b36423661).

- [`image\gpu\glRasterPos4i`](../../docs/core_catalog/bindings/image.lm2#L5918)

  **Форма вызова [`glRasterPos4i`](../../docs/core_catalog/bindings/image.lm2#L5918):**

  ```lm2
  image\gpu\sdl\glRasterPos4i(input_x input_y input_z input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1128) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b71febdf54a592f5).

- [`image\gpu\glRasterPos4iv`](../../docs/core_catalog/bindings/image.lm2#L8952)

  **Форма вызова [`glRasterPos4iv`](../../docs/core_catalog/bindings/image.lm2#L8952):**

  ```lm2
  image\gpu\sdl\glRasterPos4iv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1143) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_134675e96679f259).

- [`image\gpu\glRasterPos4s`](../../docs/core_catalog/bindings/image.lm2#L6227)

  **Форма вызова [`glRasterPos4s`](../../docs/core_catalog/bindings/image.lm2#L6227):**

  ```lm2
  image\gpu\sdl\glRasterPos4s(input_x input_y input_z input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1129) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4244e1895fde2cad).

- [`image\gpu\glRasterPos4sv`](../../docs/core_catalog/bindings/image.lm2#L9101)

  **Форма вызова [`glRasterPos4sv`](../../docs/core_catalog/bindings/image.lm2#L9101):**

  ```lm2
  image\gpu\sdl\glRasterPos4sv(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1144) · [glRasterPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRasterPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2eab46f86171edf0).

- [`image\gpu\glRasterPos4xOES`](../../docs/core_catalog/bindings/image.lm2#L4399)

  **Форма вызова [`glRasterPos4xOES`](../../docs/core_catalog/bindings/image.lm2#L4399):**

  ```lm2
  image\gpu\sdl\glRasterPos4xOES(input_x input_y input_z input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5608)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5cc8b78847603067).

- [`image\gpu\glRasterPos4xvOES`](../../docs/core_catalog/bindings/image.lm2#L8360)

  **Форма вызова [`glRasterPos4xvOES`](../../docs/core_catalog/bindings/image.lm2#L8360):**

  ```lm2
  image\gpu\sdl\glRasterPos4xvOES(input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5609)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aadf8e95f34db28c).

<a id="family-transforms-camera"></a>
### Камера, углы и вписывание области

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `eye_x`, `eye_y`, `eye_z`, `center_x`, `center_y`, `center_z`, `up_x`, `up_y`, `up_z` | Положение камеры, точка взгляда и вектор «вверх» для построения матрицы вида. |
| `deg`, `rad` | Угол для перевода градусов в радианы или обратно. |
| `width`, `height`, `desc` | Размеры исходной области и настройки вписывания в цель рисования. |

- [`image\gpu\sgl_deg`](../../docs/core_catalog/bindings/image.lm2#L52475)

  **Форма вызова [`sgl_deg`](../../docs/core_catalog/bindings/image.lm2#L52475):**

  ```lm2
  image\gpu\sokol\sgl_deg(input_rad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:835](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1b1e43f67d853d6d).

- [`image\gpu\sgl_lookat`](../../docs/core_catalog/bindings/image.lm2#L52424)

  **Форма вызова [`sgl_lookat`](../../docs/core_catalog/bindings/image.lm2#L52424):**

  ```lm2
  image\gpu\sokol\sgl_lookat(input_eye_x input_eye_y input_eye_z input_center_x input_center_y input_center_z input_up_x input_up_y input_up_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:893](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L893)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_60f40314cb1fe33a).

- [`image\gpu\sgl_rad`](../../docs/core_catalog/bindings/image.lm2#L52374)

  **Форма вызова [`sgl_rad`](../../docs/core_catalog/bindings/image.lm2#L52374):**

  ```lm2
  image\gpu\sokol\sgl_rad(input_deg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gl.h:834](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4faca2e3f5517be9).

- [`image\gpu\slbx_letterbox`](../../docs/core_catalog/bindings/image.lm2#L53785)

  вычислить viewport для содержимого с фиксированным соотношением сторон 'letterboxing' во фреймбуфере с переменным соотношением сторон

  **Форма вызова [`slbx_letterbox`](../../docs/core_catalog/bindings/image.lm2#L53785):**

  ```lm2
  image\gpu\sokol\slbx_letterbox(input_width input_height input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_letterbox.h:173](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_letterbox.h#L173) · [sokol_letterbox.h:174](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_letterbox.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ae8f8b92a0a336f2).

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
