# Вершины и атрибуты — 2

Вершины и атрибуты — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image.gpu`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-vertices"></a>
## Вершины и атрибуты

Атрибуты связывают данные вершины с входами шейдера. Для массива задаются число компонентов, тип, шаг между вершинами и смещение; индексный буфер позволяет использовать одну вершину в нескольких примитивах.

<a id="family-vertices-layout"></a>
### Массивы и раскладка атрибутов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `pointer`, `ptr`, `buffer`, `offset`, `relativeoffset`, `stride`, `ptrstride`, `type`, `size`, `fsize`, `normalized` | Массив атрибутов или буфер со смещением; size — число компонентов, type — их тип. offset/relativeoffset/stride измеряются в байтах. normalized включает нормализацию целочисленных компонентов при преобразовании в float. |
| `index`, `attribindex`, `bindingindex` | Индекс атрибута, номер привязки vertex-buffer и объект vertex array. |
| `divisor` | Число экземпляров, после которого выбирается следующий элемент атрибута. Ноль означает смену для каждой вершины. |
| `count` | Выбор vertex array или массив объектов и его количество; first — первая изменяемая привязка. |

- [`image.gpu\glVertexAttribArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L35674)

  **Форма вызова [`glVertexAttribArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L35674):**

  ```lm2
  image.gpu\sdl\glVertexAttribArrayObjectATI(input_index input_size input_type input_normalized input_stride input_buffer input_offset)
  ```

  Источник: [SDL_opengl_glext.h:6655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6655) · [LMX adapter: image.lm2:35658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35658) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3947323d77b8e082).

  <a id="reading-method-capi_3947323d77b8e082"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L8694)

  **Форма вызова [`glVertexAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L8694):**

  ```lm2
  image.gpu\sdl\glVertexAttribBinding(input_attribindex input_bindingindex)
  ```

  <a id="worked-capi_56dbded1bf5d4c6b"></a>
  **Пример на LMX · `glVertexAttribBinding`**

  Вызовем `glVertexAttribBinding` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\glVertexAttribBinding(attribindex bindingindex)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl_glext.h:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2800) · [LMX adapter: image.lm2:8687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8687) · [glVertexAttribBinding.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribBinding.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56dbded1bf5d4c6b).

  <a id="reading-method-capi_56dbded1bf5d4c6b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribDivisor`](../../docs/core_catalog/bindings/image.lm2#L9001)

  **Форма вызова [`glVertexAttribDivisor`](../../docs/core_catalog/bindings/image.lm2#L9001):**

  ```lm2
  image.gpu\sdl\glVertexAttribDivisor(input_index input_divisor)
  ```

  Источник: [SDL_opengl_glext.h:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1887) · [LMX adapter: image.lm2:8994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8994) · [glVertexAttribDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribDivisor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2ffc7a91b6f99a1e).

  <a id="reading-method-capi_2ffc7a91b6f99a1e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribDivisorANGLE`](../../docs/core_catalog/bindings/image.lm2#L9019)

  **Форма вызова [`glVertexAttribDivisorANGLE`](../../docs/core_catalog/bindings/image.lm2#L9019):**

  ```lm2
  image.gpu\sdl\glVertexAttribDivisorANGLE(input_index input_divisor)
  ```

  Источник: [SDL_opengles2_gl2ext.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-897) · [LMX adapter: image.lm2:9012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9012) · [glVertexAttribDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribDivisor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eaba5295f3d15f03).

  <a id="reading-method-capi_eaba5295f3d15f03"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribDivisorARB`](../../docs/core_catalog/bindings/image.lm2#L9008)

  **Форма вызова [`glVertexAttribDivisorARB`](../../docs/core_catalog/bindings/image.lm2#L9008):**

  ```lm2
  image.gpu\sdl\glVertexAttribDivisorARB(input_index input_divisor)
  ```

  Источник: [SDL_opengl_glext.h:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3918) · [LMX adapter: image.lm2:8994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8994) · [glVertexAttribDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribDivisor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8da64876872b0866).

  <a id="reading-method-capi_8da64876872b0866"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9026)

  **Форма вызова [`glVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L9026):**

  ```lm2
  image.gpu\sdl\glVertexAttribDivisorEXT(input_index input_divisor)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1516) · [LMX adapter: image.lm2:9012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9012) · [glVertexAttribDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribDivisor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_27c6977042dd5cc8).

  <a id="reading-method-capi_27c6977042dd5cc8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribDivisorNV`](../../docs/core_catalog/bindings/image.lm2#L9033)

  **Форма вызова [`glVertexAttribDivisorNV`](../../docs/core_catalog/bindings/image.lm2#L9033):**

  ```lm2
  image.gpu\sdl\glVertexAttribDivisorNV(input_index input_divisor)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3043) · [LMX adapter: image.lm2:9012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9012) · [glVertexAttribDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribDivisor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_deb23c45f7fc3cf8).

  <a id="reading-method-capi_deb23c45f7fc3cf8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L35745)

  **Форма вызова [`glVertexAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L35745):**

  ```lm2
  image.gpu\sdl\glVertexAttribFormat(input_attribindex input_size input_type input_normalized input_relativeoffset)
  ```

  Источник: [SDL_opengl_glext.h:2797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2797) · [LMX adapter: image.lm2:35729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35729) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e068a5db6f434e8a).

  <a id="reading-method-capi_e068a5db6f434e8a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribFormatNV`](../../docs/core_catalog/bindings/image.lm2#L35653)

  **Форма вызова [`glVertexAttribFormatNV`](../../docs/core_catalog/bindings/image.lm2#L35653):**

  ```lm2
  image.gpu\sdl\glVertexAttribFormatNV(input_index input_size input_type input_normalized input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11926) · [LMX adapter: image.lm2:35640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35640) · [gl.xml:28087](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28087)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d22683ec4b68988).

  <a id="reading-method-capi_1d22683ec4b68988"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L35965)

  **Форма вызова [`glVertexAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L35965):**

  ```lm2
  image.gpu\sdl\glVertexAttribIFormat(input_attribindex input_size input_type input_relativeoffset)
  ```

  Источник: [SDL_opengl_glext.h:2798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2798) · [LMX adapter: image.lm2:35953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35953) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_246aeeea150ca3b7).

  <a id="reading-method-capi_246aeeea150ca3b7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribIFormatNV`](../../docs/core_catalog/bindings/image.lm2#L35842)

  **Форма вызова [`glVertexAttribIFormatNV`](../../docs/core_catalog/bindings/image.lm2#L35842):**

  ```lm2
  image.gpu\sdl\glVertexAttribIFormatNV(input_index input_size input_type input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11927) · [LMX adapter: image.lm2:35831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35831) · [gl.xml:28362](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28362)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1dada8779111a6c7).

  <a id="reading-method-capi_1dada8779111a6c7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribIPointer`](../../docs/core_catalog/bindings/image.lm2#L35894)

  **Форма вызова [`glVertexAttribIPointer`](../../docs/core_catalog/bindings/image.lm2#L35894):**

  ```lm2
  image.gpu\sdl\glVertexAttribIPointer(input_index input_size input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1517) · [LMX adapter: image.lm2:35872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35872) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14a6f5ffded8e482).

  <a id="reading-method-capi_14a6f5ffded8e482"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribIPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L35912)

  **Форма вызова [`glVertexAttribIPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L35912):**

  ```lm2
  image.gpu\sdl\glVertexAttribIPointerEXT(input_index input_size input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:7936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7936) · [LMX adapter: image.lm2:35872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35872) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ade50c9cb38b7d2b).

  <a id="reading-method-capi_ade50c9cb38b7d2b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L35974)

  **Форма вызова [`glVertexAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L35974):**

  ```lm2
  image.gpu\sdl\glVertexAttribLFormat(input_attribindex input_size input_type input_relativeoffset)
  ```

  Источник: [SDL_opengl_glext.h:2799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2799) · [LMX adapter: image.lm2:35953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35953) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe6bbfbf939dd858).

  <a id="reading-method-capi_fe6bbfbf939dd858"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribLFormatNV`](../../docs/core_catalog/bindings/image.lm2#L35850)

  **Форма вызова [`glVertexAttribLFormatNV`](../../docs/core_catalog/bindings/image.lm2#L35850):**

  ```lm2
  image.gpu\sdl\glVertexAttribLFormatNV(input_index input_size input_type input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11873) · [LMX adapter: image.lm2:35831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35831) · [gl.xml:28595](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28595)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a9c11aa02738398c).

  <a id="reading-method-capi_a9c11aa02738398c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribLPointer`](../../docs/core_catalog/bindings/image.lm2#L35930)

  **Форма вызова [`glVertexAttribLPointer`](../../docs/core_catalog/bindings/image.lm2#L35930):**

  ```lm2
  image.gpu\sdl\glVertexAttribLPointer(input_index input_size input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2306) · [LMX adapter: image.lm2:35872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35872) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9cb69c436e37abce).

  <a id="reading-method-capi_9cb69c436e37abce"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribLPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L35948)

  **Форма вызова [`glVertexAttribLPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L35948):**

  ```lm2
  image.gpu\sdl\glVertexAttribLPointerEXT(input_index input_size input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9125) · [LMX adapter: image.lm2:35872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35872) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17101ae1c9ee18b5).

  <a id="reading-method-capi_17101ae1c9ee18b5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribPointer`](../../docs/core_catalog/bindings/image.lm2#L35704)

  **Форма вызова [`glVertexAttribPointer`](../../docs/core_catalog/bindings/image.lm2#L35704):**

  ```lm2
  image.gpu\sdl\glVertexAttribPointer(input_index input_size input_type input_normalized input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1132) · [LMX adapter: image.lm2:35679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35679) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f3d0ff18d9d5a082).

  <a id="reading-method-capi_f3d0ff18d9d5a082"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribPointerARB`](../../docs/core_catalog/bindings/image.lm2#L35724)

  **Форма вызова [`glVertexAttribPointerARB`](../../docs/core_catalog/bindings/image.lm2#L35724):**

  ```lm2
  image.gpu\sdl\glVertexAttribPointerARB(input_index input_size input_type input_normalized input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:5152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5152) · [LMX adapter: image.lm2:35679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35679) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8879ad53e50e0466).

  <a id="reading-method-capi_8879ad53e50e0466"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribPointerNV`](../../docs/core_catalog/bindings/image.lm2#L35868)

  **Форма вызова [`glVertexAttribPointerNV`](../../docs/core_catalog/bindings/image.lm2#L35868):**

  ```lm2
  image.gpu\sdl\glVertexAttribPointerNV(input_index input_fsize input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:12106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12106) · [LMX adapter: image.lm2:35855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35855) · [gl.xml:28700](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28700)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e4a9c12ed8bbbd63).

  <a id="reading-method-capi_e4a9c12ed8bbbd63"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L8714)

  **Форма вызова [`glVertexBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L8714):**

  ```lm2
  image.gpu\sdl\glVertexBindingDivisor(input_bindingindex input_divisor)
  ```

  Источник: [SDL_opengl_glext.h:2801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2801) · [LMX adapter: image.lm2:8708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8708) · [glVertexBindingDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexBindingDivisor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a2d78dc61be9d89).

  <a id="reading-method-capi_7a2d78dc61be9d89"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L26441)

  **Форма вызова [`glVertexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L26441):**

  ```lm2
  image.gpu\sdl\glVertexFormatNV(input_size input_type input_stride)
  ```

  Источник: [SDL_opengl_glext.h:11918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11918) · [LMX adapter: image.lm2:26411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26411) · [gl.xml:28847](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28847)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f35f433a5268a6e).

  <a id="reading-method-capi_8f35f433a5268a6e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexPointer`](../../docs/core_catalog/bindings/image.lm2#L26576)

  array vertex (1.1)

  **Форма вызова [`glVertexPointer`](../../docs/core_catalog/bindings/image.lm2#L26576):**

  ```lm2
  image.gpu\sdl\glVertexPointer(input_size input_type input_stride input_ptr)
  ```

  Источник: [SDL_opengl.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1159) · [LMX adapter: image.lm2:26537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26537) · [SDL_opengl.h:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1163) · [LMX adapter: image.lm2:26537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26537)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e23dd661311a57a).

  <a id="reading-method-capi_4e23dd661311a57a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26476)

  **Форма вызова [`glVertexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26476):**

  ```lm2
  image.gpu\sdl\glVertexPointerEXT(input_size input_type input_stride input_count input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9084) · [LMX adapter: image.lm2:26446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26446) · [gl.xml:28890](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28890)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae261bb4c9871f89).

  <a id="reading-method-capi_ae261bb4c9871f89"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26406)

  **Форма вызова [`glVertexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26406):**

  ```lm2
  image.gpu\sdl\glVertexPointerListIBM(input_size input_type input_stride input_pointer input_ptrstride)
  ```

  Источник: [SDL_opengl_glext.h:9527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9527) · [LMX adapter: image.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26366) · [gl.xml:28898](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28898)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b843ea00614b82b9).

  <a id="reading-method-capi_b843ea00614b82b9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L26604)

  **Форма вызова [`glVertexPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L26604):**

  ```lm2
  image.gpu\sdl\glVertexPointervINTEL(input_size input_type input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9606) · [LMX adapter: image.lm2:26581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26581) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_21bca1c4c66c280f).

  <a id="reading-method-capi_21bca1c4c66c280f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexWeightPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26524)

  **Форма вызова [`glVertexWeightPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26524):**

  ```lm2
  image.gpu\sdl\glVertexWeightPointerEXT(input_size input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:9351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9351) · [LMX adapter: image.lm2:26481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26481) · [gl.xml:29096](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29096)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_009e5757e341a17d).

  <a id="reading-method-capi_009e5757e341a17d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWeightPointerARB`](../../docs/core_catalog/bindings/image.lm2#L26532)

  **Форма вызова [`glWeightPointerARB`](../../docs/core_catalog/bindings/image.lm2#L26532):**

  ```lm2
  image.gpu\sdl\glWeightPointerARB(input_size input_type input_stride input_pointer)
  ```

  Источник: [SDL_opengl_glext.h:4988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4988) · [LMX adapter: image.lm2:26481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26481) · [gl.xml:29271](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29271)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8846260750c73c39).

  <a id="reading-method-capi_8846260750c73c39"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-vertices-integer"></a>
### Целочисленные атрибуты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс атрибута вершины. |
| `x`, `y`, `z`, `w`, `v` | Значение атрибута отдельными компонентами или массивом. Тип и число компонентов определяются именем метода. |

- [`image.gpu\glVertexAttribI1i`](../../docs/core_catalog/bindings/image.lm2#L35371)

  **Форма вызова [`glVertexAttribI1i`](../../docs/core_catalog/bindings/image.lm2#L35371):**

  ```lm2
  image.gpu\sdl\glVertexAttribI1i(input_index input_x)
  ```

  <a id="worked-capi_0c55ba6ea99ae6de"></a>
  **Пример на LMX · `glVertexAttribI1i`**

  Посчитаем вызовы `glVertexAttribI1i` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glVertexAttribI1i(index x)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1520) · [LMX adapter: image.lm2:35364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35364) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c55ba6ea99ae6de).

  <a id="reading-method-capi_0c55ba6ea99ae6de"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI1iEXT`](../../docs/core_catalog/bindings/image.lm2#L35377)

  **Форма вызова [`glVertexAttribI1iEXT`](../../docs/core_catalog/bindings/image.lm2#L35377):**

  ```lm2
  image.gpu\sdl\glVertexAttribI1iEXT(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:7916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7916) · [LMX adapter: image.lm2:35364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35364) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8bbfd7c6587ecda3).

  <a id="reading-method-capi_8bbfd7c6587ecda3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI1iv`](../../docs/core_catalog/bindings/image.lm2#L42533)

  **Форма вызова [`glVertexAttribI1iv`](../../docs/core_catalog/bindings/image.lm2#L42533):**

  ```lm2
  image.gpu\sdl\glVertexAttribI1iv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1528) · [LMX adapter: image.lm2:42490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42490) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7941406d04908924).

  <a id="reading-method-capi_7941406d04908924"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L42540)

  **Форма вызова [`glVertexAttribI1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L42540):**

  ```lm2
  image.gpu\sdl\glVertexAttribI1ivEXT(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:7924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7924) · [LMX adapter: image.lm2:42490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42490) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8801c9ae1243764c).

  <a id="reading-method-capi_8801c9ae1243764c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI1ui`](../../docs/core_catalog/bindings/image.lm2#L9077)

  **Форма вызова [`glVertexAttribI1ui`](../../docs/core_catalog/bindings/image.lm2#L9077):**

  ```lm2
  image.gpu\sdl\glVertexAttribI1ui(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1524) · [LMX adapter: image.lm2:9071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9071) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d11419e9ef3262be).

  <a id="reading-method-capi_d11419e9ef3262be"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9083)

  **Форма вызова [`glVertexAttribI1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9083):**

  ```lm2
  image.gpu\sdl\glVertexAttribI1uiEXT(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:7920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7920) · [LMX adapter: image.lm2:9071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9071) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c7da73c830c40099).

  <a id="reading-method-capi_c7da73c830c40099"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI1uiv`](../../docs/core_catalog/bindings/image.lm2#L42898)

  **Форма вызова [`glVertexAttribI1uiv`](../../docs/core_catalog/bindings/image.lm2#L42898):**

  ```lm2
  image.gpu\sdl\glVertexAttribI1uiv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1532) · [LMX adapter: image.lm2:42862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42862) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f3a53ac4031da20a).

  <a id="reading-method-capi_f3a53ac4031da20a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L42905)

  **Форма вызова [`glVertexAttribI1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L42905):**

  ```lm2
  image.gpu\sdl\glVertexAttribI1uivEXT(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:7928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7928) · [LMX adapter: image.lm2:42862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42862) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c58abea36d31c0d).

  <a id="reading-method-capi_4c58abea36d31c0d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI2i`](../../docs/core_catalog/bindings/image.lm2#L36125)

  **Форма вызова [`glVertexAttribI2i`](../../docs/core_catalog/bindings/image.lm2#L36125):**

  ```lm2
  image.gpu\sdl\glVertexAttribI2i(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1521) · [LMX adapter: image.lm2:36117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36117) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c6b1709259cf545).

  <a id="reading-method-capi_8c6b1709259cf545"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI2iEXT`](../../docs/core_catalog/bindings/image.lm2#L36132)

  **Форма вызова [`glVertexAttribI2iEXT`](../../docs/core_catalog/bindings/image.lm2#L36132):**

  ```lm2
  image.gpu\sdl\glVertexAttribI2iEXT(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:7917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7917) · [LMX adapter: image.lm2:36117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36117) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39502429856c7133).

  <a id="reading-method-capi_39502429856c7133"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI2iv`](../../docs/core_catalog/bindings/image.lm2#L42547)

  **Форма вызова [`glVertexAttribI2iv`](../../docs/core_catalog/bindings/image.lm2#L42547):**

  ```lm2
  image.gpu\sdl\glVertexAttribI2iv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1529) · [LMX adapter: image.lm2:42490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42490) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4d6489c38529a4a0).

  <a id="reading-method-capi_4d6489c38529a4a0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L42554)

  **Форма вызова [`glVertexAttribI2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L42554):**

  ```lm2
  image.gpu\sdl\glVertexAttribI2ivEXT(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:7925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7925) · [LMX adapter: image.lm2:42490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42490) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_925d432211a31724).

  <a id="reading-method-capi_925d432211a31724"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI2ui`](../../docs/core_catalog/bindings/image.lm2#L9094)

  **Форма вызова [`glVertexAttribI2ui`](../../docs/core_catalog/bindings/image.lm2#L9094):**

  ```lm2
  image.gpu\sdl\glVertexAttribI2ui(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1525) · [LMX adapter: image.lm2:9087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9087) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_173d7a21ccaa3c02).

  <a id="reading-method-capi_173d7a21ccaa3c02"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9101)

  **Форма вызова [`glVertexAttribI2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9101):**

  ```lm2
  image.gpu\sdl\glVertexAttribI2uiEXT(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:7921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7921) · [LMX adapter: image.lm2:9087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9087) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b2059909d8343558).

  <a id="reading-method-capi_b2059909d8343558"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI2uiv`](../../docs/core_catalog/bindings/image.lm2#L42912)

  **Форма вызова [`glVertexAttribI2uiv`](../../docs/core_catalog/bindings/image.lm2#L42912):**

  ```lm2
  image.gpu\sdl\glVertexAttribI2uiv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1533) · [LMX adapter: image.lm2:42862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42862) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6a394f89d73ae33c).

  <a id="reading-method-capi_6a394f89d73ae33c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L42919)

  **Форма вызова [`glVertexAttribI2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L42919):**

  ```lm2
  image.gpu\sdl\glVertexAttribI2uivEXT(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:7929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7929) · [LMX adapter: image.lm2:42862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42862) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_298752ca2c4af0c6).

  <a id="reading-method-capi_298752ca2c4af0c6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI3i`](../../docs/core_catalog/bindings/image.lm2#L36289)

  **Форма вызова [`glVertexAttribI3i`](../../docs/core_catalog/bindings/image.lm2#L36289):**

  ```lm2
  image.gpu\sdl\glVertexAttribI3i(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1522) · [LMX adapter: image.lm2:36280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36280) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea613c63e26fbf79).

  <a id="reading-method-capi_ea613c63e26fbf79"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI3iEXT`](../../docs/core_catalog/bindings/image.lm2#L36297)

  **Форма вызова [`glVertexAttribI3iEXT`](../../docs/core_catalog/bindings/image.lm2#L36297):**

  ```lm2
  image.gpu\sdl\glVertexAttribI3iEXT(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:7918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7918) · [LMX adapter: image.lm2:36280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36280) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38d83cd4e906df20).

  <a id="reading-method-capi_38d83cd4e906df20"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI3iv`](../../docs/core_catalog/bindings/image.lm2#L42561)

  **Форма вызова [`glVertexAttribI3iv`](../../docs/core_catalog/bindings/image.lm2#L42561):**

  ```lm2
  image.gpu\sdl\glVertexAttribI3iv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1530) · [LMX adapter: image.lm2:42490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42490) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_07cb6542af81975a).

  <a id="reading-method-capi_07cb6542af81975a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L42568)

  **Форма вызова [`glVertexAttribI3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L42568):**

  ```lm2
  image.gpu\sdl\glVertexAttribI3ivEXT(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:7926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7926) · [LMX adapter: image.lm2:42490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42490) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c263a6273b6e4e94).

  <a id="reading-method-capi_c263a6273b6e4e94"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI3ui`](../../docs/core_catalog/bindings/image.lm2#L9113)

  **Форма вызова [`glVertexAttribI3ui`](../../docs/core_catalog/bindings/image.lm2#L9113):**

  ```lm2
  image.gpu\sdl\glVertexAttribI3ui(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1526) · [LMX adapter: image.lm2:9105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9105) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73b435d3659cac45).

  <a id="reading-method-capi_73b435d3659cac45"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9121)

  **Форма вызова [`glVertexAttribI3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9121):**

  ```lm2
  image.gpu\sdl\glVertexAttribI3uiEXT(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:7922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7922) · [LMX adapter: image.lm2:9105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9105) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39678c4691acdbe4).

  <a id="reading-method-capi_39678c4691acdbe4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI3uiv`](../../docs/core_catalog/bindings/image.lm2#L42926)

  **Форма вызова [`glVertexAttribI3uiv`](../../docs/core_catalog/bindings/image.lm2#L42926):**

  ```lm2
  image.gpu\sdl\glVertexAttribI3uiv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1534) · [LMX adapter: image.lm2:42862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42862) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e78b86236cfbd0d8).

  <a id="reading-method-capi_e78b86236cfbd0d8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L42933)

  **Форма вызова [`glVertexAttribI3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L42933):**

  ```lm2
  image.gpu\sdl\glVertexAttribI3uivEXT(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:7930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7930) · [LMX adapter: image.lm2:42862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42862) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f4dbef9f756759c).

  <a id="reading-method-capi_6f4dbef9f756759c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI4bv`](../../docs/core_catalog/bindings/image.lm2#L42038)

  **Форма вызова [`glVertexAttribI4bv`](../../docs/core_catalog/bindings/image.lm2#L42038):**

  ```lm2
  image.gpu\sdl\glVertexAttribI4bv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1536) · [LMX adapter: image.lm2:42002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42002) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ef621777c1b2fb8).

  <a id="reading-method-capi_1ef621777c1b2fb8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI4bvEXT`](../../docs/core_catalog/bindings/image.lm2#L42045)

  **Форма вызова [`glVertexAttribI4bvEXT`](../../docs/core_catalog/bindings/image.lm2#L42045):**

  ```lm2
  image.gpu\sdl\glVertexAttribI4bvEXT(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:7932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7932) · [LMX adapter: image.lm2:42002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42002) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c9d087cce1cbbc3).

  <a id="reading-method-capi_7c9d087cce1cbbc3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI4i`](../../docs/core_catalog/bindings/image.lm2#L36333)

  **Форма вызова [`glVertexAttribI4i`](../../docs/core_catalog/bindings/image.lm2#L36333):**

  ```lm2
  image.gpu\sdl\glVertexAttribI4i(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:1523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1523) · [LMX adapter: image.lm2:36323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36323) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0546f66027e328e9).

  <a id="reading-method-capi_0546f66027e328e9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L36342)

  **Форма вызова [`glVertexAttribI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L36342):**

  ```lm2
  image.gpu\sdl\glVertexAttribI4iEXT(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:7919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7919) · [LMX adapter: image.lm2:36323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36323) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54e9559b4f2303fc).

  <a id="reading-method-capi_54e9559b4f2303fc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI4iv`](../../docs/core_catalog/bindings/image.lm2#L42575)

  **Форма вызова [`glVertexAttribI4iv`](../../docs/core_catalog/bindings/image.lm2#L42575):**

  ```lm2
  image.gpu\sdl\glVertexAttribI4iv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1531) · [LMX adapter: image.lm2:42490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42490) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_21bc8e2f0c4af33d).

  <a id="reading-method-capi_21bc8e2f0c4af33d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L42582)

  **Форма вызова [`glVertexAttribI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L42582):**

  ```lm2
  image.gpu\sdl\glVertexAttribI4ivEXT(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:7927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7927) · [LMX adapter: image.lm2:42490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42490) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a48761fe7e63adfd).

  <a id="reading-method-capi_a48761fe7e63adfd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI4sv`](../../docs/core_catalog/bindings/image.lm2#L42773)

  **Форма вызова [`glVertexAttribI4sv`](../../docs/core_catalog/bindings/image.lm2#L42773):**

  ```lm2
  image.gpu\sdl\glVertexAttribI4sv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1537) · [LMX adapter: image.lm2:42667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42667) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a730bcb5d6a13b09).

  <a id="reading-method-capi_a730bcb5d6a13b09"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI4svEXT`](../../docs/core_catalog/bindings/image.lm2#L42780)

  **Форма вызова [`glVertexAttribI4svEXT`](../../docs/core_catalog/bindings/image.lm2#L42780):**

  ```lm2
  image.gpu\sdl\glVertexAttribI4svEXT(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:7933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7933) · [LMX adapter: image.lm2:42667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42667) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e3ba6bdf294cc838).

  <a id="reading-method-capi_e3ba6bdf294cc838"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI4ubv`](../../docs/core_catalog/bindings/image.lm2#L42839)

  **Форма вызова [`glVertexAttribI4ubv`](../../docs/core_catalog/bindings/image.lm2#L42839):**

  ```lm2
  image.gpu\sdl\glVertexAttribI4ubv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1538) · [LMX adapter: image.lm2:42796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42796) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca4e131edb1bd2ad).

  <a id="reading-method-capi_ca4e131edb1bd2ad"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI4ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L42846)

  **Форма вызова [`glVertexAttribI4ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L42846):**

  ```lm2
  image.gpu\sdl\glVertexAttribI4ubvEXT(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:7934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7934) · [LMX adapter: image.lm2:42796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42796) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b472479e9cf9db31).

  <a id="reading-method-capi_b472479e9cf9db31"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI4ui`](../../docs/core_catalog/bindings/image.lm2#L9134)

  **Форма вызова [`glVertexAttribI4ui`](../../docs/core_catalog/bindings/image.lm2#L9134):**

  ```lm2
  image.gpu\sdl\glVertexAttribI4ui(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1527) · [LMX adapter: image.lm2:9125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9125) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c71051eed254d88).

  <a id="reading-method-capi_8c71051eed254d88"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9143)

  **Форма вызова [`glVertexAttribI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L9143):**

  ```lm2
  image.gpu\sdl\glVertexAttribI4uiEXT(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:7923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7923) · [LMX adapter: image.lm2:9125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9125) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88263f072886d4ab).

  <a id="reading-method-capi_88263f072886d4ab"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI4uiv`](../../docs/core_catalog/bindings/image.lm2#L42940)

  **Форма вызова [`glVertexAttribI4uiv`](../../docs/core_catalog/bindings/image.lm2#L42940):**

  ```lm2
  image.gpu\sdl\glVertexAttribI4uiv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1535) · [LMX adapter: image.lm2:42862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42862) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1674f6facc741d6).

  <a id="reading-method-capi_b1674f6facc741d6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L42947)

  **Форма вызова [`glVertexAttribI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L42947):**

  ```lm2
  image.gpu\sdl\glVertexAttribI4uivEXT(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:7931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7931) · [LMX adapter: image.lm2:42862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42862) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b36d5843359bea59).

  <a id="reading-method-capi_b36d5843359bea59"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI4usv`](../../docs/core_catalog/bindings/image.lm2#L43035)

  **Форма вызова [`glVertexAttribI4usv`](../../docs/core_catalog/bindings/image.lm2#L43035):**

  ```lm2
  image.gpu\sdl\glVertexAttribI4usv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1539) · [LMX adapter: image.lm2:42999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42999) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_839c62c6e285e715).

  <a id="reading-method-capi_839c62c6e285e715"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribI4usvEXT`](../../docs/core_catalog/bindings/image.lm2#L43042)

  **Форма вызова [`glVertexAttribI4usvEXT`](../../docs/core_catalog/bindings/image.lm2#L43042):**

  ```lm2
  image.gpu\sdl\glVertexAttribI4usvEXT(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:7935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7935) · [LMX adapter: image.lm2:42999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42999) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f3987d8cae3ab3e).

  <a id="reading-method-capi_6f3987d8cae3ab3e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-vertices-long"></a>
### 64-битные атрибуты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс атрибута вершины. |
| `x`, `y`, `z`, `w`, `v` | Значение атрибута отдельными компонентами или массивом. Тип и число компонентов определяются именем метода. |

- [`image.gpu\glVertexAttribL1d`](../../docs/core_catalog/bindings/image.lm2#L30202)

  **Форма вызова [`glVertexAttribL1d`](../../docs/core_catalog/bindings/image.lm2#L30202):**

  ```lm2
  image.gpu\sdl\glVertexAttribL1d(input_index input_x)
  ```

  <a id="worked-capi_232a1894817cebb2"></a>
  **Пример на LMX · `glVertexAttribL1d`**

  Посчитаем вызовы `glVertexAttribL1d` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glVertexAttribL1d(index x)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2298) · [LMX adapter: image.lm2:30177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30177) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_232a1894817cebb2).

  <a id="reading-method-capi_232a1894817cebb2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL1dEXT`](../../docs/core_catalog/bindings/image.lm2#L30208)

  **Форма вызова [`glVertexAttribL1dEXT`](../../docs/core_catalog/bindings/image.lm2#L30208):**

  ```lm2
  image.gpu\sdl\glVertexAttribL1dEXT(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:9117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9117) · [LMX adapter: image.lm2:30177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30177) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23cb32a76993e7d1).

  <a id="reading-method-capi_23cb32a76993e7d1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL1dv`](../../docs/core_catalog/bindings/image.lm2#L42257)

  **Форма вызова [`glVertexAttribL1dv`](../../docs/core_catalog/bindings/image.lm2#L42257):**

  ```lm2
  image.gpu\sdl\glVertexAttribL1dv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2302) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3757ff78046370a).

  <a id="reading-method-capi_a3757ff78046370a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L42264)

  **Форма вызова [`glVertexAttribL1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L42264):**

  ```lm2
  image.gpu\sdl\glVertexAttribL1dvEXT(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:9121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9121) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e416fecc729f40a6).

  <a id="reading-method-capi_e416fecc729f40a6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL1i64NV`](../../docs/core_catalog/bindings/image.lm2#L35428)

  **Форма вызова [`glVertexAttribL1i64NV`](../../docs/core_catalog/bindings/image.lm2#L35428):**

  ```lm2
  image.gpu\sdl\glVertexAttribL1i64NV(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:11855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11855) · [LMX adapter: image.lm2:35421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35421)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee9e7d710883fd86).

  <a id="reading-method-capi_ee9e7d710883fd86"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L42613)

  **Форма вызова [`glVertexAttribL1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L42613):**

  ```lm2
  image.gpu\sdl\glVertexAttribL1i64vNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:11859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11859) · [LMX adapter: image.lm2:42606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42606)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc25fb8b213fd0c0).

  <a id="reading-method-capi_bc25fb8b213fd0c0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L40162)

  **Форма вызова [`glVertexAttribL1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L40162):**

  ```lm2
  image.gpu\sdl\glVertexAttribL1ui64ARB(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:3243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3243) · [LMX adapter: image.lm2:40155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40155)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a0a4560fbd2ad3b8).

  <a id="reading-method-capi_a0a4560fbd2ad3b8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40168)

  **Форма вызова [`glVertexAttribL1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40168):**

  ```lm2
  image.gpu\sdl\glVertexAttribL1ui64NV(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:11863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11863) · [LMX adapter: image.lm2:40155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40155)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de1093b0160900cc).

  <a id="reading-method-capi_de1093b0160900cc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L42959)

  **Форма вызова [`glVertexAttribL1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L42959):**

  ```lm2
  image.gpu\sdl\glVertexAttribL1ui64vARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:3244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3244) · [LMX adapter: image.lm2:42952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42952)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ddd691585350686f).

  <a id="reading-method-capi_ddd691585350686f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L42965)

  **Форма вызова [`glVertexAttribL1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L42965):**

  ```lm2
  image.gpu\sdl\glVertexAttribL1ui64vNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:11867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11867) · [LMX adapter: image.lm2:42952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42952)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_246ade00a3933502).

  <a id="reading-method-capi_246ade00a3933502"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL2d`](../../docs/core_catalog/bindings/image.lm2#L30261)

  **Форма вызова [`glVertexAttribL2d`](../../docs/core_catalog/bindings/image.lm2#L30261):**

  ```lm2
  image.gpu\sdl\glVertexAttribL2d(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2299) · [LMX adapter: image.lm2:30232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30232) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_782c3eee75d8ef12).

  <a id="reading-method-capi_782c3eee75d8ef12"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL2dEXT`](../../docs/core_catalog/bindings/image.lm2#L30268)

  **Форма вызова [`glVertexAttribL2dEXT`](../../docs/core_catalog/bindings/image.lm2#L30268):**

  ```lm2
  image.gpu\sdl\glVertexAttribL2dEXT(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:9118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9118) · [LMX adapter: image.lm2:30232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30232) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2488b879ccc066b8).

  <a id="reading-method-capi_2488b879ccc066b8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL2dv`](../../docs/core_catalog/bindings/image.lm2#L42271)

  **Форма вызова [`glVertexAttribL2dv`](../../docs/core_catalog/bindings/image.lm2#L42271):**

  ```lm2
  image.gpu\sdl\glVertexAttribL2dv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:2303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2303) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eaf3e6a2880bafa8).

  <a id="reading-method-capi_eaf3e6a2880bafa8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L42278)

  **Форма вызова [`glVertexAttribL2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L42278):**

  ```lm2
  image.gpu\sdl\glVertexAttribL2dvEXT(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:9122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9122) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91cd5d32ec2491b2).

  <a id="reading-method-capi_91cd5d32ec2491b2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL2i64NV`](../../docs/core_catalog/bindings/image.lm2#L35441)

  **Форма вызова [`glVertexAttribL2i64NV`](../../docs/core_catalog/bindings/image.lm2#L35441):**

  ```lm2
  image.gpu\sdl\glVertexAttribL2i64NV(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:11856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11856) · [LMX adapter: image.lm2:35433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35433)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29fc54fc83c64fb4).

  <a id="reading-method-capi_29fc54fc83c64fb4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L42619)

  **Форма вызова [`glVertexAttribL2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L42619):**

  ```lm2
  image.gpu\sdl\glVertexAttribL2i64vNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:11860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11860) · [LMX adapter: image.lm2:42606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42606)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57b9247c39b21ea4).

  <a id="reading-method-capi_57b9247c39b21ea4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40181)

  **Форма вызова [`glVertexAttribL2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40181):**

  ```lm2
  image.gpu\sdl\glVertexAttribL2ui64NV(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:11864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11864) · [LMX adapter: image.lm2:40173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ade851dbda9e3c0c).

  <a id="reading-method-capi_ade851dbda9e3c0c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L42971)

  **Форма вызова [`glVertexAttribL2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L42971):**

  ```lm2
  image.gpu\sdl\glVertexAttribL2ui64vNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:11868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11868) · [LMX adapter: image.lm2:42952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42952)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_35abe6561be7b67d).

  <a id="reading-method-capi_35abe6561be7b67d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL3d`](../../docs/core_catalog/bindings/image.lm2#L30306)

  **Форма вызова [`glVertexAttribL3d`](../../docs/core_catalog/bindings/image.lm2#L30306):**

  ```lm2
  image.gpu\sdl\glVertexAttribL3d(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:2300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2300) · [LMX adapter: image.lm2:30273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30273) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2bbcb585d5fedac0).

  <a id="reading-method-capi_2bbcb585d5fedac0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL3dEXT`](../../docs/core_catalog/bindings/image.lm2#L30314)

  **Форма вызова [`glVertexAttribL3dEXT`](../../docs/core_catalog/bindings/image.lm2#L30314):**

  ```lm2
  image.gpu\sdl\glVertexAttribL3dEXT(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:9119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9119) · [LMX adapter: image.lm2:30273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30273) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5881637b3ca2b41e).

  <a id="reading-method-capi_5881637b3ca2b41e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL3dv`](../../docs/core_catalog/bindings/image.lm2#L42285)

  **Форма вызова [`glVertexAttribL3dv`](../../docs/core_catalog/bindings/image.lm2#L42285):**

  ```lm2
  image.gpu\sdl\glVertexAttribL3dv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2304) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc1c7e77ba93e99e).

  <a id="reading-method-capi_dc1c7e77ba93e99e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L42292)

  **Форма вызова [`glVertexAttribL3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L42292):**

  ```lm2
  image.gpu\sdl\glVertexAttribL3dvEXT(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:9123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9123) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e2a89079961d20a0).

  <a id="reading-method-capi_e2a89079961d20a0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL3i64NV`](../../docs/core_catalog/bindings/image.lm2#L35455)

  **Форма вызова [`glVertexAttribL3i64NV`](../../docs/core_catalog/bindings/image.lm2#L35455):**

  ```lm2
  image.gpu\sdl\glVertexAttribL3i64NV(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:11857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11857) · [LMX adapter: image.lm2:35446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35446)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7cdb7d1e0c76b5b1).

  <a id="reading-method-capi_7cdb7d1e0c76b5b1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L42625)

  **Форма вызова [`glVertexAttribL3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L42625):**

  ```lm2
  image.gpu\sdl\glVertexAttribL3i64vNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:11861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11861) · [LMX adapter: image.lm2:42606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42606)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84d3c0cc4188b941).

  <a id="reading-method-capi_84d3c0cc4188b941"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40195)

  **Форма вызова [`glVertexAttribL3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40195):**

  ```lm2
  image.gpu\sdl\glVertexAttribL3ui64NV(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:11865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11865) · [LMX adapter: image.lm2:40186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40186)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5be7653ded61e6e3).

  <a id="reading-method-capi_5be7653ded61e6e3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L42977)

  **Форма вызова [`glVertexAttribL3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L42977):**

  ```lm2
  image.gpu\sdl\glVertexAttribL3ui64vNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:11869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11869) · [LMX adapter: image.lm2:42952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42952)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5618e928c7563b0d).

  <a id="reading-method-capi_5618e928c7563b0d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL4d`](../../docs/core_catalog/bindings/image.lm2#L30356)

  **Форма вызова [`glVertexAttribL4d`](../../docs/core_catalog/bindings/image.lm2#L30356):**

  ```lm2
  image.gpu\sdl\glVertexAttribL4d(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2301) · [LMX adapter: image.lm2:30319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30319) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b977f2da61fe0876).

  <a id="reading-method-capi_b977f2da61fe0876"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL4dEXT`](../../docs/core_catalog/bindings/image.lm2#L30365)

  **Форма вызова [`glVertexAttribL4dEXT`](../../docs/core_catalog/bindings/image.lm2#L30365):**

  ```lm2
  image.gpu\sdl\glVertexAttribL4dEXT(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:9120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9120) · [LMX adapter: image.lm2:30319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30319) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5464cba7c82d70bf).

  <a id="reading-method-capi_5464cba7c82d70bf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL4dv`](../../docs/core_catalog/bindings/image.lm2#L42299)

  **Форма вызова [`glVertexAttribL4dv`](../../docs/core_catalog/bindings/image.lm2#L42299):**

  ```lm2
  image.gpu\sdl\glVertexAttribL4dv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:2305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2305) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e10d3e3ab93532fd).

  <a id="reading-method-capi_e10d3e3ab93532fd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L42306)

  **Форма вызова [`glVertexAttribL4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L42306):**

  ```lm2
  image.gpu\sdl\glVertexAttribL4dvEXT(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:9124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9124) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c28c0a4ffc2dd8f).

  <a id="reading-method-capi_4c28c0a4ffc2dd8f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL4i64NV`](../../docs/core_catalog/bindings/image.lm2#L35470)

  **Форма вызова [`glVertexAttribL4i64NV`](../../docs/core_catalog/bindings/image.lm2#L35470):**

  ```lm2
  image.gpu\sdl\glVertexAttribL4i64NV(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:11858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11858) · [LMX adapter: image.lm2:35460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35460)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67509ded5202f311).

  <a id="reading-method-capi_67509ded5202f311"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L42631)

  **Форма вызова [`glVertexAttribL4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L42631):**

  ```lm2
  image.gpu\sdl\glVertexAttribL4i64vNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:11862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11862) · [LMX adapter: image.lm2:42606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42606)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7179b8016eaabd19).

  <a id="reading-method-capi_7179b8016eaabd19"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40210)

  **Форма вызова [`glVertexAttribL4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L40210):**

  ```lm2
  image.gpu\sdl\glVertexAttribL4ui64NV(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:11866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11866) · [LMX adapter: image.lm2:40200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40200)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8387e0e0b1de67fd).

  <a id="reading-method-capi_8387e0e0b1de67fd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribL4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L42983)

  **Форма вызова [`glVertexAttribL4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L42983):**

  ```lm2
  image.gpu\sdl\glVertexAttribL4ui64vNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:11870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11870) · [LMX adapter: image.lm2:42952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42952)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70ae2b6151d86cc1).

  <a id="reading-method-capi_70ae2b6151d86cc1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-vertices-attributes"></a>
### Значения атрибутов вершины

**Аргументы**

Packed-формы `*P*ui` передают один `uint`, `*P*uiv` — его адрес; `type` задаёт упаковку.

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс атрибута вершины. |
| `x`, `y`, `z`, `w`, `v`, `value` | Компоненты атрибута либо массив компонентов. Число компонентов задано именем метода. |
| `n`, `count`, `type`, `normalized` | Количество последовательных атрибутов, тип компонента и его нормализация при преобразовании. |
| `pname`, `param` | Селектор и выходное значение свойства атрибута. |

- [`image.gpu\glVertexAttrib1dv`](../../docs/core_catalog/bindings/image.lm2#L42173)

  **Форма вызова [`glVertexAttrib1dv`](../../docs/core_catalog/bindings/image.lm2#L42173):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1dv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1097) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5477b4cf24af6fc9).

  <a id="reading-method-capi_5477b4cf24af6fc9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1dvARB`](../../docs/core_catalog/bindings/image.lm2#L42180)

  **Форма вызова [`glVertexAttrib1dvARB`](../../docs/core_catalog/bindings/image.lm2#L42180):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1dvARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5117) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_704add86c3e50045).

  <a id="reading-method-capi_704add86c3e50045"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1dvNV`](../../docs/core_catalog/bindings/image.lm2#L42187)

  **Форма вызова [`glVertexAttrib1dvNV`](../../docs/core_catalog/bindings/image.lm2#L42187):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1dvNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:12108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12108) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c80e2d0c6c8454dd).

  <a id="reading-method-capi_c80e2d0c6c8454dd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1f`](../../docs/core_catalog/bindings/image.lm2#L34986)

  **Форма вызова [`glVertexAttrib1f`](../../docs/core_catalog/bindings/image.lm2#L34986):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1f(input_index input_x)
  ```

  <a id="worked-capi_1d0de39964b49654"></a>
  **Пример на LMX · `glVertexAttrib1f`**

  Посчитаем вызовы `glVertexAttrib1f` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glVertexAttrib1f(index x)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1098) · [LMX adapter: image.lm2:34979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34979) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d0de39964b49654).

  <a id="reading-method-capi_1d0de39964b49654"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1fARB`](../../docs/core_catalog/bindings/image.lm2#L34992)

  **Форма вызова [`glVertexAttrib1fARB`](../../docs/core_catalog/bindings/image.lm2#L34992):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1fARB(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5118) · [LMX adapter: image.lm2:34979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34979) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90357a2778ec518b).

  <a id="reading-method-capi_90357a2778ec518b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1fNV`](../../docs/core_catalog/bindings/image.lm2#L34998)

  **Форма вызова [`glVertexAttrib1fNV`](../../docs/core_catalog/bindings/image.lm2#L34998):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1fNV(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:12109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12109) · [LMX adapter: image.lm2:34979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34979) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_427b43ead9b9f5c5).

  <a id="reading-method-capi_427b43ead9b9f5c5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1fv`](../../docs/core_catalog/bindings/image.lm2#L42341)

  **Форма вызова [`glVertexAttrib1fv`](../../docs/core_catalog/bindings/image.lm2#L42341):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1fv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1099) · [LMX adapter: image.lm2:42333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42333) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_926a6de93c90f840).

  <a id="reading-method-capi_926a6de93c90f840"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1fvARB`](../../docs/core_catalog/bindings/image.lm2#L42348)

  **Форма вызова [`glVertexAttrib1fvARB`](../../docs/core_catalog/bindings/image.lm2#L42348):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1fvARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5119) · [LMX adapter: image.lm2:42333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42333) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d1ea382275536d5).

  <a id="reading-method-capi_3d1ea382275536d5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1fvNV`](../../docs/core_catalog/bindings/image.lm2#L42355)

  **Форма вызова [`glVertexAttrib1fvNV`](../../docs/core_catalog/bindings/image.lm2#L42355):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1fvNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:12110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12110) · [LMX adapter: image.lm2:42333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42333) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64e6465b0630c7ab).

  <a id="reading-method-capi_64e6465b0630c7ab"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1hNV`](../../docs/core_catalog/bindings/image.lm2#L35317)

  **Форма вызова [`glVertexAttrib1hNV`](../../docs/core_catalog/bindings/image.lm2#L35317):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1hNV(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:10619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10619) · [LMX adapter: image.lm2:35310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35310)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41eae48710754c90).

  <a id="reading-method-capi_41eae48710754c90"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1hvNV`](../../docs/core_catalog/bindings/image.lm2#L42456)

  **Форма вызова [`glVertexAttrib1hvNV`](../../docs/core_catalog/bindings/image.lm2#L42456):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1hvNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:10620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10620) · [LMX adapter: image.lm2:42449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42449)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_83c5a6f80f5b973a).

  <a id="reading-method-capi_83c5a6f80f5b973a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1s`](../../docs/core_catalog/bindings/image.lm2#L38584)

  **Форма вызова [`glVertexAttrib1s`](../../docs/core_catalog/bindings/image.lm2#L38584):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1s(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1100) · [LMX adapter: image.lm2:38577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38577) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_59d22a6cf910fe04).

  <a id="reading-method-capi_59d22a6cf910fe04"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1sARB`](../../docs/core_catalog/bindings/image.lm2#L38590)

  **Форма вызова [`glVertexAttrib1sARB`](../../docs/core_catalog/bindings/image.lm2#L38590):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1sARB(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:5120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5120) · [LMX adapter: image.lm2:38577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38577) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_159ad496182cfda0).

  <a id="reading-method-capi_159ad496182cfda0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1sNV`](../../docs/core_catalog/bindings/image.lm2#L38596)

  **Форма вызова [`glVertexAttrib1sNV`](../../docs/core_catalog/bindings/image.lm2#L38596):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1sNV(input_index input_x)
  ```

  Источник: [SDL_opengl_glext.h:12111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12111) · [LMX adapter: image.lm2:38577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38577) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1443ce4f73018014).

  <a id="reading-method-capi_1443ce4f73018014"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1sv`](../../docs/core_catalog/bindings/image.lm2#L42675)

  **Форма вызова [`glVertexAttrib1sv`](../../docs/core_catalog/bindings/image.lm2#L42675):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1sv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1101) · [LMX adapter: image.lm2:42667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42667) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b13dd88198b433c).

  <a id="reading-method-capi_6b13dd88198b433c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1svARB`](../../docs/core_catalog/bindings/image.lm2#L42682)

  **Форма вызова [`glVertexAttrib1svARB`](../../docs/core_catalog/bindings/image.lm2#L42682):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1svARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5121) · [LMX adapter: image.lm2:42667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42667) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c146329545204837).

  <a id="reading-method-capi_c146329545204837"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib1svNV`](../../docs/core_catalog/bindings/image.lm2#L42689)

  **Форма вызова [`glVertexAttrib1svNV`](../../docs/core_catalog/bindings/image.lm2#L42689):**

  ```lm2
  image.gpu\sdl\glVertexAttrib1svNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:12112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12112) · [LMX adapter: image.lm2:42667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42667) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be3ea0e1e69167ef).

  <a id="reading-method-capi_be3ea0e1e69167ef"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2d`](../../docs/core_catalog/bindings/image.lm2#L30240)

  **Форма вызова [`glVertexAttrib2d`](../../docs/core_catalog/bindings/image.lm2#L30240):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2d(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1102) · [LMX adapter: image.lm2:30232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30232) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7e68e54b20cf390).

  <a id="reading-method-capi_f7e68e54b20cf390"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2dARB`](../../docs/core_catalog/bindings/image.lm2#L30247)

  **Форма вызова [`glVertexAttrib2dARB`](../../docs/core_catalog/bindings/image.lm2#L30247):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2dARB(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5122) · [LMX adapter: image.lm2:30232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30232) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9f51abcacfe6a85).

  <a id="reading-method-capi_c9f51abcacfe6a85"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2dNV`](../../docs/core_catalog/bindings/image.lm2#L30254)

  **Форма вызова [`glVertexAttrib2dNV`](../../docs/core_catalog/bindings/image.lm2#L30254):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2dNV(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:12113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12113) · [LMX adapter: image.lm2:30232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30232) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad7a7d6606489cbd).

  <a id="reading-method-capi_ad7a7d6606489cbd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2dv`](../../docs/core_catalog/bindings/image.lm2#L42194)

  **Форма вызова [`glVertexAttrib2dv`](../../docs/core_catalog/bindings/image.lm2#L42194):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2dv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1103) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_158e00c8dfa717b8).

  <a id="reading-method-capi_158e00c8dfa717b8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2dvARB`](../../docs/core_catalog/bindings/image.lm2#L42201)

  **Форма вызова [`glVertexAttrib2dvARB`](../../docs/core_catalog/bindings/image.lm2#L42201):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2dvARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5123) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a15390ef49d47ea).

  <a id="reading-method-capi_1a15390ef49d47ea"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2dvNV`](../../docs/core_catalog/bindings/image.lm2#L42208)

  **Форма вызова [`glVertexAttrib2dvNV`](../../docs/core_catalog/bindings/image.lm2#L42208):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2dvNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:12114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12114) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6a37b0b12327a139).

  <a id="reading-method-capi_6a37b0b12327a139"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2f`](../../docs/core_catalog/bindings/image.lm2#L35030)

  **Форма вызова [`glVertexAttrib2f`](../../docs/core_catalog/bindings/image.lm2#L35030):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2f(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1104) · [LMX adapter: image.lm2:35022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35022) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_15101edabfa7d4c9).

  <a id="reading-method-capi_15101edabfa7d4c9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2fARB`](../../docs/core_catalog/bindings/image.lm2#L35037)

  **Форма вызова [`glVertexAttrib2fARB`](../../docs/core_catalog/bindings/image.lm2#L35037):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2fARB(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5124) · [LMX adapter: image.lm2:35022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35022) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46a9c2de37f8576a).

  <a id="reading-method-capi_46a9c2de37f8576a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2fNV`](../../docs/core_catalog/bindings/image.lm2#L35044)

  **Форма вызова [`glVertexAttrib2fNV`](../../docs/core_catalog/bindings/image.lm2#L35044):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2fNV(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:12115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12115) · [LMX adapter: image.lm2:35022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35022) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17e2e2d966a28bcc).

  <a id="reading-method-capi_17e2e2d966a28bcc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2fv`](../../docs/core_catalog/bindings/image.lm2#L42362)

  **Форма вызова [`glVertexAttrib2fv`](../../docs/core_catalog/bindings/image.lm2#L42362):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2fv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1105) · [LMX adapter: image.lm2:42333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42333) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61142d9779d19455).

  <a id="reading-method-capi_61142d9779d19455"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2fvARB`](../../docs/core_catalog/bindings/image.lm2#L42369)

  **Форма вызова [`glVertexAttrib2fvARB`](../../docs/core_catalog/bindings/image.lm2#L42369):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2fvARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5125) · [LMX adapter: image.lm2:42333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42333) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73f5b6c514808802).

  <a id="reading-method-capi_73f5b6c514808802"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2fvNV`](../../docs/core_catalog/bindings/image.lm2#L42376)

  **Форма вызова [`glVertexAttrib2fvNV`](../../docs/core_catalog/bindings/image.lm2#L42376):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2fvNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:12116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12116) · [LMX adapter: image.lm2:42333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42333) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a09f8a199cc204a2).

  <a id="reading-method-capi_a09f8a199cc204a2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2hNV`](../../docs/core_catalog/bindings/image.lm2#L35330)

  **Форма вызова [`glVertexAttrib2hNV`](../../docs/core_catalog/bindings/image.lm2#L35330):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2hNV(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:10621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10621) · [LMX adapter: image.lm2:35322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35322)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d6f759c749219cb3).

  <a id="reading-method-capi_d6f759c749219cb3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2hvNV`](../../docs/core_catalog/bindings/image.lm2#L42462)

  **Форма вызова [`glVertexAttrib2hvNV`](../../docs/core_catalog/bindings/image.lm2#L42462):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2hvNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:10622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10622) · [LMX adapter: image.lm2:42449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42449)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e2a9e0d8ec112c6).

  <a id="reading-method-capi_4e2a9e0d8ec112c6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2s`](../../docs/core_catalog/bindings/image.lm2#L38609)

  **Форма вызова [`glVertexAttrib2s`](../../docs/core_catalog/bindings/image.lm2#L38609):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2s(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1106) · [LMX adapter: image.lm2:38601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38601) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_85ca2e8297066435).

  <a id="reading-method-capi_85ca2e8297066435"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2sARB`](../../docs/core_catalog/bindings/image.lm2#L38616)

  **Форма вызова [`glVertexAttrib2sARB`](../../docs/core_catalog/bindings/image.lm2#L38616):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2sARB(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5126) · [LMX adapter: image.lm2:38601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38601) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_befa36e165c4ff38).

  <a id="reading-method-capi_befa36e165c4ff38"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2sNV`](../../docs/core_catalog/bindings/image.lm2#L38623)

  **Форма вызова [`glVertexAttrib2sNV`](../../docs/core_catalog/bindings/image.lm2#L38623):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2sNV(input_index input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:12117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12117) · [LMX adapter: image.lm2:38601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38601) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c5fa7dd5b112db0).

  <a id="reading-method-capi_9c5fa7dd5b112db0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2sv`](../../docs/core_catalog/bindings/image.lm2#L42696)

  **Форма вызова [`glVertexAttrib2sv`](../../docs/core_catalog/bindings/image.lm2#L42696):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2sv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1107) · [LMX adapter: image.lm2:42667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42667) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e3397896a06b2347).

  <a id="reading-method-capi_e3397896a06b2347"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2svARB`](../../docs/core_catalog/bindings/image.lm2#L42703)

  **Форма вызова [`glVertexAttrib2svARB`](../../docs/core_catalog/bindings/image.lm2#L42703):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2svARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5127) · [LMX adapter: image.lm2:42667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42667) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_362c5c6dda795ddc).

  <a id="reading-method-capi_362c5c6dda795ddc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib2svNV`](../../docs/core_catalog/bindings/image.lm2#L42710)

  **Форма вызова [`glVertexAttrib2svNV`](../../docs/core_catalog/bindings/image.lm2#L42710):**

  ```lm2
  image.gpu\sdl\glVertexAttrib2svNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:12118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12118) · [LMX adapter: image.lm2:42667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42667) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af02d2018f3b05fb).

  <a id="reading-method-capi_af02d2018f3b05fb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3d`](../../docs/core_catalog/bindings/image.lm2#L30282)

  **Форма вызова [`glVertexAttrib3d`](../../docs/core_catalog/bindings/image.lm2#L30282):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3d(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1108) · [LMX adapter: image.lm2:30273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30273) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_50f2b04e9df2b31c).

  <a id="reading-method-capi_50f2b04e9df2b31c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3dARB`](../../docs/core_catalog/bindings/image.lm2#L30290)

  **Форма вызова [`glVertexAttrib3dARB`](../../docs/core_catalog/bindings/image.lm2#L30290):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3dARB(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5128) · [LMX adapter: image.lm2:30273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30273) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f46faf47d851a789).

  <a id="reading-method-capi_f46faf47d851a789"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3dNV`](../../docs/core_catalog/bindings/image.lm2#L30298)

  **Форма вызова [`glVertexAttrib3dNV`](../../docs/core_catalog/bindings/image.lm2#L30298):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3dNV(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:12119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12119) · [LMX adapter: image.lm2:30273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30273) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2ffb5053c441868c).

  <a id="reading-method-capi_2ffb5053c441868c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3dv`](../../docs/core_catalog/bindings/image.lm2#L42215)

  **Форма вызова [`glVertexAttrib3dv`](../../docs/core_catalog/bindings/image.lm2#L42215):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3dv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1109) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5abd9223fe7d532).

  <a id="reading-method-capi_d5abd9223fe7d532"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3dvARB`](../../docs/core_catalog/bindings/image.lm2#L42222)

  **Форма вызова [`glVertexAttrib3dvARB`](../../docs/core_catalog/bindings/image.lm2#L42222):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3dvARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5129) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f4f374f5063c7a69).

  <a id="reading-method-capi_f4f374f5063c7a69"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3dvNV`](../../docs/core_catalog/bindings/image.lm2#L42229)

  **Форма вызова [`glVertexAttrib3dvNV`](../../docs/core_catalog/bindings/image.lm2#L42229):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3dvNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:12120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12120) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23b61c8c1353efef).

  <a id="reading-method-capi_23b61c8c1353efef"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3f`](../../docs/core_catalog/bindings/image.lm2#L35082)

  **Форма вызова [`glVertexAttrib3f`](../../docs/core_catalog/bindings/image.lm2#L35082):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3f(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1110) · [LMX adapter: image.lm2:35073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35073) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b6e1fb0b04fad7f).

  <a id="reading-method-capi_3b6e1fb0b04fad7f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3fARB`](../../docs/core_catalog/bindings/image.lm2#L35090)

  **Форма вызова [`glVertexAttrib3fARB`](../../docs/core_catalog/bindings/image.lm2#L35090):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3fARB(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5130) · [LMX adapter: image.lm2:35073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35073) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9aca4fae644547ba).

  <a id="reading-method-capi_9aca4fae644547ba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3fNV`](../../docs/core_catalog/bindings/image.lm2#L35098)

  **Форма вызова [`glVertexAttrib3fNV`](../../docs/core_catalog/bindings/image.lm2#L35098):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3fNV(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:12121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12121) · [LMX adapter: image.lm2:35073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35073) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c82463c319f010d7).

  <a id="reading-method-capi_c82463c319f010d7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3fv`](../../docs/core_catalog/bindings/image.lm2#L42383)

  **Форма вызова [`glVertexAttrib3fv`](../../docs/core_catalog/bindings/image.lm2#L42383):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3fv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1111) · [LMX adapter: image.lm2:42333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42333) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bfd41f557838f508).

  <a id="reading-method-capi_bfd41f557838f508"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3fvARB`](../../docs/core_catalog/bindings/image.lm2#L42390)

  **Форма вызова [`glVertexAttrib3fvARB`](../../docs/core_catalog/bindings/image.lm2#L42390):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3fvARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5131) · [LMX adapter: image.lm2:42333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42333) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3107145341962eb).

  <a id="reading-method-capi_d3107145341962eb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3fvNV`](../../docs/core_catalog/bindings/image.lm2#L42397)

  **Форма вызова [`glVertexAttrib3fvNV`](../../docs/core_catalog/bindings/image.lm2#L42397):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3fvNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:12122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12122) · [LMX adapter: image.lm2:42333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42333) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_812b6402fdde35bd).

  <a id="reading-method-capi_812b6402fdde35bd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3hNV`](../../docs/core_catalog/bindings/image.lm2#L35344)

  **Форма вызова [`glVertexAttrib3hNV`](../../docs/core_catalog/bindings/image.lm2#L35344):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3hNV(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:10623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10623) · [LMX adapter: image.lm2:35335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b3dce87fa63c09d).

  <a id="reading-method-capi_9b3dce87fa63c09d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3hvNV`](../../docs/core_catalog/bindings/image.lm2#L42468)

  **Форма вызова [`glVertexAttrib3hvNV`](../../docs/core_catalog/bindings/image.lm2#L42468):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3hvNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:10624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10624) · [LMX adapter: image.lm2:42449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42449)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_acbe608233bcbdf1).

  <a id="reading-method-capi_acbe608233bcbdf1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3s`](../../docs/core_catalog/bindings/image.lm2#L38637)

  **Форма вызова [`glVertexAttrib3s`](../../docs/core_catalog/bindings/image.lm2#L38637):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3s(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1112) · [LMX adapter: image.lm2:38628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38628) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_31ea120868489cee).

  <a id="reading-method-capi_31ea120868489cee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3sARB`](../../docs/core_catalog/bindings/image.lm2#L38645)

  **Форма вызова [`glVertexAttrib3sARB`](../../docs/core_catalog/bindings/image.lm2#L38645):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3sARB(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5132) · [LMX adapter: image.lm2:38628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38628) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4557770154c447cb).

  <a id="reading-method-capi_4557770154c447cb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3sNV`](../../docs/core_catalog/bindings/image.lm2#L38653)

  **Форма вызова [`glVertexAttrib3sNV`](../../docs/core_catalog/bindings/image.lm2#L38653):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3sNV(input_index input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:12123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12123) · [LMX adapter: image.lm2:38628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38628) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6dc327f2a43dcecb).

  <a id="reading-method-capi_6dc327f2a43dcecb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3sv`](../../docs/core_catalog/bindings/image.lm2#L42717)

  **Форма вызова [`glVertexAttrib3sv`](../../docs/core_catalog/bindings/image.lm2#L42717):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3sv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1113) · [LMX adapter: image.lm2:42667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42667) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad81a02015b90dc1).

  <a id="reading-method-capi_ad81a02015b90dc1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3svARB`](../../docs/core_catalog/bindings/image.lm2#L42724)

  **Форма вызова [`glVertexAttrib3svARB`](../../docs/core_catalog/bindings/image.lm2#L42724):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3svARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5133) · [LMX adapter: image.lm2:42667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42667) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e3b23962d601884).

  <a id="reading-method-capi_6e3b23962d601884"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib3svNV`](../../docs/core_catalog/bindings/image.lm2#L42731)

  **Форма вызова [`glVertexAttrib3svNV`](../../docs/core_catalog/bindings/image.lm2#L42731):**

  ```lm2
  image.gpu\sdl\glVertexAttrib3svNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:12124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12124) · [LMX adapter: image.lm2:42667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42667) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e2db94fa6962946a).

  <a id="reading-method-capi_e2db94fa6962946a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4Nbv`](../../docs/core_catalog/bindings/image.lm2#L42010)

  **Форма вызова [`glVertexAttrib4Nbv`](../../docs/core_catalog/bindings/image.lm2#L42010):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4Nbv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1114) · [LMX adapter: image.lm2:42002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42002) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2529d1ab77e7bfa4).

  <a id="reading-method-capi_2529d1ab77e7bfa4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4NbvARB`](../../docs/core_catalog/bindings/image.lm2#L42017)

  **Форма вызова [`glVertexAttrib4NbvARB`](../../docs/core_catalog/bindings/image.lm2#L42017):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4NbvARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5134) · [LMX adapter: image.lm2:42002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42002) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c669e0636ef602e).

  <a id="reading-method-capi_3c669e0636ef602e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4Niv`](../../docs/core_catalog/bindings/image.lm2#L42505)

  **Форма вызова [`glVertexAttrib4Niv`](../../docs/core_catalog/bindings/image.lm2#L42505):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4Niv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1115) · [LMX adapter: image.lm2:42490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42490) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36bbe3274c1f58a9).

  <a id="reading-method-capi_36bbe3274c1f58a9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4NivARB`](../../docs/core_catalog/bindings/image.lm2#L42512)

  **Форма вызова [`glVertexAttrib4NivARB`](../../docs/core_catalog/bindings/image.lm2#L42512):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4NivARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5135) · [LMX adapter: image.lm2:42490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42490) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a079c404459062b).

  <a id="reading-method-capi_1a079c404459062b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4Nsv`](../../docs/core_catalog/bindings/image.lm2#L42738)

  **Форма вызова [`glVertexAttrib4Nsv`](../../docs/core_catalog/bindings/image.lm2#L42738):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4Nsv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1116) · [LMX adapter: image.lm2:42667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42667) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0bfeabb465f41e38).

  <a id="reading-method-capi_0bfeabb465f41e38"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4NsvARB`](../../docs/core_catalog/bindings/image.lm2#L42745)

  **Форма вызова [`glVertexAttrib4NsvARB`](../../docs/core_catalog/bindings/image.lm2#L42745):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4NsvARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5136) · [LMX adapter: image.lm2:42667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42667) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_278e1db2030d7c5b).

  <a id="reading-method-capi_278e1db2030d7c5b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4Nub`](../../docs/core_catalog/bindings/image.lm2#L40101)

  **Форма вызова [`glVertexAttrib4Nub`](../../docs/core_catalog/bindings/image.lm2#L40101):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4Nub(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1117) · [LMX adapter: image.lm2:40091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40091) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ba530e84aabed02).

  <a id="reading-method-capi_7ba530e84aabed02"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4NubARB`](../../docs/core_catalog/bindings/image.lm2#L40110)

  **Форма вызова [`glVertexAttrib4NubARB`](../../docs/core_catalog/bindings/image.lm2#L40110):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4NubARB(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:5137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5137) · [LMX adapter: image.lm2:40091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40091) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f92c3b3f9364dea8).

  <a id="reading-method-capi_f92c3b3f9364dea8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4Nubv`](../../docs/core_catalog/bindings/image.lm2#L42804)

  **Форма вызова [`glVertexAttrib4Nubv`](../../docs/core_catalog/bindings/image.lm2#L42804):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4Nubv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1118) · [LMX adapter: image.lm2:42796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42796) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dffcdbaaf4c10780).

  <a id="reading-method-capi_dffcdbaaf4c10780"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4NubvARB`](../../docs/core_catalog/bindings/image.lm2#L42811)

  **Форма вызова [`glVertexAttrib4NubvARB`](../../docs/core_catalog/bindings/image.lm2#L42811):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4NubvARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5138) · [LMX adapter: image.lm2:42796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42796) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d770b71fcd0bbbef).

  <a id="reading-method-capi_d770b71fcd0bbbef"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4Nuiv`](../../docs/core_catalog/bindings/image.lm2#L42870)

  **Форма вызова [`glVertexAttrib4Nuiv`](../../docs/core_catalog/bindings/image.lm2#L42870):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4Nuiv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1119) · [LMX adapter: image.lm2:42862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42862) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41229b3d73c8cb59).

  <a id="reading-method-capi_41229b3d73c8cb59"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4NuivARB`](../../docs/core_catalog/bindings/image.lm2#L42877)

  **Форма вызова [`glVertexAttrib4NuivARB`](../../docs/core_catalog/bindings/image.lm2#L42877):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4NuivARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5139) · [LMX adapter: image.lm2:42862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42862) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ba0d6714ca57421).

  <a id="reading-method-capi_0ba0d6714ca57421"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4Nusv`](../../docs/core_catalog/bindings/image.lm2#L43007)

  **Форма вызова [`glVertexAttrib4Nusv`](../../docs/core_catalog/bindings/image.lm2#L43007):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4Nusv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1120) · [LMX adapter: image.lm2:42999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42999) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_afc9dfa3018b4c99).

  <a id="reading-method-capi_afc9dfa3018b4c99"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4NusvARB`](../../docs/core_catalog/bindings/image.lm2#L43014)

  **Форма вызова [`glVertexAttrib4NusvARB`](../../docs/core_catalog/bindings/image.lm2#L43014):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4NusvARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5140) · [LMX adapter: image.lm2:42999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42999) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c4b3e75d5ecee5ce).

  <a id="reading-method-capi_c4b3e75d5ecee5ce"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4bv`](../../docs/core_catalog/bindings/image.lm2#L42024)

  **Форма вызова [`glVertexAttrib4bv`](../../docs/core_catalog/bindings/image.lm2#L42024):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4bv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1121) · [LMX adapter: image.lm2:42002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42002) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_688609fdfef473bb).

  <a id="reading-method-capi_688609fdfef473bb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4bvARB`](../../docs/core_catalog/bindings/image.lm2#L42031)

  **Форма вызова [`glVertexAttrib4bvARB`](../../docs/core_catalog/bindings/image.lm2#L42031):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4bvARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5141) · [LMX adapter: image.lm2:42002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42002) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef35bc3fbf6626b8).

  <a id="reading-method-capi_ef35bc3fbf6626b8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4d`](../../docs/core_catalog/bindings/image.lm2#L30329)

  **Форма вызова [`glVertexAttrib4d`](../../docs/core_catalog/bindings/image.lm2#L30329):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4d(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1122) · [LMX adapter: image.lm2:30319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30319) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_68b72e2d99ded7f0).

  <a id="reading-method-capi_68b72e2d99ded7f0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4dARB`](../../docs/core_catalog/bindings/image.lm2#L30338)

  **Форма вызова [`glVertexAttrib4dARB`](../../docs/core_catalog/bindings/image.lm2#L30338):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4dARB(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:5142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5142) · [LMX adapter: image.lm2:30319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30319) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43ed4acf2a82b508).

  <a id="reading-method-capi_43ed4acf2a82b508"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4dNV`](../../docs/core_catalog/bindings/image.lm2#L30347)

  **Форма вызова [`glVertexAttrib4dNV`](../../docs/core_catalog/bindings/image.lm2#L30347):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4dNV(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:12125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12125) · [LMX adapter: image.lm2:30319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30319) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39ed4de7eaa9bf4d).

  <a id="reading-method-capi_39ed4de7eaa9bf4d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4dv`](../../docs/core_catalog/bindings/image.lm2#L42236)

  **Форма вызова [`glVertexAttrib4dv`](../../docs/core_catalog/bindings/image.lm2#L42236):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4dv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1123) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7782754a9885e08).

  <a id="reading-method-capi_f7782754a9885e08"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4dvARB`](../../docs/core_catalog/bindings/image.lm2#L42243)

  **Форма вызова [`glVertexAttrib4dvARB`](../../docs/core_catalog/bindings/image.lm2#L42243):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4dvARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5143) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02ef13f7cf5548eb).

  <a id="reading-method-capi_02ef13f7cf5548eb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4dvNV`](../../docs/core_catalog/bindings/image.lm2#L42250)

  **Форма вызова [`glVertexAttrib4dvNV`](../../docs/core_catalog/bindings/image.lm2#L42250):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4dvNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:12126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12126) · [LMX adapter: image.lm2:42165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa8910fe9ed6a5d1).

  <a id="reading-method-capi_aa8910fe9ed6a5d1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4f`](../../docs/core_catalog/bindings/image.lm2#L35175)

  **Форма вызова [`glVertexAttrib4f`](../../docs/core_catalog/bindings/image.lm2#L35175):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4f(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1124) · [LMX adapter: image.lm2:35165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a295aa3c17ec308).

  <a id="reading-method-capi_1a295aa3c17ec308"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4fARB`](../../docs/core_catalog/bindings/image.lm2#L35184)

  **Форма вызова [`glVertexAttrib4fARB`](../../docs/core_catalog/bindings/image.lm2#L35184):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4fARB(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:5144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5144) · [LMX adapter: image.lm2:35165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ab1c262e2f9fc2b).

  <a id="reading-method-capi_1ab1c262e2f9fc2b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4fNV`](../../docs/core_catalog/bindings/image.lm2#L35193)

  **Форма вызова [`glVertexAttrib4fNV`](../../docs/core_catalog/bindings/image.lm2#L35193):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4fNV(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:12127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12127) · [LMX adapter: image.lm2:35165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35165) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af21505df52b971b).

  <a id="reading-method-capi_af21505df52b971b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4fv`](../../docs/core_catalog/bindings/image.lm2#L42404)

  **Форма вызова [`glVertexAttrib4fv`](../../docs/core_catalog/bindings/image.lm2#L42404):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4fv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1125) · [LMX adapter: image.lm2:42333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42333) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd3d51c13b805ae3).

  <a id="reading-method-capi_bd3d51c13b805ae3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4fvARB`](../../docs/core_catalog/bindings/image.lm2#L42411)

  **Форма вызова [`glVertexAttrib4fvARB`](../../docs/core_catalog/bindings/image.lm2#L42411):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4fvARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5145) · [LMX adapter: image.lm2:42333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42333) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee575ee5630ba861).

  <a id="reading-method-capi_ee575ee5630ba861"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4fvNV`](../../docs/core_catalog/bindings/image.lm2#L42418)

  **Форма вызова [`glVertexAttrib4fvNV`](../../docs/core_catalog/bindings/image.lm2#L42418):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4fvNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:12128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12128) · [LMX adapter: image.lm2:42333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42333) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5aabf93dfa4d3e1).

  <a id="reading-method-capi_a5aabf93dfa4d3e1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4hNV`](../../docs/core_catalog/bindings/image.lm2#L35359)

  **Форма вызова [`glVertexAttrib4hNV`](../../docs/core_catalog/bindings/image.lm2#L35359):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4hNV(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:10625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10625) · [LMX adapter: image.lm2:35349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35349)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c87caf30978293c9).

  <a id="reading-method-capi_c87caf30978293c9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4hvNV`](../../docs/core_catalog/bindings/image.lm2#L42474)

  **Форма вызова [`glVertexAttrib4hvNV`](../../docs/core_catalog/bindings/image.lm2#L42474):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4hvNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:10626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10626) · [LMX adapter: image.lm2:42449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42449)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9831957447f02d8c).

  <a id="reading-method-capi_9831957447f02d8c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4iv`](../../docs/core_catalog/bindings/image.lm2#L42519)

  **Форма вызова [`glVertexAttrib4iv`](../../docs/core_catalog/bindings/image.lm2#L42519):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4iv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1126) · [LMX adapter: image.lm2:42490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42490) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a0e8e1a9430a4a91).

  <a id="reading-method-capi_a0e8e1a9430a4a91"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4ivARB`](../../docs/core_catalog/bindings/image.lm2#L42526)

  **Форма вызова [`glVertexAttrib4ivARB`](../../docs/core_catalog/bindings/image.lm2#L42526):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4ivARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5146) · [LMX adapter: image.lm2:42490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42490) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3e9051e366ecab6).

  <a id="reading-method-capi_c3e9051e366ecab6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4s`](../../docs/core_catalog/bindings/image.lm2#L38668)

  **Форма вызова [`glVertexAttrib4s`](../../docs/core_catalog/bindings/image.lm2#L38668):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4s(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1127) · [LMX adapter: image.lm2:38658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38658) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b00b79d03202dad).

  <a id="reading-method-capi_6b00b79d03202dad"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4sARB`](../../docs/core_catalog/bindings/image.lm2#L38677)

  **Форма вызова [`glVertexAttrib4sARB`](../../docs/core_catalog/bindings/image.lm2#L38677):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4sARB(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:5147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5147) · [LMX adapter: image.lm2:38658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38658) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9ae241a4eb47a069).

  <a id="reading-method-capi_9ae241a4eb47a069"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4sNV`](../../docs/core_catalog/bindings/image.lm2#L38686)

  **Форма вызова [`glVertexAttrib4sNV`](../../docs/core_catalog/bindings/image.lm2#L38686):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4sNV(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:12129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12129) · [LMX adapter: image.lm2:38658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38658) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f6170417580c042f).

  <a id="reading-method-capi_f6170417580c042f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4sv`](../../docs/core_catalog/bindings/image.lm2#L42752)

  **Форма вызова [`glVertexAttrib4sv`](../../docs/core_catalog/bindings/image.lm2#L42752):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4sv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1128) · [LMX adapter: image.lm2:42667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42667) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48564a58df9de440).

  <a id="reading-method-capi_48564a58df9de440"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4svARB`](../../docs/core_catalog/bindings/image.lm2#L42759)

  **Форма вызова [`glVertexAttrib4svARB`](../../docs/core_catalog/bindings/image.lm2#L42759):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4svARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5148) · [LMX adapter: image.lm2:42667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42667) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c59d2208182bfbb).

  <a id="reading-method-capi_2c59d2208182bfbb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4svNV`](../../docs/core_catalog/bindings/image.lm2#L42766)

  **Форма вызова [`glVertexAttrib4svNV`](../../docs/core_catalog/bindings/image.lm2#L42766):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4svNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:12130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12130) · [LMX adapter: image.lm2:42667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42667) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d4d8e24e53124c1).

  <a id="reading-method-capi_3d4d8e24e53124c1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4ubNV`](../../docs/core_catalog/bindings/image.lm2#L40119)

  **Форма вызова [`glVertexAttrib4ubNV`](../../docs/core_catalog/bindings/image.lm2#L40119):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4ubNV(input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:12131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12131) · [LMX adapter: image.lm2:40091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40091) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32a6b3b0a3d89e03).

  <a id="reading-method-capi_32a6b3b0a3d89e03"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4ubv`](../../docs/core_catalog/bindings/image.lm2#L42818)

  **Форма вызова [`glVertexAttrib4ubv`](../../docs/core_catalog/bindings/image.lm2#L42818):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4ubv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1129) · [LMX adapter: image.lm2:42796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42796) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_542f2908be4ec2d1).

  <a id="reading-method-capi_542f2908be4ec2d1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4ubvARB`](../../docs/core_catalog/bindings/image.lm2#L42825)

  **Форма вызова [`glVertexAttrib4ubvARB`](../../docs/core_catalog/bindings/image.lm2#L42825):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4ubvARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5149) · [LMX adapter: image.lm2:42796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42796) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7065a8c40a6b9155).

  <a id="reading-method-capi_7065a8c40a6b9155"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L42832)

  **Форма вызова [`glVertexAttrib4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L42832):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4ubvNV(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:12132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12132) · [LMX adapter: image.lm2:42796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42796) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_820c5cf3ff832ffd).

  <a id="reading-method-capi_820c5cf3ff832ffd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4uiv`](../../docs/core_catalog/bindings/image.lm2#L42884)

  **Форма вызова [`glVertexAttrib4uiv`](../../docs/core_catalog/bindings/image.lm2#L42884):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4uiv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1130) · [LMX adapter: image.lm2:42862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42862) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_35199165a9d57630).

  <a id="reading-method-capi_35199165a9d57630"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4uivARB`](../../docs/core_catalog/bindings/image.lm2#L42891)

  **Форма вызова [`glVertexAttrib4uivARB`](../../docs/core_catalog/bindings/image.lm2#L42891):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4uivARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5150) · [LMX adapter: image.lm2:42862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42862) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3757b10395be7a8).

  <a id="reading-method-capi_a3757b10395be7a8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4usv`](../../docs/core_catalog/bindings/image.lm2#L43021)

  **Форма вызова [`glVertexAttrib4usv`](../../docs/core_catalog/bindings/image.lm2#L43021):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4usv(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1131) · [LMX adapter: image.lm2:42999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42999) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6eac54dc3871ac68).

  <a id="reading-method-capi_6eac54dc3871ac68"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttrib4usvARB`](../../docs/core_catalog/bindings/image.lm2#L43028)

  **Форма вызова [`glVertexAttrib4usvARB`](../../docs/core_catalog/bindings/image.lm2#L43028):**

  ```lm2
  image.gpu\sdl\glVertexAttrib4usvARB(input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5151) · [LMX adapter: image.lm2:42999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42999) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e23c5a3b5689b6f1).

  <a id="reading-method-capi_e23c5a3b5689b6f1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribP1ui`](../../docs/core_catalog/bindings/image.lm2#L30711)

  **Форма вызова [`glVertexAttribP1ui`](../../docs/core_catalog/bindings/image.lm2#L30711):**

  ```lm2
  image.gpu\sdl\glVertexAttribP1ui(input_index input_type input_normalized input_value)
  ```

  Источник: [SDL_opengl_glext.h:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1888) · [LMX adapter: image.lm2:30695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30695) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2d02ca958afe445d).

  <a id="reading-method-capi_2d02ca958afe445d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribP1uiv`](../../docs/core_catalog/bindings/image.lm2#L30766)

  **Форма вызова [`glVertexAttribP1uiv`](../../docs/core_catalog/bindings/image.lm2#L30766):**

  ```lm2
  image.gpu\sdl\glVertexAttribP1uiv(input_index input_type input_normalized input_value)
  ```

  Источник: [SDL_opengl_glext.h:1889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1889) · [LMX adapter: image.lm2:30755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30755) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1724bc856b347b75).

  <a id="reading-method-capi_1724bc856b347b75"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribP2ui`](../../docs/core_catalog/bindings/image.lm2#L30724)

  **Форма вызова [`glVertexAttribP2ui`](../../docs/core_catalog/bindings/image.lm2#L30724):**

  ```lm2
  image.gpu\sdl\glVertexAttribP2ui(input_index input_type input_normalized input_value)
  ```

  Источник: [SDL_opengl_glext.h:1890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1890) · [LMX adapter: image.lm2:30695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30695) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ae849494354f0d8).

  <a id="reading-method-capi_5ae849494354f0d8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribP2uiv`](../../docs/core_catalog/bindings/image.lm2#L30774)

  **Форма вызова [`glVertexAttribP2uiv`](../../docs/core_catalog/bindings/image.lm2#L30774):**

  ```lm2
  image.gpu\sdl\glVertexAttribP2uiv(input_index input_type input_normalized input_value)
  ```

  Источник: [SDL_opengl_glext.h:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1891) · [LMX adapter: image.lm2:30755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30755) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b2357ec1a3f5154).

  <a id="reading-method-capi_1b2357ec1a3f5154"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribP3ui`](../../docs/core_catalog/bindings/image.lm2#L30737)

  **Форма вызова [`glVertexAttribP3ui`](../../docs/core_catalog/bindings/image.lm2#L30737):**

  ```lm2
  image.gpu\sdl\glVertexAttribP3ui(input_index input_type input_normalized input_value)
  ```

  Источник: [SDL_opengl_glext.h:1892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1892) · [LMX adapter: image.lm2:30695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30695) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46784d77f27cdeaf).

  <a id="reading-method-capi_46784d77f27cdeaf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribP3uiv`](../../docs/core_catalog/bindings/image.lm2#L30782)

  **Форма вызова [`glVertexAttribP3uiv`](../../docs/core_catalog/bindings/image.lm2#L30782):**

  ```lm2
  image.gpu\sdl\glVertexAttribP3uiv(input_index input_type input_normalized input_value)
  ```

  Источник: [SDL_opengl_glext.h:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1893) · [LMX adapter: image.lm2:30755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30755) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88d5f4f742fb5b18).

  <a id="reading-method-capi_88d5f4f742fb5b18"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribP4ui`](../../docs/core_catalog/bindings/image.lm2#L30750)

  **Форма вызова [`glVertexAttribP4ui`](../../docs/core_catalog/bindings/image.lm2#L30750):**

  ```lm2
  image.gpu\sdl\glVertexAttribP4ui(input_index input_type input_normalized input_value)
  ```

  Источник: [SDL_opengl_glext.h:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1894) · [LMX adapter: image.lm2:30695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30695) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e88daf39c00b2519).

  <a id="reading-method-capi_e88daf39c00b2519"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribP4uiv`](../../docs/core_catalog/bindings/image.lm2#L30790)

  **Форма вызова [`glVertexAttribP4uiv`](../../docs/core_catalog/bindings/image.lm2#L30790):**

  ```lm2
  image.gpu\sdl\glVertexAttribP4uiv(input_index input_type input_normalized input_value)
  ```

  Источник: [SDL_opengl_glext.h:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1895) · [LMX adapter: image.lm2:30755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30755) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_808470fea12c0c61).

  <a id="reading-method-capi_808470fea12c0c61"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribParameteriAMD`](../../docs/core_catalog/bindings/image.lm2#L31494)

  **Форма вызова [`glVertexAttribParameteriAMD`](../../docs/core_catalog/bindings/image.lm2#L31494):**

  ```lm2
  image.gpu\sdl\glVertexAttribParameteriAMD(input_index input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5908) · [LMX adapter: image.lm2:31485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31485)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f4b20b4a8c0c780).

  <a id="reading-method-capi_5f4b20b4a8c0c780"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs1dvNV`](../../docs/core_catalog/bindings/image.lm2#L39455)

  **Форма вызова [`glVertexAttribs1dvNV`](../../docs/core_catalog/bindings/image.lm2#L39455):**

  ```lm2
  image.gpu\sdl\glVertexAttribs1dvNV(input_index input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:12133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12133) · [LMX adapter: image.lm2:39446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39446) · [gl.xml:28708](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28708)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_731507ab5aec2c06).

  <a id="reading-method-capi_731507ab5aec2c06"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs1fvNV`](../../docs/core_catalog/bindings/image.lm2#L39592)

  **Форма вызова [`glVertexAttribs1fvNV`](../../docs/core_catalog/bindings/image.lm2#L39592):**

  ```lm2
  image.gpu\sdl\glVertexAttribs1fvNV(input_index input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:12134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12134) · [LMX adapter: image.lm2:39583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39583) · [gl.xml:28715](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28715)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_189485ec894ee3f8).

  <a id="reading-method-capi_189485ec894ee3f8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs1hvNV`](../../docs/core_catalog/bindings/image.lm2#L39640)

  **Форма вызова [`glVertexAttribs1hvNV`](../../docs/core_catalog/bindings/image.lm2#L39640):**

  ```lm2
  image.gpu\sdl\glVertexAttribs1hvNV(input_index input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:10627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10627) · [LMX adapter: image.lm2:39631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39631) · [gl.xml:28722](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28722)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8dd9e0405efe654).

  <a id="reading-method-capi_d8dd9e0405efe654"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs1svNV`](../../docs/core_catalog/bindings/image.lm2#L39735)

  **Форма вызова [`glVertexAttribs1svNV`](../../docs/core_catalog/bindings/image.lm2#L39735):**

  ```lm2
  image.gpu\sdl\glVertexAttribs1svNV(input_index input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:12135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12135) · [LMX adapter: image.lm2:39726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39726) · [gl.xml:28729](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28729)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5078cdcea7f3005a).

  <a id="reading-method-capi_5078cdcea7f3005a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs2dvNV`](../../docs/core_catalog/bindings/image.lm2#L39462)

  **Форма вызова [`glVertexAttribs2dvNV`](../../docs/core_catalog/bindings/image.lm2#L39462):**

  ```lm2
  image.gpu\sdl\glVertexAttribs2dvNV(input_index input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:12136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12136) · [LMX adapter: image.lm2:39446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39446) · [gl.xml:28736](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28736)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8081f206e25f3c8b).

  <a id="reading-method-capi_8081f206e25f3c8b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs2fvNV`](../../docs/core_catalog/bindings/image.lm2#L39599)

  **Форма вызова [`glVertexAttribs2fvNV`](../../docs/core_catalog/bindings/image.lm2#L39599):**

  ```lm2
  image.gpu\sdl\glVertexAttribs2fvNV(input_index input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:12137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12137) · [LMX adapter: image.lm2:39583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39583) · [gl.xml:28743](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28743)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b672b736875f6300).

  <a id="reading-method-capi_b672b736875f6300"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs2hvNV`](../../docs/core_catalog/bindings/image.lm2#L39647)

  **Форма вызова [`glVertexAttribs2hvNV`](../../docs/core_catalog/bindings/image.lm2#L39647):**

  ```lm2
  image.gpu\sdl\glVertexAttribs2hvNV(input_index input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:10628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10628) · [LMX adapter: image.lm2:39631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39631) · [gl.xml:28750](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28750)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9dc66c8ee63d6900).

  <a id="reading-method-capi_9dc66c8ee63d6900"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs2svNV`](../../docs/core_catalog/bindings/image.lm2#L39742)

  **Форма вызова [`glVertexAttribs2svNV`](../../docs/core_catalog/bindings/image.lm2#L39742):**

  ```lm2
  image.gpu\sdl\glVertexAttribs2svNV(input_index input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:12138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12138) · [LMX adapter: image.lm2:39726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39726) · [gl.xml:28757](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28757)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8b034e10597b94f).

  <a id="reading-method-capi_c8b034e10597b94f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs3dvNV`](../../docs/core_catalog/bindings/image.lm2#L39469)

  **Форма вызова [`glVertexAttribs3dvNV`](../../docs/core_catalog/bindings/image.lm2#L39469):**

  ```lm2
  image.gpu\sdl\glVertexAttribs3dvNV(input_index input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:12139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12139) · [LMX adapter: image.lm2:39446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39446) · [gl.xml:28764](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28764)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6026c2c5ea734c53).

  <a id="reading-method-capi_6026c2c5ea734c53"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs3fvNV`](../../docs/core_catalog/bindings/image.lm2#L39606)

  **Форма вызова [`glVertexAttribs3fvNV`](../../docs/core_catalog/bindings/image.lm2#L39606):**

  ```lm2
  image.gpu\sdl\glVertexAttribs3fvNV(input_index input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:12140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12140) · [LMX adapter: image.lm2:39583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39583) · [gl.xml:28771](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28771)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c47a4630410b8ad6).

  <a id="reading-method-capi_c47a4630410b8ad6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs3hvNV`](../../docs/core_catalog/bindings/image.lm2#L39654)

  **Форма вызова [`glVertexAttribs3hvNV`](../../docs/core_catalog/bindings/image.lm2#L39654):**

  ```lm2
  image.gpu\sdl\glVertexAttribs3hvNV(input_index input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:10629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10629) · [LMX adapter: image.lm2:39631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39631) · [gl.xml:28778](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f18aeef3810fa8a).

  <a id="reading-method-capi_2f18aeef3810fa8a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs3svNV`](../../docs/core_catalog/bindings/image.lm2#L39749)

  **Форма вызова [`glVertexAttribs3svNV`](../../docs/core_catalog/bindings/image.lm2#L39749):**

  ```lm2
  image.gpu\sdl\glVertexAttribs3svNV(input_index input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:12141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12141) · [LMX adapter: image.lm2:39726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39726) · [gl.xml:28785](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28785)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05027bbf4979cc58).

  <a id="reading-method-capi_05027bbf4979cc58"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs4dvNV`](../../docs/core_catalog/bindings/image.lm2#L39476)

  **Форма вызова [`glVertexAttribs4dvNV`](../../docs/core_catalog/bindings/image.lm2#L39476):**

  ```lm2
  image.gpu\sdl\glVertexAttribs4dvNV(input_index input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:12142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12142) · [LMX adapter: image.lm2:39446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39446) · [gl.xml:28792](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28792)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f1a26f1b67dc52e).

  <a id="reading-method-capi_1f1a26f1b67dc52e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs4fvNV`](../../docs/core_catalog/bindings/image.lm2#L39613)

  **Форма вызова [`glVertexAttribs4fvNV`](../../docs/core_catalog/bindings/image.lm2#L39613):**

  ```lm2
  image.gpu\sdl\glVertexAttribs4fvNV(input_index input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:12143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12143) · [LMX adapter: image.lm2:39583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39583) · [gl.xml:28799](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28799)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_640863d373e3461e).

  <a id="reading-method-capi_640863d373e3461e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs4hvNV`](../../docs/core_catalog/bindings/image.lm2#L39661)

  **Форма вызова [`glVertexAttribs4hvNV`](../../docs/core_catalog/bindings/image.lm2#L39661):**

  ```lm2
  image.gpu\sdl\glVertexAttribs4hvNV(input_index input_n input_v)
  ```

  Источник: [SDL_opengl_glext.h:10630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10630) · [LMX adapter: image.lm2:39631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39631) · [gl.xml:28806](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28806)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d2a694a3695dee46).

  <a id="reading-method-capi_d2a694a3695dee46"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs4svNV`](../../docs/core_catalog/bindings/image.lm2#L39756)

  **Форма вызова [`glVertexAttribs4svNV`](../../docs/core_catalog/bindings/image.lm2#L39756):**

  ```lm2
  image.gpu\sdl\glVertexAttribs4svNV(input_index input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:12144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12144) · [LMX adapter: image.lm2:39726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39726) · [gl.xml:28813](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28813)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d6f094f71691d360).

  <a id="reading-method-capi_d6f094f71691d360"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexAttribs4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L39770)

  **Форма вызова [`glVertexAttribs4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L39770):**

  ```lm2
  image.gpu\sdl\glVertexAttribs4ubvNV(input_index input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:12145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12145) · [LMX adapter: image.lm2:39761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39761) · [gl.xml:28820](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28820)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f9ff61bac9a835d).

  <a id="reading-method-capi_9f9ff61bac9a835d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-vertices-vertex"></a>
### Координаты вершин

**Аргументы**

Packed-формы `*P*ui` передают один `uint`, `*P*uiv` — его адрес; `type` задаёт упаковку.

| Параметры | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w`, `coords` | Координаты вершины отдельными компонентами или массивом; w — однородная координата. |
| `stream` | Номер вершинного потока расширения. |
| `count`, `type`, `pname`, `param`, `value`, `weight` | Вид примитива, число/тип значений и параметры смешивания вершин; weight задаёт вес. |

- [`image.gpu\glVertexBlendARB`](../../docs/core_catalog/bindings/image.lm2#L7696)

  **Форма вызова [`glVertexBlendARB`](../../docs/core_catalog/bindings/image.lm2#L7696):**

  ```lm2
  image.gpu\sdl\glVertexBlendARB(input_count)
  ```

  <a id="worked-capi_fa0c19e3591e8f02"></a>
  **Пример на LMX · `glVertexBlendARB`**

  Посчитаем вызовы `glVertexBlendARB` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glVertexBlendARB(count)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:4989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4989) · [LMX adapter: image.lm2:7691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7691) · [gl.xml:28832](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28832)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa0c19e3591e8f02).

  <a id="reading-method-capi_fa0c19e3591e8f02"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexBlendEnvfATI`](../../docs/core_catalog/bindings/image.lm2#L17670)

  **Форма вызова [`glVertexBlendEnvfATI`](../../docs/core_catalog/bindings/image.lm2#L17670):**

  ```lm2
  image.gpu\sdl\glVertexBlendEnvfATI(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:6763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6763) · [LMX adapter: image.lm2:17605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17605) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_34661806adb998f4).

  <a id="reading-method-capi_34661806adb998f4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexBlendEnviATI`](../../docs/core_catalog/bindings/image.lm2#L18170)

  **Форма вызова [`glVertexBlendEnviATI`](../../docs/core_catalog/bindings/image.lm2#L18170):**

  ```lm2
  image.gpu\sdl\glVertexBlendEnviATI(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:6762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6762) · [LMX adapter: image.lm2:18101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18101) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2de1400c05fa8f5d).

  <a id="reading-method-capi_2de1400c05fa8f5d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexP2ui`](../../docs/core_catalog/bindings/image.lm2#L22620)

  **Форма вызова [`glVertexP2ui`](../../docs/core_catalog/bindings/image.lm2#L22620):**

  ```lm2
  image.gpu\sdl\glVertexP2ui(input_type input_value)
  ```

  Источник: [SDL_opengl_glext.h:1896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1896) · [LMX adapter: image.lm2:22613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22613) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b4eddd21a2ff97b).

  <a id="reading-method-capi_4b4eddd21a2ff97b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexP2uiv`](../../docs/core_catalog/bindings/image.lm2#L25981)

  **Форма вызова [`glVertexP2uiv`](../../docs/core_catalog/bindings/image.lm2#L25981):**

  ```lm2
  image.gpu\sdl\glVertexP2uiv(input_type input_value)
  ```

  Источник: [SDL_opengl_glext.h:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1897) · [LMX adapter: image.lm2:25974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25974) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90216a4ee68ed7a9).

  <a id="reading-method-capi_90216a4ee68ed7a9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexP3ui`](../../docs/core_catalog/bindings/image.lm2#L22626)

  **Форма вызова [`glVertexP3ui`](../../docs/core_catalog/bindings/image.lm2#L22626):**

  ```lm2
  image.gpu\sdl\glVertexP3ui(input_type input_value)
  ```

  Источник: [SDL_opengl_glext.h:1898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1898) · [LMX adapter: image.lm2:22613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22613) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24c7b060562e3229).

  <a id="reading-method-capi_24c7b060562e3229"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25987)

  **Форма вызова [`glVertexP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25987):**

  ```lm2
  image.gpu\sdl\glVertexP3uiv(input_type input_value)
  ```

  Источник: [SDL_opengl_glext.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1899) · [LMX adapter: image.lm2:25974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25974) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55d949561b9aed67).

  <a id="reading-method-capi_55d949561b9aed67"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexP4ui`](../../docs/core_catalog/bindings/image.lm2#L22632)

  **Форма вызова [`glVertexP4ui`](../../docs/core_catalog/bindings/image.lm2#L22632):**

  ```lm2
  image.gpu\sdl\glVertexP4ui(input_type input_value)
  ```

  Источник: [SDL_opengl_glext.h:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1900) · [LMX adapter: image.lm2:22613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22613) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb47ef53ef2c8aca).

  <a id="reading-method-capi_fb47ef53ef2c8aca"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexP4uiv`](../../docs/core_catalog/bindings/image.lm2#L25993)

  **Форма вызова [`glVertexP4uiv`](../../docs/core_catalog/bindings/image.lm2#L25993):**

  ```lm2
  image.gpu\sdl\glVertexP4uiv(input_type input_value)
  ```

  Источник: [SDL_opengl_glext.h:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1901) · [LMX adapter: image.lm2:25974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25974) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_757b6baa13366a88).

  <a id="reading-method-capi_757b6baa13366a88"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream1dATI`](../../docs/core_catalog/bindings/image.lm2#L12426)

  **Форма вызова [`glVertexStream1dATI`](../../docs/core_catalog/bindings/image.lm2#L12426):**

  ```lm2
  image.gpu\sdl\glVertexStream1dATI(input_stream input_x)
  ```

  Источник: [SDL_opengl_glext.h:6725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6725) · [LMX adapter: image.lm2:12419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12419) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_147379ed564b9e2a).

  <a id="reading-method-capi_147379ed564b9e2a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream1dvATI`](../../docs/core_catalog/bindings/image.lm2#L24983)

  **Форма вызова [`glVertexStream1dvATI`](../../docs/core_catalog/bindings/image.lm2#L24983):**

  ```lm2
  image.gpu\sdl\glVertexStream1dvATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6726) · [LMX adapter: image.lm2:24970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24970) · [gl.xml:28917](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28917)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_33a330b7fc8baa10).

  <a id="reading-method-capi_33a330b7fc8baa10"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream1fATI`](../../docs/core_catalog/bindings/image.lm2#L17732)

  **Форма вызова [`glVertexStream1fATI`](../../docs/core_catalog/bindings/image.lm2#L17732):**

  ```lm2
  image.gpu\sdl\glVertexStream1fATI(input_stream input_x)
  ```

  Источник: [SDL_opengl_glext.h:6723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6723) · [LMX adapter: image.lm2:17725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17725) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e2a14f757f633ce).

  <a id="reading-method-capi_5e2a14f757f633ce"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream1fvATI`](../../docs/core_catalog/bindings/image.lm2#L25351)

  **Форма вызова [`glVertexStream1fvATI`](../../docs/core_catalog/bindings/image.lm2#L25351):**

  ```lm2
  image.gpu\sdl\glVertexStream1fvATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6724) · [LMX adapter: image.lm2:25338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25338) · [gl.xml:28927](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28927)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e6b633b01f47565).

  <a id="reading-method-capi_9e6b633b01f47565"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream1iATI`](../../docs/core_catalog/bindings/image.lm2#L18268)

  **Форма вызова [`glVertexStream1iATI`](../../docs/core_catalog/bindings/image.lm2#L18268):**

  ```lm2
  image.gpu\sdl\glVertexStream1iATI(input_stream input_x)
  ```

  Источник: [SDL_opengl_glext.h:6721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6721) · [LMX adapter: image.lm2:18261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18261) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cac00abe8f15849e).

  <a id="reading-method-capi_cac00abe8f15849e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream1ivATI`](../../docs/core_catalog/bindings/image.lm2#L25570)

  **Форма вызова [`glVertexStream1ivATI`](../../docs/core_catalog/bindings/image.lm2#L25570):**

  ```lm2
  image.gpu\sdl\glVertexStream1ivATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6722) · [LMX adapter: image.lm2:25557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25557) · [gl.xml:28937](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28937)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee8a051c7bddf0bc).

  <a id="reading-method-capi_ee8a051c7bddf0bc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream1sATI`](../../docs/core_catalog/bindings/image.lm2#L20503)

  **Форма вызова [`glVertexStream1sATI`](../../docs/core_catalog/bindings/image.lm2#L20503):**

  ```lm2
  image.gpu\sdl\glVertexStream1sATI(input_stream input_x)
  ```

  Источник: [SDL_opengl_glext.h:6719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6719) · [LMX adapter: image.lm2:20496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20496) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_caaefbb2fe393bc0).

  <a id="reading-method-capi_caaefbb2fe393bc0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream1svATI`](../../docs/core_catalog/bindings/image.lm2#L25726)

  **Форма вызова [`glVertexStream1svATI`](../../docs/core_catalog/bindings/image.lm2#L25726):**

  ```lm2
  image.gpu\sdl\glVertexStream1svATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6720) · [LMX adapter: image.lm2:25713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25713) · [gl.xml:28947](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28947)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d368c64f8b7494f).

  <a id="reading-method-capi_9d368c64f8b7494f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream2dATI`](../../docs/core_catalog/bindings/image.lm2#L12462)

  **Форма вызова [`glVertexStream2dATI`](../../docs/core_catalog/bindings/image.lm2#L12462):**

  ```lm2
  image.gpu\sdl\glVertexStream2dATI(input_stream input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:6733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6733) · [LMX adapter: image.lm2:12454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12454) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0f99e3718a1e8431).

  <a id="reading-method-capi_0f99e3718a1e8431"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream2dvATI`](../../docs/core_catalog/bindings/image.lm2#L24989)

  **Форма вызова [`glVertexStream2dvATI`](../../docs/core_catalog/bindings/image.lm2#L24989):**

  ```lm2
  image.gpu\sdl\glVertexStream2dvATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6734) · [LMX adapter: image.lm2:24970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24970) · [gl.xml:28958](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28958)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ae559a4200e9355).

  <a id="reading-method-capi_6ae559a4200e9355"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream2fATI`](../../docs/core_catalog/bindings/image.lm2#L17768)

  **Форма вызова [`glVertexStream2fATI`](../../docs/core_catalog/bindings/image.lm2#L17768):**

  ```lm2
  image.gpu\sdl\glVertexStream2fATI(input_stream input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:6731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6731) · [LMX adapter: image.lm2:17760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17760) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8cb17afa71ca1615).

  <a id="reading-method-capi_8cb17afa71ca1615"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream2fvATI`](../../docs/core_catalog/bindings/image.lm2#L25357)

  **Форма вызова [`glVertexStream2fvATI`](../../docs/core_catalog/bindings/image.lm2#L25357):**

  ```lm2
  image.gpu\sdl\glVertexStream2fvATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6732) · [LMX adapter: image.lm2:25338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25338) · [gl.xml:28969](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28969)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9ae84d12280ab14).

  <a id="reading-method-capi_d9ae84d12280ab14"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream2iATI`](../../docs/core_catalog/bindings/image.lm2#L18930)

  **Форма вызова [`glVertexStream2iATI`](../../docs/core_catalog/bindings/image.lm2#L18930):**

  ```lm2
  image.gpu\sdl\glVertexStream2iATI(input_stream input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:6729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6729) · [LMX adapter: image.lm2:18922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18922) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ca21d2edac77673).

  <a id="reading-method-capi_8ca21d2edac77673"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream2ivATI`](../../docs/core_catalog/bindings/image.lm2#L25576)

  **Форма вызова [`glVertexStream2ivATI`](../../docs/core_catalog/bindings/image.lm2#L25576):**

  ```lm2
  image.gpu\sdl\glVertexStream2ivATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6730) · [LMX adapter: image.lm2:25557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25557) · [gl.xml:28980](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28980)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd2bff65b2b0850f).

  <a id="reading-method-capi_bd2bff65b2b0850f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream2sATI`](../../docs/core_catalog/bindings/image.lm2#L20539)

  **Форма вызова [`glVertexStream2sATI`](../../docs/core_catalog/bindings/image.lm2#L20539):**

  ```lm2
  image.gpu\sdl\glVertexStream2sATI(input_stream input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:6727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6727) · [LMX adapter: image.lm2:20531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20531) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3798cbe151621a76).

  <a id="reading-method-capi_3798cbe151621a76"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream2svATI`](../../docs/core_catalog/bindings/image.lm2#L25732)

  **Форма вызова [`glVertexStream2svATI`](../../docs/core_catalog/bindings/image.lm2#L25732):**

  ```lm2
  image.gpu\sdl\glVertexStream2svATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6728) · [LMX adapter: image.lm2:25713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25713) · [gl.xml:28991](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L28991)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b489a149ba1c4791).

  <a id="reading-method-capi_b489a149ba1c4791"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L12537)

  **Форма вызова [`glVertexStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L12537):**

  ```lm2
  image.gpu\sdl\glVertexStream3dATI(input_stream input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:6741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6741) · [LMX adapter: image.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12528) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4a627b7e36bba0fa).

  <a id="reading-method-capi_4a627b7e36bba0fa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L24995)

  **Форма вызова [`glVertexStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L24995):**

  ```lm2
  image.gpu\sdl\glVertexStream3dvATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6742) · [LMX adapter: image.lm2:24970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24970) · [gl.xml:29003](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29003)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_96b3a13459312cc9).

  <a id="reading-method-capi_96b3a13459312cc9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L17843)

  **Форма вызова [`glVertexStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L17843):**

  ```lm2
  image.gpu\sdl\glVertexStream3fATI(input_stream input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:6739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6739) · [LMX adapter: image.lm2:17834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17834) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b36f04cdccff4cd9).

  <a id="reading-method-capi_b36f04cdccff4cd9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L25363)

  **Форма вызова [`glVertexStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L25363):**

  ```lm2
  image.gpu\sdl\glVertexStream3fvATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6740) · [LMX adapter: image.lm2:25338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25338) · [gl.xml:29015](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29015)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e08af9983575b798).

  <a id="reading-method-capi_e08af9983575b798"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L18984)

  **Форма вызова [`glVertexStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L18984):**

  ```lm2
  image.gpu\sdl\glVertexStream3iATI(input_stream input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:6737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6737) · [LMX adapter: image.lm2:18975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18975) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_df173f396283bdf4).

  <a id="reading-method-capi_df173f396283bdf4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L25582)

  **Форма вызова [`glVertexStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L25582):**

  ```lm2
  image.gpu\sdl\glVertexStream3ivATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6738) · [LMX adapter: image.lm2:25557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25557) · [gl.xml:29027](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29027)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cedfabbe04915480).

  <a id="reading-method-capi_cedfabbe04915480"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L20593)

  **Форма вызова [`glVertexStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L20593):**

  ```lm2
  image.gpu\sdl\glVertexStream3sATI(input_stream input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:6735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6735) · [LMX adapter: image.lm2:20584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20584) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c6877ee6f9f6b7e7).

  <a id="reading-method-capi_c6877ee6f9f6b7e7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L25738)

  **Форма вызова [`glVertexStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L25738):**

  ```lm2
  image.gpu\sdl\glVertexStream3svATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6736) · [LMX adapter: image.lm2:25713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25713) · [gl.xml:29039](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29039)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13874c8a46378746).

  <a id="reading-method-capi_13874c8a46378746"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream4dATI`](../../docs/core_catalog/bindings/image.lm2#L12597)

  **Форма вызова [`glVertexStream4dATI`](../../docs/core_catalog/bindings/image.lm2#L12597):**

  ```lm2
  image.gpu\sdl\glVertexStream4dATI(input_stream input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:6749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6749) · [LMX adapter: image.lm2:12587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12587) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e4d550562ab4cdf7).

  <a id="reading-method-capi_e4d550562ab4cdf7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream4dvATI`](../../docs/core_catalog/bindings/image.lm2#L25001)

  **Форма вызова [`glVertexStream4dvATI`](../../docs/core_catalog/bindings/image.lm2#L25001):**

  ```lm2
  image.gpu\sdl\glVertexStream4dvATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6750) · [LMX adapter: image.lm2:24970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24970) · [gl.xml:29052](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29052)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_21cfd27b4fa264d7).

  <a id="reading-method-capi_21cfd27b4fa264d7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream4fATI`](../../docs/core_catalog/bindings/image.lm2#L17903)

  **Форма вызова [`glVertexStream4fATI`](../../docs/core_catalog/bindings/image.lm2#L17903):**

  ```lm2
  image.gpu\sdl\glVertexStream4fATI(input_stream input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:6747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6747) · [LMX adapter: image.lm2:17893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17893) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3935f039a2748d29).

  <a id="reading-method-capi_3935f039a2748d29"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream4fvATI`](../../docs/core_catalog/bindings/image.lm2#L25369)

  **Форма вызова [`glVertexStream4fvATI`](../../docs/core_catalog/bindings/image.lm2#L25369):**

  ```lm2
  image.gpu\sdl\glVertexStream4fvATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6748) · [LMX adapter: image.lm2:25338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25338) · [gl.xml:29065](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43e76d193b13b55d).

  <a id="reading-method-capi_43e76d193b13b55d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream4iATI`](../../docs/core_catalog/bindings/image.lm2#L19045)

  **Форма вызова [`glVertexStream4iATI`](../../docs/core_catalog/bindings/image.lm2#L19045):**

  ```lm2
  image.gpu\sdl\glVertexStream4iATI(input_stream input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:6745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6745) · [LMX adapter: image.lm2:19035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19035) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c31aae4eba97cf8).

  <a id="reading-method-capi_6c31aae4eba97cf8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream4ivATI`](../../docs/core_catalog/bindings/image.lm2#L25588)

  **Форма вызова [`glVertexStream4ivATI`](../../docs/core_catalog/bindings/image.lm2#L25588):**

  ```lm2
  image.gpu\sdl\glVertexStream4ivATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6746) · [LMX adapter: image.lm2:25557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25557) · [gl.xml:29078](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29078)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4992637ed9259b77).

  <a id="reading-method-capi_4992637ed9259b77"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream4sATI`](../../docs/core_catalog/bindings/image.lm2#L20639)

  **Форма вызова [`glVertexStream4sATI`](../../docs/core_catalog/bindings/image.lm2#L20639):**

  ```lm2
  image.gpu\sdl\glVertexStream4sATI(input_stream input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:6743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6743) · [LMX adapter: image.lm2:20629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20629) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7cc63dfd99e3f7a5).

  <a id="reading-method-capi_7cc63dfd99e3f7a5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexStream4svATI`](../../docs/core_catalog/bindings/image.lm2#L25744)

  **Форма вызова [`glVertexStream4svATI`](../../docs/core_catalog/bindings/image.lm2#L25744):**

  ```lm2
  image.gpu\sdl\glVertexStream4svATI(input_stream input_coords)
  ```

  Источник: [SDL_opengl_glext.h:6744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6744) · [LMX adapter: image.lm2:25713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25713) · [gl.xml:29091](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29091)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5832738092d79560).

  <a id="reading-method-capi_5832738092d79560"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexWeightfEXT`](../../docs/core_catalog/bindings/image.lm2#L7305)

  **Форма вызова [`glVertexWeightfEXT`](../../docs/core_catalog/bindings/image.lm2#L7305):**

  ```lm2
  image.gpu\sdl\glVertexWeightfEXT(input_weight)
  ```

  Источник: [SDL_opengl_glext.h:9349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9349) · [LMX adapter: image.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7300) · [gl.xml:29103](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_62adaad5a4a17d18).

  <a id="reading-method-capi_62adaad5a4a17d18"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexWeightfvEXT`](../../docs/core_catalog/bindings/image.lm2#L47579)

  **Форма вызова [`glVertexWeightfvEXT`](../../docs/core_catalog/bindings/image.lm2#L47579):**

  ```lm2
  image.gpu\sdl\glVertexWeightfvEXT(input_weight)
  ```

  Источник: [SDL_opengl_glext.h:9350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9350) · [LMX adapter: image.lm2:47574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47574) · [gl.xml:29108](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29108)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2da92da8ed474c25).

  <a id="reading-method-capi_2da92da8ed474c25"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexWeighthNV`](../../docs/core_catalog/bindings/image.lm2#L7575)

  **Форма вызова [`glVertexWeighthNV`](../../docs/core_catalog/bindings/image.lm2#L7575):**

  ```lm2
  image.gpu\sdl\glVertexWeighthNV(input_weight)
  ```

  Источник: [SDL_opengl_glext.h:10617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10617) · [LMX adapter: image.lm2:7570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7570) · [gl.xml:29113](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29113)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f384793963be938).

  <a id="reading-method-capi_1f384793963be938"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexWeighthvNV`](../../docs/core_catalog/bindings/image.lm2#L47657)

  **Форма вызова [`glVertexWeighthvNV`](../../docs/core_catalog/bindings/image.lm2#L47657):**

  ```lm2
  image.gpu\sdl\glVertexWeighthvNV(input_weight)
  ```

  Источник: [SDL_opengl_glext.h:10618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10618) · [LMX adapter: image.lm2:47652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47652) · [gl.xml:29118](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29118)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4660e0b902d1fa63).

  <a id="reading-method-capi_4660e0b902d1fa63"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-vertices-weights"></a>
### Весовые коэффициенты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `weights`, `size` | Массив весов смешивания и число его элементов. |

- [`image.gpu\glWeightbvARB`](../../docs/core_catalog/bindings/image.lm2#L28154)

  **Форма вызова [`glWeightbvARB`](../../docs/core_catalog/bindings/image.lm2#L28154):**

  ```lm2
  image.gpu\sdl\glWeightbvARB(input_size input_weights)
  ```

  <a id="worked-capi_a06cc3a4884f19b2"></a>
  **Пример на LMX · `glWeightbvARB`**

  Посчитаем вызовы `glWeightbvARB` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glWeightbvARB(size weights)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:4980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4980) · [LMX adapter: image.lm2:28147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28147) · [gl.xml:29285](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29285)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a06cc3a4884f19b2).

  <a id="reading-method-capi_a06cc3a4884f19b2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWeightdvARB`](../../docs/core_catalog/bindings/image.lm2#L28234)

  **Форма вызова [`glWeightdvARB`](../../docs/core_catalog/bindings/image.lm2#L28234):**

  ```lm2
  image.gpu\sdl\glWeightdvARB(input_size input_weights)
  ```

  Источник: [SDL_opengl_glext.h:4984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4984) · [LMX adapter: image.lm2:28227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28227) · [gl.xml:29291](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d6ab724c0ec9c7fa).

  <a id="reading-method-capi_d6ab724c0ec9c7fa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWeightfvARB`](../../docs/core_catalog/bindings/image.lm2#L28260)

  **Форма вызова [`glWeightfvARB`](../../docs/core_catalog/bindings/image.lm2#L28260):**

  ```lm2
  image.gpu\sdl\glWeightfvARB(input_size input_weights)
  ```

  Источник: [SDL_opengl_glext.h:4983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4983) · [LMX adapter: image.lm2:28253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28253) · [gl.xml:29297](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29297)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c4cfbe2a8548b77).

  <a id="reading-method-capi_7c4cfbe2a8548b77"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWeightivARB`](../../docs/core_catalog/bindings/image.lm2#L28272)

  **Форма вызова [`glWeightivARB`](../../docs/core_catalog/bindings/image.lm2#L28272):**

  ```lm2
  image.gpu\sdl\glWeightivARB(input_size input_weights)
  ```

  Источник: [SDL_opengl_glext.h:4982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4982) · [LMX adapter: image.lm2:28265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28265) · [gl.xml:29303](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1df52a9252740aad).

  <a id="reading-method-capi_1df52a9252740aad"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWeightsvARB`](../../docs/core_catalog/bindings/image.lm2#L28284)

  **Форма вызова [`glWeightsvARB`](../../docs/core_catalog/bindings/image.lm2#L28284):**

  ```lm2
  image.gpu\sdl\glWeightsvARB(input_size input_weights)
  ```

  Источник: [SDL_opengl_glext.h:4981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4981) · [LMX adapter: image.lm2:28277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28277) · [gl.xml:29309](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29309)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ced34690980e8a8).

  <a id="reading-method-capi_1ced34690980e8a8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWeightubvARB`](../../docs/core_catalog/bindings/image.lm2#L28307)

  **Форма вызова [`glWeightubvARB`](../../docs/core_catalog/bindings/image.lm2#L28307):**

  ```lm2
  image.gpu\sdl\glWeightubvARB(input_size input_weights)
  ```

  Источник: [SDL_opengl_glext.h:4985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4985) · [LMX adapter: image.lm2:28300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28300) · [gl.xml:29315](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29315)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ac4e2f719fcc10dd).

  <a id="reading-method-capi_ac4e2f719fcc10dd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWeightuivARB`](../../docs/core_catalog/bindings/image.lm2#L28330)

  **Форма вызова [`glWeightuivARB`](../../docs/core_catalog/bindings/image.lm2#L28330):**

  ```lm2
  image.gpu\sdl\glWeightuivARB(input_size input_weights)
  ```

  Источник: [SDL_opengl_glext.h:4987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4987) · [LMX adapter: image.lm2:28323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28323) · [gl.xml:29321](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29321)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_310273224d865d99).

  <a id="reading-method-capi_310273224d865d99"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWeightusvARB`](../../docs/core_catalog/bindings/image.lm2#L28353)

  **Форма вызова [`glWeightusvARB`](../../docs/core_catalog/bindings/image.lm2#L28353):**

  ```lm2
  image.gpu\sdl\glWeightusvARB(input_size input_weights)
  ```

  Источник: [SDL_opengl_glext.h:4986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4986) · [LMX adapter: image.lm2:28346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28346) · [gl.xml:29327](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29327)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f23ac9ae27c0dd6).

  <a id="reading-method-capi_7f23ac9ae27c0dd6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
