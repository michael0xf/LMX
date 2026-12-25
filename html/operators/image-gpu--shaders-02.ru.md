# Шейдеры, программы и uniform — 2

Шейдеры, программы и uniform — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image.gpu`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-shaders"></a>
## Шейдеры, программы и uniform

Шейдер описывает одну стадию вычислений, программа объединяет стадии. Uniform передаёт небольшие общие параметры: числа, векторы и матрицы. Сначала подготовьте программу, затем получите нужные параметры и задайте их значения.

Параметры кадра можно подготовить в обычной структуре LMX. Здесь заданы прозрачность и единичная матрица 4 × 4; передача в uniform использует соответствующую раскладку шейдера.

```lmx
FrameParameters:
    opacity :float 0.75
    transform :[4][4]float [[1.0 0.0 0.0 0.0] [0.0 1.0 0.0 0.0] [0.0 0.0 1.0 0.0] [0.0 0.0 0.0 1.0]]
```

<a id="family-shaders-lifetime"></a>
### Создание и компиляция

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `shader`, `shaderObj`, `shaders`, `shd` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `desc` | Стадия shader и описание создаваемого объекта: исходный код/байткод, точка входа и ресурсы. |
| `string`, `count`, `length`, `binary`, `binaryFormat` | Массив строк исходника и их длины либо бинарный код с длиной и форматом. count у ShaderSource — число строк, у ShaderBinary — число shader-объектов. |

- [`image.gpu\glReleaseShaderCompiler`](../../docs/core_catalog/bindings/image.lm2#L46136)

  **Форма вызова [`glReleaseShaderCompiler`](../../docs/core_catalog/bindings/image.lm2#L46136):**

  ```lm2
  image.gpu\sdl\glReleaseShaderCompiler()
  ```

  Источник: [SDL_opengl_glext.h:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2230) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4a7e5c217428b3ed).

  <a id="reading-method-capi_4a7e5c217428b3ed"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glShaderBinary`](../../docs/core_catalog/bindings/image.lm2#L29553)

  **Форма вызова [`glShaderBinary`](../../docs/core_catalog/bindings/image.lm2#L29553):**

  ```lm2
  image.gpu\sdl\glShaderBinary(input_count input_shaders input_binaryFormat input_binary input_length)
  ```

  Источник: [SDL_opengl_glext.h:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2231) · [LMX adapter: image.lm2:29539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29539) · [glShaderBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glShaderBinary.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b5d0ae857aa282c).

  <a id="reading-method-capi_1b5d0ae857aa282c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glShaderSource`](../../docs/core_catalog/bindings/image.lm2#L39420)

  **Форма вызова [`glShaderSource`](../../docs/core_catalog/bindings/image.lm2#L39420):**

  ```lm2
  image.gpu\sdl\glShaderSource(input_shader input_count input_string input_length)
  ```

  Источник: [SDL_opengl_glext.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1074) · [LMX adapter: image.lm2:39409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39409) · [gl.xml:23468](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23468)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d35f8340d43c7f7).

  <a id="reading-method-capi_1d35f8340d43c7f7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L26212)

  **Форма вызова [`glShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L26212):**

  ```lm2
  image.gpu\sdl\glShaderSourceARB(input_shaderObj input_count input_string input_length)
  ```

  Источник: [SDL_opengl_glext.h:4454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4454) · [LMX adapter: image.lm2:26201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26201) · [gl.xml:23475](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23475)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e40bf5493f95cb3c).

  <a id="reading-method-capi_e40bf5493f95cb3c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_alloc_shader`](../../docs/core_catalog/bindings/image.lm2#L56115)

  **Форма вызова [`sg_alloc_shader`](../../docs/core_catalog/bindings/image.lm2#L56115):**

  ```lm2
  image.gpu\sokol\sg_alloc_shader()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28936) · [LMX adapter: image.lm2:56110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56110)

  Источник: [sokol_gfx.h:6394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6394) · [LMX adapter: image.lm2:56110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56110)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7782fbd68a4798e7).

  <a id="reading-method-capi_7782fbd68a4798e7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_dealloc_shader`](../../docs/core_catalog/bindings/image.lm2#L57597)

  **Форма вызова [`sg_dealloc_shader`](../../docs/core_catalog/bindings/image.lm2#L57597):**

  ```lm2
  image.gpu\sokol\sg_dealloc_shader(input_shd)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28996) · [LMX adapter: image.lm2:57593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57593)

  Источник: [sokol_gfx.h:6400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6400) · [LMX adapter: image.lm2:57593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57593)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_cb5d62c61610ace1).

  <a id="reading-method-capi_cb5d62c61610ace1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_destroy_shader`](../../docs/core_catalog/bindings/image.lm2#L57602)

  **Форма вызова [`sg_destroy_shader`](../../docs/core_catalog/bindings/image.lm2#L57602):**

  ```lm2
  image.gpu\sokol\sg_destroy_shader(input_shd)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29473) · [LMX adapter: image.lm2:57593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57593)

  Источник: [sokol_gfx.h:6306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6306) · [LMX adapter: image.lm2:57593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57593)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8dde7e5d47f86f55).

  <a id="reading-method-capi_8dde7e5d47f86f55"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_fail_shader`](../../docs/core_catalog/bindings/image.lm2#L57607)

  **Форма вызова [`sg_fail_shader`](../../docs/core_catalog/bindings/image.lm2#L57607):**

  ```lm2
  image.gpu\sokol\sg_fail_shader(input_shd)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29254) · [LMX adapter: image.lm2:57593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57593)

  Источник: [sokol_gfx.h:6418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6418) · [LMX adapter: image.lm2:57593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57593)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_28c9d4493e8c0fb7).

  <a id="reading-method-capi_28c9d4493e8c0fb7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_init_shader`](../../docs/core_catalog/bindings/image.lm2#L55441)

  **Форма вызова [`sg_init_shader`](../../docs/core_catalog/bindings/image.lm2#L55441):**

  ```lm2
  image.gpu\sokol\sg_init_shader(input_shd input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29083) · [LMX adapter: image.lm2:55435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55435)

  Источник: [sokol_gfx.h:6406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6406) · [LMX adapter: image.lm2:55435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55435)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_37749d756578ae63).

  <a id="reading-method-capi_37749d756578ae63"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_make_shader`](../../docs/core_catalog/bindings/image.lm2#L56712)

  **Форма вызова [`sg_make_shader`](../../docs/core_catalog/bindings/image.lm2#L56712):**

  ```lm2
  image.gpu\sokol\sg_make_shader(input_desc)
  ```

  <a id="worked-capi_85ba67e1db2b469a"></a>
  **Пример на LMX · `sg_make_shader`**

  Соберём входные данные для `sg_make_shader` в одном описании метода.

  ```lm2
  ReadSgMakeShader:
      const: desc :@image.gpu\sokol\sg_shader_desc
      return: image.gpu\sokol\sg_shader
      run:
          return: image.gpu\sokol\sg_make_shader(desc)
  ```

  При вызове `run` получим значение типа `sg_shader`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [sokol_gfx.h:29380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29380) · [LMX adapter: image.lm2:56707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56707)

  Источник: [sokol_gfx.h:6300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6300) · [LMX adapter: image.lm2:56707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56707)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_85ba67e1db2b469a).

  <a id="reading-method-capi_85ba67e1db2b469a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_uninit_shader`](../../docs/core_catalog/bindings/image.lm2#L57612)

  **Форма вызова [`sg_uninit_shader`](../../docs/core_catalog/bindings/image.lm2#L57612):**

  ```lm2
  image.gpu\sokol\sg_uninit_shader(input_shd)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29173) · [LMX adapter: image.lm2:57593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57593)

  Источник: [sokol_gfx.h:6412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6412) · [LMX adapter: image.lm2:57593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57593)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e33ca8d1e706e454).

  <a id="reading-method-capi_e33ca8d1e706e454"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-shaders-link"></a>
### Связывание стадий и выбор программы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `program`, `programObj`, `pipeline` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `stages`, `type` | Маска стадий pipeline или тип подключаемой стадии/ресурса. |
| `uniformBlockIndex`, `uniformBlockBinding`, `storageBlockIndex`, `storageBlockBinding` | Индекс/имя блока параметров и номер привязки его буфера. Uniform- и storage-блоки имеют отдельные привязки. |
| `op`, `arg1`, `arg2`, `arg3` | Операция расширения shader-assembly и идентификаторы её операндов; Rep выбирает компонент, Mod — преобразование операнда. |
| `res` | Регистр результата и маска/модификатор записи, номер цветовой константы либо слот ресурса. |

- [`image.gpu\glShaderOp1EXT`](../../docs/core_catalog/bindings/image.lm2#L23295)

  **Форма вызова [`glShaderOp1EXT`](../../docs/core_catalog/bindings/image.lm2#L23295):**

  ```lm2
  image.gpu\sdl\glShaderOp1EXT(input_op input_res input_arg1)
  ```

  Источник: [SDL_opengl_glext.h:9290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9290) · [LMX adapter: image.lm2:23287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23287) · [gl.xml:23447](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46fed150fa6b3e2c).

  <a id="reading-method-capi_46fed150fa6b3e2c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glShaderOp2EXT`](../../docs/core_catalog/bindings/image.lm2#L23650)

  **Форма вызова [`glShaderOp2EXT`](../../docs/core_catalog/bindings/image.lm2#L23650):**

  ```lm2
  image.gpu\sdl\glShaderOp2EXT(input_op input_res input_arg1 input_arg2)
  ```

  Источник: [SDL_opengl_glext.h:9291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9291) · [LMX adapter: image.lm2:23641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23641) · [gl.xml:23453](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23453)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51e27a8a6bfbccdd).

  <a id="reading-method-capi_51e27a8a6bfbccdd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glShaderOp3EXT`](../../docs/core_catalog/bindings/image.lm2#L23665)

  **Форма вызова [`glShaderOp3EXT`](../../docs/core_catalog/bindings/image.lm2#L23665):**

  ```lm2
  image.gpu\sdl\glShaderOp3EXT(input_op input_res input_arg1 input_arg2 input_arg3)
  ```

  Источник: [SDL_opengl_glext.h:9292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9292) · [LMX adapter: image.lm2:23655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23655) · [gl.xml:23460](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23460)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de2ab49a01d0ef90).

  <a id="reading-method-capi_de2ab49a01d0ef90"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glShaderStorageBlockBinding`](../../docs/core_catalog/bindings/image.lm2#L9402)

  **Форма вызова [`glShaderStorageBlockBinding`](../../docs/core_catalog/bindings/image.lm2#L9402):**

  ```lm2
  image.gpu\sdl\glShaderStorageBlockBinding(input_program input_storageBlockIndex input_storageBlockBinding)
  ```

  Источник: [SDL_opengl_glext.h:2791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2791) · [LMX adapter: image.lm2:9395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9395) · [glShaderStorageBlockBinding.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glShaderStorageBlockBinding.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98f027aef250ff03).

  <a id="reading-method-capi_98f027aef250ff03"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformBlockBinding`](../../docs/core_catalog/bindings/image.lm2#L9467)

  **Форма вызова [`glUniformBlockBinding`](../../docs/core_catalog/bindings/image.lm2#L9467):**

  ```lm2
  image.gpu\sdl\glUniformBlockBinding(input_program input_uniformBlockIndex input_uniformBlockBinding)
  ```

  Источник: [SDL_opengl_glext.h:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1676) · [LMX adapter: image.lm2:9459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9459) · [glUniformBlockBinding.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniformBlockBinding.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2330d1af67b280ed).

  <a id="reading-method-capi_2330d1af67b280ed"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUseProgram`](../../docs/core_catalog/bindings/image.lm2#L9441)

  **Форма вызова [`glUseProgram`](../../docs/core_catalog/bindings/image.lm2#L9441):**

  ```lm2
  image.gpu\sdl\glUseProgram(input_program)
  ```

  Источник: [SDL_opengl_glext.h:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1075) · [LMX adapter: image.lm2:9420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9420) · [glUseProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUseProgram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64846c70ade8bb67).

  <a id="reading-method-capi_64846c70ade8bb67"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUseProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7652)

  **Форма вызова [`glUseProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7652):**

  ```lm2
  image.gpu\sdl\glUseProgramObjectARB(input_programObj)
  ```

  Источник: [SDL_opengl_glext.h:4459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4459) · [LMX adapter: image.lm2:7642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7642) · [gl.xml:26665](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26665)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a24599f0281b031).

  <a id="reading-method-capi_0a24599f0281b031"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUseProgramStages`](../../docs/core_catalog/bindings/image.lm2#L29979)

  **Форма вызова [`glUseProgramStages`](../../docs/core_catalog/bindings/image.lm2#L29979):**

  ```lm2
  image.gpu\sdl\glUseProgramStages(input_pipeline input_stages input_program)
  ```

  Источник: [SDL_opengl_glext.h:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2238) · [LMX adapter: image.lm2:29970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29970) · [glUseProgramStages.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUseProgramStages.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2de73d4c0614ef89).

  <a id="reading-method-capi_2de73d4c0614ef89"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUseProgramStagesEXT`](../../docs/core_catalog/bindings/image.lm2#L29992)

  **Форма вызова [`glUseProgramStagesEXT`](../../docs/core_catalog/bindings/image.lm2#L29992):**

  ```lm2
  image.gpu\sdl\glUseProgramStagesEXT(input_pipeline input_stages input_program)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1930) · [LMX adapter: image.lm2:29983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29983) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edb4097e6287df72).

  <a id="reading-method-capi_edb4097e6287df72"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUseShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L22609)

  **Форма вызова [`glUseShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L22609):**

  ```lm2
  image.gpu\sdl\glUseShaderProgramEXT(input_type input_program)
  ```

  Источник: [SDL_opengl_glext.h:8433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8433) · [LMX adapter: image.lm2:22602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22602) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69238087e58ca790).

  <a id="reading-method-capi_69238087e58ca790"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glValidateProgram`](../../docs/core_catalog/bindings/image.lm2#L9446)

  **Форма вызова [`glValidateProgram`](../../docs/core_catalog/bindings/image.lm2#L9446):**

  ```lm2
  image.gpu\sdl\glValidateProgram(input_program)
  ```

  <a id="worked-capi_27615fe3ed2792e6"></a>
  **Пример на LMX · `glValidateProgram`**

  Посчитаем вызовы `glValidateProgram` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glValidateProgram(program)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1095) · [LMX adapter: image.lm2:9420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9420) · [glValidateProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glValidateProgram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_27615fe3ed2792e6).

  <a id="reading-method-capi_27615fe3ed2792e6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glValidateProgramARB`](../../docs/core_catalog/bindings/image.lm2#L7657)

  **Форма вызова [`glValidateProgramARB`](../../docs/core_catalog/bindings/image.lm2#L7657):**

  ```lm2
  image.gpu\sdl\glValidateProgramARB(input_programObj)
  ```

  Источник: [SDL_opengl_glext.h:4460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4460) · [LMX adapter: image.lm2:7642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7642) · [gl.xml:26752](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26752)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b6818379f44cd78).

  <a id="reading-method-capi_1b6818379f44cd78"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glValidateProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L9352)

  **Форма вызова [`glValidateProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L9352):**

  ```lm2
  image.gpu\sdl\glValidateProgramPipeline(input_pipeline)
  ```

  Источник: [SDL_opengl_glext.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2296) · [LMX adapter: image.lm2:9342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9342) · [glValidateProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glValidateProgramPipeline.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ffee6a45b8d20c3).

  <a id="reading-method-capi_6ffee6a45b8d20c3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glValidateProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L9375)

  **Форма вызова [`glValidateProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L9375):**

  ```lm2
  image.gpu\sdl\glValidateProgramPipelineEXT(input_pipeline)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1931) · [LMX adapter: image.lm2:9365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9365) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_705c842f45e7afff).

  <a id="reading-method-capi_705c842f45e7afff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-shaders-matrix"></a>
### Матрицы uniform

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `transpose` | В OpenGL false читает компоненты по столбцам, true транспонирует вход по строкам. В OpenGL ES передаётся false. |
| `program`, `location` | Программа и location матрицы либо начала массива матриц. |
| `count`, `value` | Число матриц и их последовательные компоненты. В имени MatrixCxR C означает число столбцов, R — число строк. |

- [`image.gpu\glProgramUniformMatrix2dv`](../../docs/core_catalog/bindings/image.lm2#L36852)

  **Форма вызова [`glProgramUniformMatrix2dv`](../../docs/core_catalog/bindings/image.lm2#L36852):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix2dv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2281) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9141a6745e31abe2).

  <a id="reading-method-capi_9141a6745e31abe2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L36861)

  **Форма вызова [`glProgramUniformMatrix2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L36861):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix2dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7586) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dfec1c9dc32df5c4).

  <a id="reading-method-capi_dfec1c9dc32df5c4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix2fv`](../../docs/core_catalog/bindings/image.lm2#L37026)

  **Форма вызова [`glProgramUniformMatrix2fv`](../../docs/core_catalog/bindings/image.lm2#L37026):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix2fv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2278) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fa68c3409d2680a).

  <a id="reading-method-capi_5fa68c3409d2680a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37038)

  **Форма вызова [`glProgramUniformMatrix2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37038):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix2fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7480) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_402b6872a11b66f2).

  <a id="reading-method-capi_402b6872a11b66f2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix2x3dv`](../../docs/core_catalog/bindings/image.lm2#L36870)

  **Форма вызова [`glProgramUniformMatrix2x3dv`](../../docs/core_catalog/bindings/image.lm2#L36870):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix2x3dv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2290) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a6f60f7e33b3089).

  <a id="reading-method-capi_3a6f60f7e33b3089"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix2x3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L36879)

  **Форма вызова [`glProgramUniformMatrix2x3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L36879):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix2x3dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7589) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7bb60b581f4f7c25).

  <a id="reading-method-capi_7bb60b581f4f7c25"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix2x3fv`](../../docs/core_catalog/bindings/image.lm2#L37050)

  **Форма вызова [`glProgramUniformMatrix2x3fv`](../../docs/core_catalog/bindings/image.lm2#L37050):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix2x3fv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2284) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d86bc60a2c6a42e6).

  <a id="reading-method-capi_d86bc60a2c6a42e6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix2x3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37062)

  **Форма вызова [`glProgramUniformMatrix2x3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37062):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix2x3fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7483) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3036c7c8d4842f5f).

  <a id="reading-method-capi_3036c7c8d4842f5f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix2x4dv`](../../docs/core_catalog/bindings/image.lm2#L36888)

  **Форма вызова [`glProgramUniformMatrix2x4dv`](../../docs/core_catalog/bindings/image.lm2#L36888):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix2x4dv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2292) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7427b743a6ef2aef).

  <a id="reading-method-capi_7427b743a6ef2aef"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix2x4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L36897)

  **Форма вызова [`glProgramUniformMatrix2x4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L36897):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix2x4dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7590) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4bc3129748295cd8).

  <a id="reading-method-capi_4bc3129748295cd8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix2x4fv`](../../docs/core_catalog/bindings/image.lm2#L37074)

  **Форма вызова [`glProgramUniformMatrix2x4fv`](../../docs/core_catalog/bindings/image.lm2#L37074):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix2x4fv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2286) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c7f8f9e257017947).

  <a id="reading-method-capi_c7f8f9e257017947"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix2x4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37086)

  **Форма вызова [`glProgramUniformMatrix2x4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37086):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix2x4fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7485) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e724a4f2c6b46413).

  <a id="reading-method-capi_e724a4f2c6b46413"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix3dv`](../../docs/core_catalog/bindings/image.lm2#L36906)

  **Форма вызова [`glProgramUniformMatrix3dv`](../../docs/core_catalog/bindings/image.lm2#L36906):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix3dv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2282) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_535300a229a2b42e).

  <a id="reading-method-capi_535300a229a2b42e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L36915)

  **Форма вызова [`glProgramUniformMatrix3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L36915):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix3dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7587) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_454e092234c21502).

  <a id="reading-method-capi_454e092234c21502"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix3fv`](../../docs/core_catalog/bindings/image.lm2#L37098)

  **Форма вызова [`glProgramUniformMatrix3fv`](../../docs/core_catalog/bindings/image.lm2#L37098):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix3fv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2279) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a36380775b0ccf9).

  <a id="reading-method-capi_9a36380775b0ccf9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37110)

  **Форма вызова [`glProgramUniformMatrix3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37110):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix3fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7481) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fcb247b814486909).

  <a id="reading-method-capi_fcb247b814486909"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix3x2dv`](../../docs/core_catalog/bindings/image.lm2#L36924)

  **Форма вызова [`glProgramUniformMatrix3x2dv`](../../docs/core_catalog/bindings/image.lm2#L36924):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix3x2dv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2291) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_955532e7eb3cd99e).

  <a id="reading-method-capi_955532e7eb3cd99e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix3x2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L36933)

  **Форма вызова [`glProgramUniformMatrix3x2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L36933):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix3x2dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7591) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1cd6b12b5f30e317).

  <a id="reading-method-capi_1cd6b12b5f30e317"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix3x2fv`](../../docs/core_catalog/bindings/image.lm2#L37122)

  **Форма вызова [`glProgramUniformMatrix3x2fv`](../../docs/core_catalog/bindings/image.lm2#L37122):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix3x2fv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2285) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aac420e29c7974e4).

  <a id="reading-method-capi_aac420e29c7974e4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix3x2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37134)

  **Форма вызова [`glProgramUniformMatrix3x2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37134):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix3x2fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7484) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd48e0bbe9355572).

  <a id="reading-method-capi_fd48e0bbe9355572"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix3x4dv`](../../docs/core_catalog/bindings/image.lm2#L36942)

  **Форма вызова [`glProgramUniformMatrix3x4dv`](../../docs/core_catalog/bindings/image.lm2#L36942):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix3x4dv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2294) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a739bf3fc5f544f).

  <a id="reading-method-capi_7a739bf3fc5f544f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix3x4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L36951)

  **Форма вызова [`glProgramUniformMatrix3x4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L36951):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix3x4dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7592) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e34ae1cc8fc65f98).

  <a id="reading-method-capi_e34ae1cc8fc65f98"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix3x4fv`](../../docs/core_catalog/bindings/image.lm2#L37146)

  **Форма вызова [`glProgramUniformMatrix3x4fv`](../../docs/core_catalog/bindings/image.lm2#L37146):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix3x4fv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2288) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_45c9735ba5ce5651).

  <a id="reading-method-capi_45c9735ba5ce5651"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix3x4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37158)

  **Форма вызова [`glProgramUniformMatrix3x4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37158):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix3x4fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7487) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a4c6e199f0d2188).

  <a id="reading-method-capi_2a4c6e199f0d2188"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix4dv`](../../docs/core_catalog/bindings/image.lm2#L36960)

  **Форма вызова [`glProgramUniformMatrix4dv`](../../docs/core_catalog/bindings/image.lm2#L36960):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix4dv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2283) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6411f6b9d9b0e777).

  <a id="reading-method-capi_6411f6b9d9b0e777"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L36969)

  **Форма вызова [`glProgramUniformMatrix4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L36969):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix4dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7588) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d51509084fe80ee5).

  <a id="reading-method-capi_d51509084fe80ee5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix4fv`](../../docs/core_catalog/bindings/image.lm2#L37170)

  **Форма вызова [`glProgramUniformMatrix4fv`](../../docs/core_catalog/bindings/image.lm2#L37170):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix4fv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2280) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95f6b1a46deaed90).

  <a id="reading-method-capi_95f6b1a46deaed90"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37182)

  **Форма вызова [`glProgramUniformMatrix4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37182):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix4fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7482) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_827765199d332483).

  <a id="reading-method-capi_827765199d332483"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix4x2dv`](../../docs/core_catalog/bindings/image.lm2#L36978)

  **Форма вызова [`glProgramUniformMatrix4x2dv`](../../docs/core_catalog/bindings/image.lm2#L36978):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix4x2dv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2293) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40a2b5d3f6795f97).

  <a id="reading-method-capi_40a2b5d3f6795f97"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix4x2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L36987)

  **Форма вызова [`glProgramUniformMatrix4x2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L36987):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix4x2dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7593) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f14a6cc6d367550f).

  <a id="reading-method-capi_f14a6cc6d367550f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix4x2fv`](../../docs/core_catalog/bindings/image.lm2#L37194)

  **Форма вызова [`glProgramUniformMatrix4x2fv`](../../docs/core_catalog/bindings/image.lm2#L37194):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix4x2fv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2287) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_166012bb7f5b16a1).

  <a id="reading-method-capi_166012bb7f5b16a1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix4x2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37206)

  **Форма вызова [`glProgramUniformMatrix4x2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37206):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix4x2fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7486) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5320672310de0ee1).

  <a id="reading-method-capi_5320672310de0ee1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix4x3dv`](../../docs/core_catalog/bindings/image.lm2#L36996)

  **Форма вызова [`glProgramUniformMatrix4x3dv`](../../docs/core_catalog/bindings/image.lm2#L36996):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix4x3dv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2295) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a28396caa9bb6ab7).

  <a id="reading-method-capi_a28396caa9bb6ab7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix4x3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37005)

  **Форма вызова [`glProgramUniformMatrix4x3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37005):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix4x3dvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7594) · [LMX adapter: image.lm2:36839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36839) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f66d10fd764bb31c).

  <a id="reading-method-capi_f66d10fd764bb31c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix4x3fv`](../../docs/core_catalog/bindings/image.lm2#L37218)

  **Форма вызова [`glProgramUniformMatrix4x3fv`](../../docs/core_catalog/bindings/image.lm2#L37218):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix4x3fv(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2289) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6921f9c90e623556).

  <a id="reading-method-capi_6921f9c90e623556"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformMatrix4x3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37230)

  **Форма вызова [`glProgramUniformMatrix4x3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37230):**

  ```lm2
  image.gpu\sdl\glProgramUniformMatrix4x3fvEXT(input_program input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:7488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7488) · [LMX adapter: image.lm2:37010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37010) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80e1d10b9b9bfa32).

  <a id="reading-method-capi_80e1d10b9b9bfa32"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix2dv`](../../docs/core_catalog/bindings/image.lm2#L27173)

  **Форма вызова [`glUniformMatrix2dv`](../../docs/core_catalog/bindings/image.lm2#L27173):**

  ```lm2
  image.gpu\sdl\glUniformMatrix2dv(input_location input_count input_transpose input_value)
  ```

  <a id="worked-capi_12f13f4f35bd91f9"></a>
  **Пример на LMX · `glUniformMatrix2dv`**

  Посчитаем вызовы `glUniformMatrix2dv` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glUniformMatrix2dv(location count transpose givenValue)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2070) · [LMX adapter: image.lm2:27162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27162) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12f13f4f35bd91f9).

  <a id="reading-method-capi_12f13f4f35bd91f9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix2fv`](../../docs/core_catalog/bindings/image.lm2#L27256)

  **Форма вызова [`glUniformMatrix2fv`](../../docs/core_catalog/bindings/image.lm2#L27256):**

  ```lm2
  image.gpu\sdl\glUniformMatrix2fv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1092) · [LMX adapter: image.lm2:27242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27242) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_419285d58dfbea65).

  <a id="reading-method-capi_419285d58dfbea65"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix2fvARB`](../../docs/core_catalog/bindings/image.lm2#L27267)

  **Форма вызова [`glUniformMatrix2fvARB`](../../docs/core_catalog/bindings/image.lm2#L27267):**

  ```lm2
  image.gpu\sdl\glUniformMatrix2fvARB(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:4477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4477) · [LMX adapter: image.lm2:27242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27242) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57e6da802c16ce07).

  <a id="reading-method-capi_57e6da802c16ce07"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix2x3dv`](../../docs/core_catalog/bindings/image.lm2#L27181)

  **Форма вызова [`glUniformMatrix2x3dv`](../../docs/core_catalog/bindings/image.lm2#L27181):**

  ```lm2
  image.gpu\sdl\glUniformMatrix2x3dv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2073) · [LMX adapter: image.lm2:27162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27162) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc393402d723ee19).

  <a id="reading-method-capi_bc393402d723ee19"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix2x3fv`](../../docs/core_catalog/bindings/image.lm2#L27278)

  **Форма вызова [`glUniformMatrix2x3fv`](../../docs/core_catalog/bindings/image.lm2#L27278):**

  ```lm2
  image.gpu\sdl\glUniformMatrix2x3fv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1168) · [LMX adapter: image.lm2:27242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27242) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ea55814da505b8b).

  <a id="reading-method-capi_0ea55814da505b8b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix2x3fvNV`](../../docs/core_catalog/bindings/image.lm2#L27395)

  **Форма вызова [`glUniformMatrix2x3fvNV`](../../docs/core_catalog/bindings/image.lm2#L27395):**

  ```lm2
  image.gpu\sdl\glUniformMatrix2x3fvNV(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3180) · [LMX adapter: image.lm2:27381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27381) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbce0933b7c4958a).

  <a id="reading-method-capi_cbce0933b7c4958a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix2x4dv`](../../docs/core_catalog/bindings/image.lm2#L27189)

  **Форма вызова [`glUniformMatrix2x4dv`](../../docs/core_catalog/bindings/image.lm2#L27189):**

  ```lm2
  image.gpu\sdl\glUniformMatrix2x4dv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2074) · [LMX adapter: image.lm2:27162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27162) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_feb28563b6141012).

  <a id="reading-method-capi_feb28563b6141012"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix2x4fv`](../../docs/core_catalog/bindings/image.lm2#L27289)

  **Форма вызова [`glUniformMatrix2x4fv`](../../docs/core_catalog/bindings/image.lm2#L27289):**

  ```lm2
  image.gpu\sdl\glUniformMatrix2x4fv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1170) · [LMX adapter: image.lm2:27242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27242) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b8f0065a62899f9).

  <a id="reading-method-capi_3b8f0065a62899f9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix2x4fvNV`](../../docs/core_catalog/bindings/image.lm2#L27406)

  **Форма вызова [`glUniformMatrix2x4fvNV`](../../docs/core_catalog/bindings/image.lm2#L27406):**

  ```lm2
  image.gpu\sdl\glUniformMatrix2x4fvNV(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3182) · [LMX adapter: image.lm2:27381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27381) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55b5832b56179f57).

  <a id="reading-method-capi_55b5832b56179f57"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix3dv`](../../docs/core_catalog/bindings/image.lm2#L27197)

  **Форма вызова [`glUniformMatrix3dv`](../../docs/core_catalog/bindings/image.lm2#L27197):**

  ```lm2
  image.gpu\sdl\glUniformMatrix3dv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2071) · [LMX adapter: image.lm2:27162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27162) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_79b0ffea8ce40686).

  <a id="reading-method-capi_79b0ffea8ce40686"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix3fv`](../../docs/core_catalog/bindings/image.lm2#L27300)

  **Форма вызова [`glUniformMatrix3fv`](../../docs/core_catalog/bindings/image.lm2#L27300):**

  ```lm2
  image.gpu\sdl\glUniformMatrix3fv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1093) · [LMX adapter: image.lm2:27242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27242) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e12779c7ddded86).

  <a id="reading-method-capi_1e12779c7ddded86"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix3fvARB`](../../docs/core_catalog/bindings/image.lm2#L27311)

  **Форма вызова [`glUniformMatrix3fvARB`](../../docs/core_catalog/bindings/image.lm2#L27311):**

  ```lm2
  image.gpu\sdl\glUniformMatrix3fvARB(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:4478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4478) · [LMX adapter: image.lm2:27242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27242) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dd6bc5135392637f).

  <a id="reading-method-capi_dd6bc5135392637f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix3x2dv`](../../docs/core_catalog/bindings/image.lm2#L27205)

  **Форма вызова [`glUniformMatrix3x2dv`](../../docs/core_catalog/bindings/image.lm2#L27205):**

  ```lm2
  image.gpu\sdl\glUniformMatrix3x2dv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2075) · [LMX adapter: image.lm2:27162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27162) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ef24df668e0f6c2).

  <a id="reading-method-capi_3ef24df668e0f6c2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix3x2fv`](../../docs/core_catalog/bindings/image.lm2#L27322)

  **Форма вызова [`glUniformMatrix3x2fv`](../../docs/core_catalog/bindings/image.lm2#L27322):**

  ```lm2
  image.gpu\sdl\glUniformMatrix3x2fv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1169) · [LMX adapter: image.lm2:27242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27242) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf100c09f6eb1c5c).

  <a id="reading-method-capi_bf100c09f6eb1c5c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix3x2fvNV`](../../docs/core_catalog/bindings/image.lm2#L27417)

  **Форма вызова [`glUniformMatrix3x2fvNV`](../../docs/core_catalog/bindings/image.lm2#L27417):**

  ```lm2
  image.gpu\sdl\glUniformMatrix3x2fvNV(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3181) · [LMX adapter: image.lm2:27381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27381) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81a3782853d669fd).

  <a id="reading-method-capi_81a3782853d669fd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix3x4dv`](../../docs/core_catalog/bindings/image.lm2#L27213)

  **Форма вызова [`glUniformMatrix3x4dv`](../../docs/core_catalog/bindings/image.lm2#L27213):**

  ```lm2
  image.gpu\sdl\glUniformMatrix3x4dv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2076) · [LMX adapter: image.lm2:27162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27162) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41be6a5cb437d3b0).

  <a id="reading-method-capi_41be6a5cb437d3b0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix3x4fv`](../../docs/core_catalog/bindings/image.lm2#L27333)

  **Форма вызова [`glUniformMatrix3x4fv`](../../docs/core_catalog/bindings/image.lm2#L27333):**

  ```lm2
  image.gpu\sdl\glUniformMatrix3x4fv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1172) · [LMX adapter: image.lm2:27242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27242) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71e99335fb934c02).

  <a id="reading-method-capi_71e99335fb934c02"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix3x4fvNV`](../../docs/core_catalog/bindings/image.lm2#L27428)

  **Форма вызова [`glUniformMatrix3x4fvNV`](../../docs/core_catalog/bindings/image.lm2#L27428):**

  ```lm2
  image.gpu\sdl\glUniformMatrix3x4fvNV(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3184) · [LMX adapter: image.lm2:27381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27381) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6eee38a300146b2c).

  <a id="reading-method-capi_6eee38a300146b2c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix4dv`](../../docs/core_catalog/bindings/image.lm2#L27221)

  **Форма вызова [`glUniformMatrix4dv`](../../docs/core_catalog/bindings/image.lm2#L27221):**

  ```lm2
  image.gpu\sdl\glUniformMatrix4dv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2072) · [LMX adapter: image.lm2:27162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27162) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41c370790a451845).

  <a id="reading-method-capi_41c370790a451845"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix4fv`](../../docs/core_catalog/bindings/image.lm2#L27344)

  **Форма вызова [`glUniformMatrix4fv`](../../docs/core_catalog/bindings/image.lm2#L27344):**

  ```lm2
  image.gpu\sdl\glUniformMatrix4fv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1094) · [LMX adapter: image.lm2:27242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27242) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c4d65d37b670185).

  <a id="reading-method-capi_5c4d65d37b670185"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix4fvARB`](../../docs/core_catalog/bindings/image.lm2#L27355)

  **Форма вызова [`glUniformMatrix4fvARB`](../../docs/core_catalog/bindings/image.lm2#L27355):**

  ```lm2
  image.gpu\sdl\glUniformMatrix4fvARB(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:4479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4479) · [LMX adapter: image.lm2:27242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27242) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4fa8ea0264ebab08).

  <a id="reading-method-capi_4fa8ea0264ebab08"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix4x2dv`](../../docs/core_catalog/bindings/image.lm2#L27229)

  **Форма вызова [`glUniformMatrix4x2dv`](../../docs/core_catalog/bindings/image.lm2#L27229):**

  ```lm2
  image.gpu\sdl\glUniformMatrix4x2dv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2077) · [LMX adapter: image.lm2:27162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27162) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0232658d0fb5b834).

  <a id="reading-method-capi_0232658d0fb5b834"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix4x2fv`](../../docs/core_catalog/bindings/image.lm2#L27366)

  **Форма вызова [`glUniformMatrix4x2fv`](../../docs/core_catalog/bindings/image.lm2#L27366):**

  ```lm2
  image.gpu\sdl\glUniformMatrix4x2fv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1171) · [LMX adapter: image.lm2:27242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27242) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5d03e580caa24e97).

  <a id="reading-method-capi_5d03e580caa24e97"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix4x2fvNV`](../../docs/core_catalog/bindings/image.lm2#L27439)

  **Форма вызова [`glUniformMatrix4x2fvNV`](../../docs/core_catalog/bindings/image.lm2#L27439):**

  ```lm2
  image.gpu\sdl\glUniformMatrix4x2fvNV(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3183) · [LMX adapter: image.lm2:27381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27381) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc6465d021881c26).

  <a id="reading-method-capi_dc6465d021881c26"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix4x3dv`](../../docs/core_catalog/bindings/image.lm2#L27237)

  **Форма вызова [`glUniformMatrix4x3dv`](../../docs/core_catalog/bindings/image.lm2#L27237):**

  ```lm2
  image.gpu\sdl\glUniformMatrix4x3dv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:2078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2078) · [LMX adapter: image.lm2:27162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27162) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a93011d5acf0dafb).

  <a id="reading-method-capi_a93011d5acf0dafb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix4x3fv`](../../docs/core_catalog/bindings/image.lm2#L27377)

  **Форма вызова [`glUniformMatrix4x3fv`](../../docs/core_catalog/bindings/image.lm2#L27377):**

  ```lm2
  image.gpu\sdl\glUniformMatrix4x3fv(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengl_glext.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1173) · [LMX adapter: image.lm2:27242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27242) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b5bf5b1737c8580f).

  <a id="reading-method-capi_b5bf5b1737c8580f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformMatrix4x3fvNV`](../../docs/core_catalog/bindings/image.lm2#L27450)

  **Форма вызова [`glUniformMatrix4x3fvNV`](../../docs/core_catalog/bindings/image.lm2#L27450):**

  ```lm2
  image.gpu\sdl\glUniformMatrix4x3fvNV(input_location input_count input_transpose input_value)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3185) · [LMX adapter: image.lm2:27381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27381) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b00f6678073e9e55).

  <a id="reading-method-capi_b00f6678073e9e55"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-shaders-uniform"></a>
### Скалярные и векторные uniform

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `count`, `value`, `values` | Массив значений и число scalar/vector-записей: один элемент Uniform3*v содержит три компонента. В UniformSubroutinesuiv count задаёт число индексов subroutine. |
| `program`, `location` | Программа и location uniform. Варианты без program изменяют текущую программу. |
| `v0`, `v1`, `v2`, `v3`, `x`, `y`, `z`, `w` | Отдельные компоненты скалярного или векторного значения. |
| `cb`, `ub_slot`, `data`, `buffer` | Командный буфер, слот uniform-блока и передаваемый блок данных. length ограничивает копируемые данные в байтах. |
| `shadertype`, `indices` | Стадия shader и массив индексов subroutine для её uniform-позиций. |

- [`image.gpu\glProgramUniform3f`](../../docs/core_catalog/bindings/image.lm2#L36076)

  **Форма вызова [`glProgramUniform3f`](../../docs/core_catalog/bindings/image.lm2#L36076):**

  ```lm2
  image.gpu\sdl\glProgramUniform3f(input_program input_location input_v0 input_v1 input_v2)
  ```

  Источник: [SDL_opengl_glext.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2264) · [LMX adapter: image.lm2:36065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36065) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37f7e3704a740ebc).

  <a id="reading-method-capi_37f7e3704a740ebc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3fEXT`](../../docs/core_catalog/bindings/image.lm2#L36085)

  **Форма вызова [`glProgramUniform3fEXT`](../../docs/core_catalog/bindings/image.lm2#L36085):**

  ```lm2
  image.gpu\sdl\glProgramUniform3fEXT(input_program input_location input_v0 input_v1 input_v2)
  ```

  Источник: [SDL_opengl_glext.h:7466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7466) · [LMX adapter: image.lm2:36065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36065) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57c5978d946d687d).

  <a id="reading-method-capi_57c5978d946d687d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3fv`](../../docs/core_catalog/bindings/image.lm2#L37567)

  **Форма вызова [`glProgramUniform3fv`](../../docs/core_catalog/bindings/image.lm2#L37567):**

  ```lm2
  image.gpu\sdl\glProgramUniform3fv(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2265) · [LMX adapter: image.lm2:37514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37514) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ddd30392878e603).

  <a id="reading-method-capi_3ddd30392878e603"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37577)

  **Форма вызова [`glProgramUniform3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37577):**

  ```lm2
  image.gpu\sdl\glProgramUniform3fvEXT(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7474) · [LMX adapter: image.lm2:37514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37514) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbd493a9516d82e1).

  <a id="reading-method-capi_cbd493a9516d82e1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3i`](../../docs/core_catalog/bindings/image.lm2#L36356)

  **Форма вызова [`glProgramUniform3i`](../../docs/core_catalog/bindings/image.lm2#L36356):**

  ```lm2
  image.gpu\sdl\glProgramUniform3i(input_program input_location input_v0 input_v1 input_v2)
  ```

  Источник: [SDL_opengl_glext.h:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2262) · [LMX adapter: image.lm2:36346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36346) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90160557467ba305).

  <a id="reading-method-capi_90160557467ba305"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36258)

  **Форма вызова [`glProgramUniform3i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36258):**

  ```lm2
  image.gpu\sdl\glProgramUniform3i64ARB(input_program input_location input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:3752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3752) · [LMX adapter: image.lm2:36247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36247) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06f56cbef6110f5a).

  <a id="reading-method-capi_06f56cbef6110f5a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3i64NV`](../../docs/core_catalog/bindings/image.lm2#L36210)

  **Форма вызова [`glProgramUniform3i64NV`](../../docs/core_catalog/bindings/image.lm2#L36210):**

  ```lm2
  image.gpu\sdl\glProgramUniform3i64NV(input_program input_location input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5885) · [LMX adapter: image.lm2:36199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36199) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_271f4a2f11d32aef).

  <a id="reading-method-capi_271f4a2f11d32aef"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3i64vARB`](../../docs/core_catalog/bindings/image.lm2#L37717)

  **Форма вызова [`glProgramUniform3i64vARB`](../../docs/core_catalog/bindings/image.lm2#L37717):**

  ```lm2
  image.gpu\sdl\glProgramUniform3i64vARB(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3756) · [LMX adapter: image.lm2:37690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37690) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a251af5ba280e56).

  <a id="reading-method-capi_9a251af5ba280e56"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L37757)

  **Форма вызова [`glProgramUniform3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L37757):**

  ```lm2
  image.gpu\sdl\glProgramUniform3i64vNV(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:5889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5889) · [LMX adapter: image.lm2:37730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37730) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_416a6f479e0e2352).

  <a id="reading-method-capi_416a6f479e0e2352"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3iEXT`](../../docs/core_catalog/bindings/image.lm2#L36365)

  **Форма вызова [`glProgramUniform3iEXT`](../../docs/core_catalog/bindings/image.lm2#L36365):**

  ```lm2
  image.gpu\sdl\glProgramUniform3iEXT(input_program input_location input_v0 input_v1 input_v2)
  ```

  Источник: [SDL_opengl_glext.h:7470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7470) · [LMX adapter: image.lm2:36346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36346) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0ceadd63f38ef55).

  <a id="reading-method-capi_f0ceadd63f38ef55"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3iv`](../../docs/core_catalog/bindings/image.lm2#L37655)

  **Форма вызова [`glProgramUniform3iv`](../../docs/core_catalog/bindings/image.lm2#L37655):**

  ```lm2
  image.gpu\sdl\glProgramUniform3iv(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2263) · [LMX adapter: image.lm2:37602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37602) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4cfcad4663c3f70a).

  <a id="reading-method-capi_4cfcad4663c3f70a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L37665)

  **Форма вызова [`glProgramUniform3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L37665):**

  ```lm2
  image.gpu\sdl\glProgramUniform3ivEXT(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7478) · [LMX adapter: image.lm2:37602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37602) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9407d0069586a79f).

  <a id="reading-method-capi_9407d0069586a79f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3ui`](../../docs/core_catalog/bindings/image.lm2#L38251)

  **Форма вызова [`glProgramUniform3ui`](../../docs/core_catalog/bindings/image.lm2#L38251):**

  ```lm2
  image.gpu\sdl\glProgramUniform3ui(input_program input_location input_v0 input_v1 input_v2)
  ```

  Источник: [SDL_opengl_glext.h:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2268) · [LMX adapter: image.lm2:38240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38240) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39e8d3481a2f5255).

  <a id="reading-method-capi_39e8d3481a2f5255"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38179)

  **Форма вызова [`glProgramUniform3ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38179):**

  ```lm2
  image.gpu\sdl\glProgramUniform3ui64ARB(input_program input_location input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:3760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3760) · [LMX adapter: image.lm2:38168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38168) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f1a9687f9f6bfb9).

  <a id="reading-method-capi_1f1a9687f9f6bfb9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38131)

  **Форма вызова [`glProgramUniform3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38131):**

  ```lm2
  image.gpu\sdl\glProgramUniform3ui64NV(input_program input_location input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5893) · [LMX adapter: image.lm2:38120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38120) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0532803ce3302899).

  <a id="reading-method-capi_0532803ce3302899"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37885)

  **Форма вызова [`glProgramUniform3ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37885):**

  ```lm2
  image.gpu\sdl\glProgramUniform3ui64vARB(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3764) · [LMX adapter: image.lm2:37858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37858) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe57dab130578863).

  <a id="reading-method-capi_fe57dab130578863"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L37963)

  **Форма вызова [`glProgramUniform3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L37963):**

  ```lm2
  image.gpu\sdl\glProgramUniform3ui64vNV(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:5897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5897) · [LMX adapter: image.lm2:37936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37936) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fec63a731386fb09).

  <a id="reading-method-capi_fec63a731386fb09"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38260)

  **Форма вызова [`glProgramUniform3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38260):**

  ```lm2
  image.gpu\sdl\glProgramUniform3uiEXT(input_program input_location input_v0 input_v1 input_v2)
  ```

  Источник: [SDL_opengl_glext.h:7501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7501) · [LMX adapter: image.lm2:38240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38240) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0d66edaffffa4281).

  <a id="reading-method-capi_0d66edaffffa4281"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3uiv`](../../docs/core_catalog/bindings/image.lm2#L37823)

  **Форма вызова [`glProgramUniform3uiv`](../../docs/core_catalog/bindings/image.lm2#L37823):**

  ```lm2
  image.gpu\sdl\glProgramUniform3uiv(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2269) · [LMX adapter: image.lm2:37770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37770) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8e4c1b6a3a86d289).

  <a id="reading-method-capi_8e4c1b6a3a86d289"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L37833)

  **Форма вызова [`glProgramUniform3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L37833):**

  ```lm2
  image.gpu\sdl\glProgramUniform3uivEXT(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7505) · [LMX adapter: image.lm2:37770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37770) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8b315a1425dba8a4).

  <a id="reading-method-capi_8b315a1425dba8a4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4d`](../../docs/core_catalog/bindings/image.lm2#L35619)

  **Форма вызова [`glProgramUniform4d`](../../docs/core_catalog/bindings/image.lm2#L35619):**

  ```lm2
  image.gpu\sdl\glProgramUniform4d(input_program input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Источник: [SDL_opengl_glext.h:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2274) · [LMX adapter: image.lm2:35607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35607) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_984c675af405f7ea).

  <a id="reading-method-capi_984c675af405f7ea"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4dEXT`](../../docs/core_catalog/bindings/image.lm2#L35635)

  **Форма вызова [`glProgramUniform4dEXT`](../../docs/core_catalog/bindings/image.lm2#L35635):**

  ```lm2
  image.gpu\sdl\glProgramUniform4dEXT(input_program input_location input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:7581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7581) · [LMX adapter: image.lm2:35623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35623) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_481cfad1056e26cd).

  <a id="reading-method-capi_481cfad1056e26cd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4dv`](../../docs/core_catalog/bindings/image.lm2#L37501)

  **Форма вызова [`glProgramUniform4dv`](../../docs/core_catalog/bindings/image.lm2#L37501):**

  ```lm2
  image.gpu\sdl\glProgramUniform4dv(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2275) · [LMX adapter: image.lm2:37442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37442) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7904656d384e6152).

  <a id="reading-method-capi_7904656d384e6152"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37509)

  **Форма вызова [`glProgramUniform4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37509):**

  ```lm2
  image.gpu\sdl\glProgramUniform4dvEXT(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7585) · [LMX adapter: image.lm2:37442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37442) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8bd40ec7340e33d).

  <a id="reading-method-capi_a8bd40ec7340e33d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4f`](../../docs/core_catalog/bindings/image.lm2#L36102)

  **Форма вызова [`glProgramUniform4f`](../../docs/core_catalog/bindings/image.lm2#L36102):**

  ```lm2
  image.gpu\sdl\glProgramUniform4f(input_program input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Источник: [SDL_opengl_glext.h:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2272) · [LMX adapter: image.lm2:36090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36090) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f83eda5d8eaf5014).

  <a id="reading-method-capi_f83eda5d8eaf5014"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4fEXT`](../../docs/core_catalog/bindings/image.lm2#L36112)

  **Форма вызова [`glProgramUniform4fEXT`](../../docs/core_catalog/bindings/image.lm2#L36112):**

  ```lm2
  image.gpu\sdl\glProgramUniform4fEXT(input_program input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Источник: [SDL_opengl_glext.h:7467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7467) · [LMX adapter: image.lm2:36090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36090) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_000e12a0ab051b57).

  <a id="reading-method-capi_000e12a0ab051b57"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4fv`](../../docs/core_catalog/bindings/image.lm2#L37587)

  **Форма вызова [`glProgramUniform4fv`](../../docs/core_catalog/bindings/image.lm2#L37587):**

  ```lm2
  image.gpu\sdl\glProgramUniform4fv(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2273) · [LMX adapter: image.lm2:37514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37514) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c53a2b7c1cffbfb).

  <a id="reading-method-capi_7c53a2b7c1cffbfb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37597)

  **Форма вызова [`glProgramUniform4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37597):**

  ```lm2
  image.gpu\sdl\glProgramUniform4fvEXT(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7475) · [LMX adapter: image.lm2:37514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37514) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c1e3a685c5ff04a).

  <a id="reading-method-capi_6c1e3a685c5ff04a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4i`](../../docs/core_catalog/bindings/image.lm2#L36381)

  **Форма вызова [`glProgramUniform4i`](../../docs/core_catalog/bindings/image.lm2#L36381):**

  ```lm2
  image.gpu\sdl\glProgramUniform4i(input_program input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Источник: [SDL_opengl_glext.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2270) · [LMX adapter: image.lm2:36370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36370) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de7c4e02cda38c64).

  <a id="reading-method-capi_de7c4e02cda38c64"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36275)

  **Форма вызова [`glProgramUniform4i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36275):**

  ```lm2
  image.gpu\sdl\glProgramUniform4i64ARB(input_program input_location input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:3753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3753) · [LMX adapter: image.lm2:36263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36263) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fbd1316896615ace).

  <a id="reading-method-capi_fbd1316896615ace"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4i64NV`](../../docs/core_catalog/bindings/image.lm2#L36227)

  **Форма вызова [`glProgramUniform4i64NV`](../../docs/core_catalog/bindings/image.lm2#L36227):**

  ```lm2
  image.gpu\sdl\glProgramUniform4i64NV(input_program input_location input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:5886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5886) · [LMX adapter: image.lm2:36215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36215) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc455d84751af46f).

  <a id="reading-method-capi_bc455d84751af46f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4i64vARB`](../../docs/core_catalog/bindings/image.lm2#L37725)

  **Форма вызова [`glProgramUniform4i64vARB`](../../docs/core_catalog/bindings/image.lm2#L37725):**

  ```lm2
  image.gpu\sdl\glProgramUniform4i64vARB(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3757) · [LMX adapter: image.lm2:37690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37690) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_807b5d87f09ad3a9).

  <a id="reading-method-capi_807b5d87f09ad3a9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L37765)

  **Форма вызова [`glProgramUniform4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L37765):**

  ```lm2
  image.gpu\sdl\glProgramUniform4i64vNV(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:5890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5890) · [LMX adapter: image.lm2:37730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37730) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_924556c07ae6807f).

  <a id="reading-method-capi_924556c07ae6807f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4iEXT`](../../docs/core_catalog/bindings/image.lm2#L36391)

  **Форма вызова [`glProgramUniform4iEXT`](../../docs/core_catalog/bindings/image.lm2#L36391):**

  ```lm2
  image.gpu\sdl\glProgramUniform4iEXT(input_program input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Источник: [SDL_opengl_glext.h:7471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7471) · [LMX adapter: image.lm2:36370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36370) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_daf2a420405f8432).

  <a id="reading-method-capi_daf2a420405f8432"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4iv`](../../docs/core_catalog/bindings/image.lm2#L37675)

  **Форма вызова [`glProgramUniform4iv`](../../docs/core_catalog/bindings/image.lm2#L37675):**

  ```lm2
  image.gpu\sdl\glProgramUniform4iv(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2271) · [LMX adapter: image.lm2:37602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37602) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed0100764abef57b).

  <a id="reading-method-capi_ed0100764abef57b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L37685)

  **Форма вызова [`glProgramUniform4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L37685):**

  ```lm2
  image.gpu\sdl\glProgramUniform4ivEXT(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7479) · [LMX adapter: image.lm2:37602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37602) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aadfc68812b0c199).

  <a id="reading-method-capi_aadfc68812b0c199"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4ui`](../../docs/core_catalog/bindings/image.lm2#L38277)

  **Форма вызова [`glProgramUniform4ui`](../../docs/core_catalog/bindings/image.lm2#L38277):**

  ```lm2
  image.gpu\sdl\glProgramUniform4ui(input_program input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Источник: [SDL_opengl_glext.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2276) · [LMX adapter: image.lm2:38265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38265) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5043190ec7b37e81).

  <a id="reading-method-capi_5043190ec7b37e81"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38196)

  **Форма вызова [`glProgramUniform4ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38196):**

  ```lm2
  image.gpu\sdl\glProgramUniform4ui64ARB(input_program input_location input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:3761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3761) · [LMX adapter: image.lm2:38184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38184) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b97e3fab661bcfe).

  <a id="reading-method-capi_3b97e3fab661bcfe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38148)

  **Форма вызова [`glProgramUniform4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38148):**

  ```lm2
  image.gpu\sdl\glProgramUniform4ui64NV(input_program input_location input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:5894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5894) · [LMX adapter: image.lm2:38136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38136) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2ab8eddfe5e1ceb3).

  <a id="reading-method-capi_2ab8eddfe5e1ceb3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37893)

  **Форма вызова [`glProgramUniform4ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37893):**

  ```lm2
  image.gpu\sdl\glProgramUniform4ui64vARB(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3765) · [LMX adapter: image.lm2:37858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37858) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9e60e22cf55ea65).

  <a id="reading-method-capi_d9e60e22cf55ea65"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L37971)

  **Форма вызова [`glProgramUniform4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L37971):**

  ```lm2
  image.gpu\sdl\glProgramUniform4ui64vNV(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:5898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5898) · [LMX adapter: image.lm2:37936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37936) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_acdb7ba3bae149ba).

  <a id="reading-method-capi_acdb7ba3bae149ba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38287)

  **Форма вызова [`glProgramUniform4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38287):**

  ```lm2
  image.gpu\sdl\glProgramUniform4uiEXT(input_program input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Источник: [SDL_opengl_glext.h:7502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7502) · [LMX adapter: image.lm2:38265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38265) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3663568a7735c6c5).

  <a id="reading-method-capi_3663568a7735c6c5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4uiv`](../../docs/core_catalog/bindings/image.lm2#L37843)

  **Форма вызова [`glProgramUniform4uiv`](../../docs/core_catalog/bindings/image.lm2#L37843):**

  ```lm2
  image.gpu\sdl\glProgramUniform4uiv(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2277) · [LMX adapter: image.lm2:37770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37770) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0bbf035ef0dadf18).

  <a id="reading-method-capi_0bbf035ef0dadf18"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L37853)

  **Форма вызова [`glProgramUniform4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L37853):**

  ```lm2
  image.gpu\sdl\glProgramUniform4uivEXT(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7506) · [LMX adapter: image.lm2:37770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37770) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_548bebad6b007022).

  <a id="reading-method-capi_548bebad6b007022"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformHandleui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38040)

  **Форма вызова [`glProgramUniformHandleui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38040):**

  ```lm2
  image.gpu\sdl\glProgramUniformHandleui64ARB(input_program input_location input_value)
  ```

  Источник: [SDL_opengl_glext.h:3239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3239) · [LMX adapter: image.lm2:38031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38031) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d70d0985589e79ba).

  <a id="reading-method-capi_d70d0985589e79ba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformHandleui64IMG`](../../docs/core_catalog/bindings/image.lm2#L38060)

  **Форма вызова [`glProgramUniformHandleui64IMG`](../../docs/core_catalog/bindings/image.lm2#L38060):**

  ```lm2
  image.gpu\sdl\glProgramUniformHandleui64IMG(input_program input_location input_value)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2391) · [LMX adapter: image.lm2:38051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38051) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70fe1b5ed5d52135).

  <a id="reading-method-capi_70fe1b5ed5d52135"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformHandleui64NV`](../../docs/core_catalog/bindings/image.lm2#L38047)

  **Форма вызова [`glProgramUniformHandleui64NV`](../../docs/core_catalog/bindings/image.lm2#L38047):**

  ```lm2
  image.gpu\sdl\glProgramUniformHandleui64NV(input_program input_location input_value)
  ```

  Источник: [SDL_opengl_glext.h:9907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9907) · [LMX adapter: image.lm2:38031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38031) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa43039d29269b1d).

  <a id="reading-method-capi_fa43039d29269b1d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformHandleui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37908)

  **Форма вызова [`glProgramUniformHandleui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37908):**

  ```lm2
  image.gpu\sdl\glProgramUniformHandleui64vARB(input_program input_location input_count input_values)
  ```

  Источник: [SDL_opengl_glext.h:3240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3240) · [LMX adapter: image.lm2:37897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37897) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1eb37f372cf568dd).

  <a id="reading-method-capi_1eb37f372cf568dd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformHandleui64vIMG`](../../docs/core_catalog/bindings/image.lm2#L37931)

  **Форма вызова [`glProgramUniformHandleui64vIMG`](../../docs/core_catalog/bindings/image.lm2#L37931):**

  ```lm2
  image.gpu\sdl\glProgramUniformHandleui64vIMG(input_program input_location input_count input_values)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2392) · [LMX adapter: image.lm2:37920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37920) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_989774908cab2281).

  <a id="reading-method-capi_989774908cab2281"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformHandleui64vNV`](../../docs/core_catalog/bindings/image.lm2#L37916)

  **Форма вызова [`glProgramUniformHandleui64vNV`](../../docs/core_catalog/bindings/image.lm2#L37916):**

  ```lm2
  image.gpu\sdl\glProgramUniformHandleui64vNV(input_program input_location input_count input_values)
  ```

  Источник: [SDL_opengl_glext.h:9908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9908) · [LMX adapter: image.lm2:37897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37897) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95f609bc73b85ee7).

  <a id="reading-method-capi_95f609bc73b85ee7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformui64NV`](../../docs/core_catalog/bindings/image.lm2#L38087)

  **Форма вызова [`glProgramUniformui64NV`](../../docs/core_catalog/bindings/image.lm2#L38087):**

  ```lm2
  image.gpu\sdl\glProgramUniformui64NV(input_program input_location input_value)
  ```

  Источник: [SDL_opengl_glext.h:11403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11403) · [LMX adapter: image.lm2:38078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38078) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32cb47a3fe813005).

  <a id="reading-method-capi_32cb47a3fe813005"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L37979)

  **Форма вызова [`glProgramUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L37979):**

  ```lm2
  image.gpu\sdl\glProgramUniformui64vNV(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:11404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11404) · [LMX adapter: image.lm2:37936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37936) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c742251519f2bfee).

  <a id="reading-method-capi_c742251519f2bfee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1d`](../../docs/core_catalog/bindings/image.lm2#L26289)

  **Форма вызова [`glUniform1d`](../../docs/core_catalog/bindings/image.lm2#L26289):**

  ```lm2
  image.gpu\sdl\glUniform1d(input_location input_x)
  ```

  <a id="worked-capi_d06d86cfc7cf423e"></a>
  **Пример на LMX · `glUniform1d`**

  Посчитаем вызовы `glUniform1d` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glUniform1d(location x)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:2062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2062) · [LMX adapter: image.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d06d86cfc7cf423e).

  <a id="reading-method-capi_d06d86cfc7cf423e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L27464)

  **Форма вызова [`glUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L27464):**

  ```lm2
  image.gpu\sdl\glUniform1dv(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2066) · [LMX adapter: image.lm2:27455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27455) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_34092d30a30cde13).

  <a id="reading-method-capi_34092d30a30cde13"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1f`](../../docs/core_catalog/bindings/image.lm2#L26644)

  **Форма вызова [`glUniform1f`](../../docs/core_catalog/bindings/image.lm2#L26644):**

  ```lm2
  image.gpu\sdl\glUniform1f(input_location input_v0)
  ```

  Источник: [SDL_opengl_glext.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1076) · [LMX adapter: image.lm2:26637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26637) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e7ebf419005e5dbf).

  <a id="reading-method-capi_e7ebf419005e5dbf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1fARB`](../../docs/core_catalog/bindings/image.lm2#L26650)

  **Форма вызова [`glUniform1fARB`](../../docs/core_catalog/bindings/image.lm2#L26650):**

  ```lm2
  image.gpu\sdl\glUniform1fARB(input_location input_v0)
  ```

  Источник: [SDL_opengl_glext.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4461) · [LMX adapter: image.lm2:26637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26637) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eebcf684d813e668).

  <a id="reading-method-capi_eebcf684d813e668"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L27501)

  **Форма вызова [`glUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L27501):**

  ```lm2
  image.gpu\sdl\glUniform1fv(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1084) · [LMX adapter: image.lm2:27490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27490) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ecdbe773dbbeaa3d).

  <a id="reading-method-capi_ecdbe773dbbeaa3d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1fvARB`](../../docs/core_catalog/bindings/image.lm2#L27510)

  **Форма вызова [`glUniform1fvARB`](../../docs/core_catalog/bindings/image.lm2#L27510):**

  ```lm2
  image.gpu\sdl\glUniform1fvARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:4469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4469) · [LMX adapter: image.lm2:27490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27490) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ea7c1ffe1074a28).

  <a id="reading-method-capi_7ea7c1ffe1074a28"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1i`](../../docs/core_catalog/bindings/image.lm2#L7762)

  **Форма вызова [`glUniform1i`](../../docs/core_catalog/bindings/image.lm2#L7762):**

  ```lm2
  image.gpu\sdl\glUniform1i(input_location input_v0)
  ```

  Источник: [SDL_opengl_glext.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1080) · [LMX adapter: image.lm2:7756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7756) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_adfff1ee6104b460).

  <a id="reading-method-capi_adfff1ee6104b460"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L26758)

  **Форма вызова [`glUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L26758):**

  ```lm2
  image.gpu\sdl\glUniform1i64ARB(input_location input_x)
  ```

  Источник: [SDL_opengl_glext.h:3730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3730) · [LMX adapter: image.lm2:26751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26751)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff103d06b877a234).

  <a id="reading-method-capi_ff103d06b877a234"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L26770)

  **Форма вызова [`glUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L26770):**

  ```lm2
  image.gpu\sdl\glUniform1i64NV(input_location input_x)
  ```

  Источник: [SDL_opengl_glext.h:5865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5865) · [LMX adapter: image.lm2:26763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26763)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a5c0aea9b8b662d).

  <a id="reading-method-capi_3a5c0aea9b8b662d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L27657)

  **Форма вызова [`glUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L27657):**

  ```lm2
  image.gpu\sdl\glUniform1i64vARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3734) · [LMX adapter: image.lm2:27648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27648) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40bc8a8855d224f9).

  <a id="reading-method-capi_40bc8a8855d224f9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L27692)

  **Форма вызова [`glUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L27692):**

  ```lm2
  image.gpu\sdl\glUniform1i64vNV(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:5869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5869) · [LMX adapter: image.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27683) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4d5d67ec397d8ea9).

  <a id="reading-method-capi_4d5d67ec397d8ea9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1iARB`](../../docs/core_catalog/bindings/image.lm2#L7768)

  **Форма вызова [`glUniform1iARB`](../../docs/core_catalog/bindings/image.lm2#L7768):**

  ```lm2
  image.gpu\sdl\glUniform1iARB(input_location input_v0)
  ```

  Источник: [SDL_opengl_glext.h:4465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4465) · [LMX adapter: image.lm2:7756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7756) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1911c1cc4f598c7f).

  <a id="reading-method-capi_1911c1cc4f598c7f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L27580)

  **Форма вызова [`glUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L27580):**

  ```lm2
  image.gpu\sdl\glUniform1iv(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1088) · [LMX adapter: image.lm2:27569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27569) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_645d17033ab2d88e).

  <a id="reading-method-capi_645d17033ab2d88e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1ivARB`](../../docs/core_catalog/bindings/image.lm2#L27589)

  **Форма вызова [`glUniform1ivARB`](../../docs/core_catalog/bindings/image.lm2#L27589):**

  ```lm2
  image.gpu\sdl\glUniform1ivARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:4473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4473) · [LMX adapter: image.lm2:27569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27569) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ec5fd02cf7b84bf4).

  <a id="reading-method-capi_ec5fd02cf7b84bf4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L27908)

  **Форма вызова [`glUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L27908):**

  ```lm2
  image.gpu\sdl\glUniform1ui(input_location input_v0)
  ```

  Источник: [SDL_opengl_glext.h:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1543) · [LMX adapter: image.lm2:27901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27901) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e0220c548d1cec8f).

  <a id="reading-method-capi_e0220c548d1cec8f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L27954)

  **Форма вызова [`glUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L27954):**

  ```lm2
  image.gpu\sdl\glUniform1ui64ARB(input_location input_x)
  ```

  Источник: [SDL_opengl_glext.h:3738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3738) · [LMX adapter: image.lm2:27947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27947)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19bd1747f8d7509f).

  <a id="reading-method-capi_19bd1747f8d7509f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L27977)

  **Форма вызова [`glUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L27977):**

  ```lm2
  image.gpu\sdl\glUniform1ui64NV(input_location input_x)
  ```

  Источник: [SDL_opengl_glext.h:5873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5873) · [LMX adapter: image.lm2:27970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27970)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f47af4b85ee414c6).

  <a id="reading-method-capi_f47af4b85ee414c6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L27806)

  **Форма вызова [`glUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L27806):**

  ```lm2
  image.gpu\sdl\glUniform1ui64vARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3742) · [LMX adapter: image.lm2:27797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27797) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d0c8d4ae096fad93).

  <a id="reading-method-capi_d0c8d4ae096fad93"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L27868)

  **Форма вызова [`glUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L27868):**

  ```lm2
  image.gpu\sdl\glUniform1ui64vNV(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:5877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5877) · [LMX adapter: image.lm2:27859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27859) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dbe27bd9821bf752).

  <a id="reading-method-capi_dbe27bd9821bf752"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L27914)

  **Форма вызова [`glUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L27914):**

  ```lm2
  image.gpu\sdl\glUniform1uiEXT(input_location input_v0)
  ```

  Источник: [SDL_opengl_glext.h:7908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7908) · [LMX adapter: image.lm2:27901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27901) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a0279a15d5986dc).

  <a id="reading-method-capi_3a0279a15d5986dc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L27729)

  **Форма вызова [`glUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L27729):**

  ```lm2
  image.gpu\sdl\glUniform1uiv(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1547) · [LMX adapter: image.lm2:27718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27718) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57aad093ad3d102e).

  <a id="reading-method-capi_57aad093ad3d102e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L27738)

  **Форма вызова [`glUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L27738):**

  ```lm2
  image.gpu\sdl\glUniform1uivEXT(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7912) · [LMX adapter: image.lm2:27718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27718) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ac460e089d78a355).

  <a id="reading-method-capi_ac460e089d78a355"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2d`](../../docs/core_catalog/bindings/image.lm2#L26302)

  **Форма вызова [`glUniform2d`](../../docs/core_catalog/bindings/image.lm2#L26302):**

  ```lm2
  image.gpu\sdl\glUniform2d(input_location input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:2063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2063) · [LMX adapter: image.lm2:26294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26294)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e16c01ae4e818cd).

  <a id="reading-method-capi_4e16c01ae4e818cd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L27471)

  **Форма вызова [`glUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L27471):**

  ```lm2
  image.gpu\sdl\glUniform2dv(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2067) · [LMX adapter: image.lm2:27455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27455) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8124d83f36ddcb44).

  <a id="reading-method-capi_8124d83f36ddcb44"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2f`](../../docs/core_catalog/bindings/image.lm2#L26663)

  **Форма вызова [`glUniform2f`](../../docs/core_catalog/bindings/image.lm2#L26663):**

  ```lm2
  image.gpu\sdl\glUniform2f(input_location input_v0 input_v1)
  ```

  Источник: [SDL_opengl_glext.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1077) · [LMX adapter: image.lm2:26655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26655) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b76ad471906ba094).

  <a id="reading-method-capi_b76ad471906ba094"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2fARB`](../../docs/core_catalog/bindings/image.lm2#L26670)

  **Форма вызова [`glUniform2fARB`](../../docs/core_catalog/bindings/image.lm2#L26670):**

  ```lm2
  image.gpu\sdl\glUniform2fARB(input_location input_v0 input_v1)
  ```

  Источник: [SDL_opengl_glext.h:4462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4462) · [LMX adapter: image.lm2:26655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26655) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e676acdfbdfb6789).

  <a id="reading-method-capi_e676acdfbdfb6789"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L27519)

  **Форма вызова [`glUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L27519):**

  ```lm2
  image.gpu\sdl\glUniform2fv(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1085) · [LMX adapter: image.lm2:27490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27490) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_258a23030a09d0c7).

  <a id="reading-method-capi_258a23030a09d0c7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2fvARB`](../../docs/core_catalog/bindings/image.lm2#L27528)

  **Форма вызова [`glUniform2fvARB`](../../docs/core_catalog/bindings/image.lm2#L27528):**

  ```lm2
  image.gpu\sdl\glUniform2fvARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:4470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4470) · [LMX adapter: image.lm2:27490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27490) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4a9ea0f01d41cc3).

  <a id="reading-method-capi_a4a9ea0f01d41cc3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2i`](../../docs/core_catalog/bindings/image.lm2#L7779)

  **Форма вызова [`glUniform2i`](../../docs/core_catalog/bindings/image.lm2#L7779):**

  ```lm2
  image.gpu\sdl\glUniform2i(input_location input_v0 input_v1)
  ```

  Источник: [SDL_opengl_glext.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1081) · [LMX adapter: image.lm2:7772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7772) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58ae6e6a7a51a00d).

  <a id="reading-method-capi_58ae6e6a7a51a00d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L26825)

  **Форма вызова [`glUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L26825):**

  ```lm2
  image.gpu\sdl\glUniform2i64ARB(input_location input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:3731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3731) · [LMX adapter: image.lm2:26817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26817)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b63f4252b732336a).

  <a id="reading-method-capi_b63f4252b732336a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L26783)

  **Форма вызова [`glUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L26783):**

  ```lm2
  image.gpu\sdl\glUniform2i64NV(input_location input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5866) · [LMX adapter: image.lm2:26775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26775)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e554a33c3c5a40e6).

  <a id="reading-method-capi_e554a33c3c5a40e6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L27664)

  **Форма вызова [`glUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L27664):**

  ```lm2
  image.gpu\sdl\glUniform2i64vARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3735) · [LMX adapter: image.lm2:27648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27648) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a21155023e244dcc).

  <a id="reading-method-capi_a21155023e244dcc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L27699)

  **Форма вызова [`glUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L27699):**

  ```lm2
  image.gpu\sdl\glUniform2i64vNV(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:5870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5870) · [LMX adapter: image.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27683) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_331c056f802c3e28).

  <a id="reading-method-capi_331c056f802c3e28"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2iARB`](../../docs/core_catalog/bindings/image.lm2#L7786)

  **Форма вызова [`glUniform2iARB`](../../docs/core_catalog/bindings/image.lm2#L7786):**

  ```lm2
  image.gpu\sdl\glUniform2iARB(input_location input_v0 input_v1)
  ```

  Источник: [SDL_opengl_glext.h:4466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4466) · [LMX adapter: image.lm2:7772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7772) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c17f5411dcc45d6).

  <a id="reading-method-capi_5c17f5411dcc45d6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L27598)

  **Форма вызова [`glUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L27598):**

  ```lm2
  image.gpu\sdl\glUniform2iv(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1089) · [LMX adapter: image.lm2:27569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27569) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3076f878117e34a).

  <a id="reading-method-capi_a3076f878117e34a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2ivARB`](../../docs/core_catalog/bindings/image.lm2#L27607)

  **Форма вызова [`glUniform2ivARB`](../../docs/core_catalog/bindings/image.lm2#L27607):**

  ```lm2
  image.gpu\sdl\glUniform2ivARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:4474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4474) · [LMX adapter: image.lm2:27569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27569) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12131d6b1b073792).

  <a id="reading-method-capi_12131d6b1b073792"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L28074)

  **Форма вызова [`glUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L28074):**

  ```lm2
  image.gpu\sdl\glUniform2ui(input_location input_v0 input_v1)
  ```

  Источник: [SDL_opengl_glext.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1544) · [LMX adapter: image.lm2:28066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28066) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_760b239b050d5a7a).

  <a id="reading-method-capi_760b239b050d5a7a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L28032)

  **Форма вызова [`glUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L28032):**

  ```lm2
  image.gpu\sdl\glUniform2ui64ARB(input_location input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3739) · [LMX adapter: image.lm2:28024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28024)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54fc4e961ec93b4a).

  <a id="reading-method-capi_54fc4e961ec93b4a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L27990)

  **Форма вызова [`glUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L27990):**

  ```lm2
  image.gpu\sdl\glUniform2ui64NV(input_location input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5874) · [LMX adapter: image.lm2:27982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27982)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1bfb01fbbac6bfe).

  <a id="reading-method-capi_f1bfb01fbbac6bfe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L27813)

  **Форма вызова [`glUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L27813):**

  ```lm2
  image.gpu\sdl\glUniform2ui64vARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3743) · [LMX adapter: image.lm2:27797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27797) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_766eb468b0f90192).

  <a id="reading-method-capi_766eb468b0f90192"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L27875)

  **Форма вызова [`glUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L27875):**

  ```lm2
  image.gpu\sdl\glUniform2ui64vNV(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:5878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5878) · [LMX adapter: image.lm2:27859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27859) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a562be31c72d1621).

  <a id="reading-method-capi_a562be31c72d1621"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L28081)

  **Форма вызова [`glUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L28081):**

  ```lm2
  image.gpu\sdl\glUniform2uiEXT(input_location input_v0 input_v1)
  ```

  Источник: [SDL_opengl_glext.h:7909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7909) · [LMX adapter: image.lm2:28066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28066) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c0c93fa08641dfb7).

  <a id="reading-method-capi_c0c93fa08641dfb7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L27747)

  **Форма вызова [`glUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L27747):**

  ```lm2
  image.gpu\sdl\glUniform2uiv(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1548) · [LMX adapter: image.lm2:27718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27718) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5da6e54edf273255).

  <a id="reading-method-capi_5da6e54edf273255"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L27756)

  **Форма вызова [`glUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L27756):**

  ```lm2
  image.gpu\sdl\glUniform2uivEXT(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7913) · [LMX adapter: image.lm2:27718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27718) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3027e54ec6299b06).

  <a id="reading-method-capi_3027e54ec6299b06"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3d`](../../docs/core_catalog/bindings/image.lm2#L26328)

  **Форма вызова [`glUniform3d`](../../docs/core_catalog/bindings/image.lm2#L26328):**

  ```lm2
  image.gpu\sdl\glUniform3d(input_location input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:2064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2064) · [LMX adapter: image.lm2:26319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26319)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc0008f9c28ab042).

  <a id="reading-method-capi_cc0008f9c28ab042"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L27478)

  **Форма вызова [`glUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L27478):**

  ```lm2
  image.gpu\sdl\glUniform3dv(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2068) · [LMX adapter: image.lm2:27455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27455) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51ef3da8d8308d0a).

  <a id="reading-method-capi_51ef3da8d8308d0a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3f`](../../docs/core_catalog/bindings/image.lm2#L26696)

  **Форма вызова [`glUniform3f`](../../docs/core_catalog/bindings/image.lm2#L26696):**

  ```lm2
  image.gpu\sdl\glUniform3f(input_location input_v0 input_v1 input_v2)
  ```

  Источник: [SDL_opengl_glext.h:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1078) · [LMX adapter: image.lm2:26687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26687) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_953bbd1db92e903a).

  <a id="reading-method-capi_953bbd1db92e903a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3fARB`](../../docs/core_catalog/bindings/image.lm2#L26704)

  **Форма вызова [`glUniform3fARB`](../../docs/core_catalog/bindings/image.lm2#L26704):**

  ```lm2
  image.gpu\sdl\glUniform3fARB(input_location input_v0 input_v1 input_v2)
  ```

  Источник: [SDL_opengl_glext.h:4463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4463) · [LMX adapter: image.lm2:26687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26687) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_606dc3f07489b640).

  <a id="reading-method-capi_606dc3f07489b640"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3fv`](../../docs/core_catalog/bindings/image.lm2#L27537)

  **Форма вызова [`glUniform3fv`](../../docs/core_catalog/bindings/image.lm2#L27537):**

  ```lm2
  image.gpu\sdl\glUniform3fv(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1086) · [LMX adapter: image.lm2:27490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27490) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_25822df8c065f951).

  <a id="reading-method-capi_25822df8c065f951"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3fvARB`](../../docs/core_catalog/bindings/image.lm2#L27546)

  **Форма вызова [`glUniform3fvARB`](../../docs/core_catalog/bindings/image.lm2#L27546):**

  ```lm2
  image.gpu\sdl\glUniform3fvARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:4471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4471) · [LMX adapter: image.lm2:27490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27490) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ab5c5b487bb8160).

  <a id="reading-method-capi_4ab5c5b487bb8160"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3i`](../../docs/core_catalog/bindings/image.lm2#L7798)

  **Форма вызова [`glUniform3i`](../../docs/core_catalog/bindings/image.lm2#L7798):**

  ```lm2
  image.gpu\sdl\glUniform3i(input_location input_v0 input_v1 input_v2)
  ```

  Источник: [SDL_opengl_glext.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1082) · [LMX adapter: image.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7790) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e0fd4b4ae93bddf).

  <a id="reading-method-capi_5e0fd4b4ae93bddf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3i64ARB`](../../docs/core_catalog/bindings/image.lm2#L26839)

  **Форма вызова [`glUniform3i64ARB`](../../docs/core_catalog/bindings/image.lm2#L26839):**

  ```lm2
  image.gpu\sdl\glUniform3i64ARB(input_location input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:3732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3732) · [LMX adapter: image.lm2:26830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26830)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78df6599f6c8dff1).

  <a id="reading-method-capi_78df6599f6c8dff1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3i64NV`](../../docs/core_catalog/bindings/image.lm2#L26797)

  **Форма вызова [`glUniform3i64NV`](../../docs/core_catalog/bindings/image.lm2#L26797):**

  ```lm2
  image.gpu\sdl\glUniform3i64NV(input_location input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5867) · [LMX adapter: image.lm2:26788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26788)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ddc09fc6d4e15ef).

  <a id="reading-method-capi_0ddc09fc6d4e15ef"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3i64vARB`](../../docs/core_catalog/bindings/image.lm2#L27671)

  **Форма вызова [`glUniform3i64vARB`](../../docs/core_catalog/bindings/image.lm2#L27671):**

  ```lm2
  image.gpu\sdl\glUniform3i64vARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3736) · [LMX adapter: image.lm2:27648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27648) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f74728b9b200f12e).

  <a id="reading-method-capi_f74728b9b200f12e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L27706)

  **Форма вызова [`glUniform3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L27706):**

  ```lm2
  image.gpu\sdl\glUniform3i64vNV(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:5871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5871) · [LMX adapter: image.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27683) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c05c4c7731450e8).

  <a id="reading-method-capi_1c05c4c7731450e8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3iARB`](../../docs/core_catalog/bindings/image.lm2#L7806)

  **Форма вызова [`glUniform3iARB`](../../docs/core_catalog/bindings/image.lm2#L7806):**

  ```lm2
  image.gpu\sdl\glUniform3iARB(input_location input_v0 input_v1 input_v2)
  ```

  Источник: [SDL_opengl_glext.h:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4467) · [LMX adapter: image.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7790) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d2936b5929303564).

  <a id="reading-method-capi_d2936b5929303564"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3iv`](../../docs/core_catalog/bindings/image.lm2#L27616)

  **Форма вызова [`glUniform3iv`](../../docs/core_catalog/bindings/image.lm2#L27616):**

  ```lm2
  image.gpu\sdl\glUniform3iv(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1090) · [LMX adapter: image.lm2:27569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27569) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e659778ea92dd2da).

  <a id="reading-method-capi_e659778ea92dd2da"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3ivARB`](../../docs/core_catalog/bindings/image.lm2#L27625)

  **Форма вызова [`glUniform3ivARB`](../../docs/core_catalog/bindings/image.lm2#L27625):**

  ```lm2
  image.gpu\sdl\glUniform3ivARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:4475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4475) · [LMX adapter: image.lm2:27569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27569) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c0bb7d8ceda7fc1).

  <a id="reading-method-capi_9c0bb7d8ceda7fc1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3ui`](../../docs/core_catalog/bindings/image.lm2#L28095)

  **Форма вызова [`glUniform3ui`](../../docs/core_catalog/bindings/image.lm2#L28095):**

  ```lm2
  image.gpu\sdl\glUniform3ui(input_location input_v0 input_v1 input_v2)
  ```

  Источник: [SDL_opengl_glext.h:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1545) · [LMX adapter: image.lm2:28086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28086) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a95192749c1c036).

  <a id="reading-method-capi_9a95192749c1c036"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L28046)

  **Форма вызова [`glUniform3ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L28046):**

  ```lm2
  image.gpu\sdl\glUniform3ui64ARB(input_location input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:3740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3740) · [LMX adapter: image.lm2:28037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28037)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a47bfdb3c2ac0ac3).

  <a id="reading-method-capi_a47bfdb3c2ac0ac3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L28004)

  **Форма вызова [`glUniform3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L28004):**

  ```lm2
  image.gpu\sdl\glUniform3ui64NV(input_location input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5875) · [LMX adapter: image.lm2:27995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27995)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3124f9d0b154c559).

  <a id="reading-method-capi_3124f9d0b154c559"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L27820)

  **Форма вызова [`glUniform3ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L27820):**

  ```lm2
  image.gpu\sdl\glUniform3ui64vARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3744) · [LMX adapter: image.lm2:27797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27797) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e3ae3e4f583b1d92).

  <a id="reading-method-capi_e3ae3e4f583b1d92"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L27882)

  **Форма вызова [`glUniform3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L27882):**

  ```lm2
  image.gpu\sdl\glUniform3ui64vNV(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:5879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5879) · [LMX adapter: image.lm2:27859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27859) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f69ca8b2fd80d587).

  <a id="reading-method-capi_f69ca8b2fd80d587"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L28103)

  **Форма вызова [`glUniform3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L28103):**

  ```lm2
  image.gpu\sdl\glUniform3uiEXT(input_location input_v0 input_v1 input_v2)
  ```

  Источник: [SDL_opengl_glext.h:7910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7910) · [LMX adapter: image.lm2:28086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28086) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_394edf82b38dc6bb).

  <a id="reading-method-capi_394edf82b38dc6bb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3uiv`](../../docs/core_catalog/bindings/image.lm2#L27765)

  **Форма вызова [`glUniform3uiv`](../../docs/core_catalog/bindings/image.lm2#L27765):**

  ```lm2
  image.gpu\sdl\glUniform3uiv(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1549) · [LMX adapter: image.lm2:27718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27718) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db5ad1e86541dd83).

  <a id="reading-method-capi_db5ad1e86541dd83"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L27774)

  **Форма вызова [`glUniform3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L27774):**

  ```lm2
  image.gpu\sdl\glUniform3uivEXT(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7914) · [LMX adapter: image.lm2:27718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27718) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ac0c89fa06110bbb).

  <a id="reading-method-capi_ac0c89fa06110bbb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4d`](../../docs/core_catalog/bindings/image.lm2#L26343)

  **Форма вызова [`glUniform4d`](../../docs/core_catalog/bindings/image.lm2#L26343):**

  ```lm2
  image.gpu\sdl\glUniform4d(input_location input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2065) · [LMX adapter: image.lm2:26333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26333)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5de37cec0cb0950).

  <a id="reading-method-capi_c5de37cec0cb0950"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4dv`](../../docs/core_catalog/bindings/image.lm2#L27485)

  **Форма вызова [`glUniform4dv`](../../docs/core_catalog/bindings/image.lm2#L27485):**

  ```lm2
  image.gpu\sdl\glUniform4dv(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2069) · [LMX adapter: image.lm2:27455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27455) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8b819e4f35ea6567).

  <a id="reading-method-capi_8b819e4f35ea6567"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4f`](../../docs/core_catalog/bindings/image.lm2#L26719)

  **Форма вызова [`glUniform4f`](../../docs/core_catalog/bindings/image.lm2#L26719):**

  ```lm2
  image.gpu\sdl\glUniform4f(input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Источник: [SDL_opengl_glext.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1079) · [LMX adapter: image.lm2:26709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26709) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_acae80b7828832c2).

  <a id="reading-method-capi_acae80b7828832c2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4fARB`](../../docs/core_catalog/bindings/image.lm2#L26728)

  **Форма вызова [`glUniform4fARB`](../../docs/core_catalog/bindings/image.lm2#L26728):**

  ```lm2
  image.gpu\sdl\glUniform4fARB(input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Источник: [SDL_opengl_glext.h:4464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4464) · [LMX adapter: image.lm2:26709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26709) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce93fa968f001d9a).

  <a id="reading-method-capi_ce93fa968f001d9a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4fv`](../../docs/core_catalog/bindings/image.lm2#L27555)

  **Форма вызова [`glUniform4fv`](../../docs/core_catalog/bindings/image.lm2#L27555):**

  ```lm2
  image.gpu\sdl\glUniform4fv(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1087) · [LMX adapter: image.lm2:27490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27490) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dd27ef01899cc236).

  <a id="reading-method-capi_dd27ef01899cc236"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4fvARB`](../../docs/core_catalog/bindings/image.lm2#L27564)

  **Форма вызова [`glUniform4fvARB`](../../docs/core_catalog/bindings/image.lm2#L27564):**

  ```lm2
  image.gpu\sdl\glUniform4fvARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:4472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4472) · [LMX adapter: image.lm2:27490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27490) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_628142a39626d7d1).

  <a id="reading-method-capi_628142a39626d7d1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4i`](../../docs/core_catalog/bindings/image.lm2#L7819)

  **Форма вызова [`glUniform4i`](../../docs/core_catalog/bindings/image.lm2#L7819):**

  ```lm2
  image.gpu\sdl\glUniform4i(input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Источник: [SDL_opengl_glext.h:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1083) · [LMX adapter: image.lm2:7810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7810) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eca0ec73394edbd5).

  <a id="reading-method-capi_eca0ec73394edbd5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4i64ARB`](../../docs/core_catalog/bindings/image.lm2#L26854)

  **Форма вызова [`glUniform4i64ARB`](../../docs/core_catalog/bindings/image.lm2#L26854):**

  ```lm2
  image.gpu\sdl\glUniform4i64ARB(input_location input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:3733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3733) · [LMX adapter: image.lm2:26844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26844)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_609fa41e55d1d10d).

  <a id="reading-method-capi_609fa41e55d1d10d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4i64NV`](../../docs/core_catalog/bindings/image.lm2#L26812)

  **Форма вызова [`glUniform4i64NV`](../../docs/core_catalog/bindings/image.lm2#L26812):**

  ```lm2
  image.gpu\sdl\glUniform4i64NV(input_location input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:5868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5868) · [LMX adapter: image.lm2:26802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26802)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea27f7df91a5f2be).

  <a id="reading-method-capi_ea27f7df91a5f2be"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4i64vARB`](../../docs/core_catalog/bindings/image.lm2#L27678)

  **Форма вызова [`glUniform4i64vARB`](../../docs/core_catalog/bindings/image.lm2#L27678):**

  ```lm2
  image.gpu\sdl\glUniform4i64vARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3737) · [LMX adapter: image.lm2:27648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27648) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7f898afafb7366e).

  <a id="reading-method-capi_d7f898afafb7366e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L27713)

  **Форма вызова [`glUniform4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L27713):**

  ```lm2
  image.gpu\sdl\glUniform4i64vNV(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5872) · [LMX adapter: image.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27683) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a84f3ac7c8aef170).

  <a id="reading-method-capi_a84f3ac7c8aef170"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4iARB`](../../docs/core_catalog/bindings/image.lm2#L7828)

  **Форма вызова [`glUniform4iARB`](../../docs/core_catalog/bindings/image.lm2#L7828):**

  ```lm2
  image.gpu\sdl\glUniform4iARB(input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Источник: [SDL_opengl_glext.h:4468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4468) · [LMX adapter: image.lm2:7810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7810) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_986d0ad8f1b3bdd2).

  <a id="reading-method-capi_986d0ad8f1b3bdd2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4iv`](../../docs/core_catalog/bindings/image.lm2#L27634)

  **Форма вызова [`glUniform4iv`](../../docs/core_catalog/bindings/image.lm2#L27634):**

  ```lm2
  image.gpu\sdl\glUniform4iv(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1091) · [LMX adapter: image.lm2:27569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27569) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e295950af4f2cbac).

  <a id="reading-method-capi_e295950af4f2cbac"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4ivARB`](../../docs/core_catalog/bindings/image.lm2#L27643)

  **Форма вызова [`glUniform4ivARB`](../../docs/core_catalog/bindings/image.lm2#L27643):**

  ```lm2
  image.gpu\sdl\glUniform4ivARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:4476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4476) · [LMX adapter: image.lm2:27569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27569) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_621cd0510ca514c8).

  <a id="reading-method-capi_621cd0510ca514c8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4ui`](../../docs/core_catalog/bindings/image.lm2#L28118)

  **Форма вызова [`glUniform4ui`](../../docs/core_catalog/bindings/image.lm2#L28118):**

  ```lm2
  image.gpu\sdl\glUniform4ui(input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Источник: [SDL_opengl_glext.h:1546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1546) · [LMX adapter: image.lm2:28108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28108) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c88bfb3db2004066).

  <a id="reading-method-capi_c88bfb3db2004066"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L28061)

  **Форма вызова [`glUniform4ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L28061):**

  ```lm2
  image.gpu\sdl\glUniform4ui64ARB(input_location input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:3741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3741) · [LMX adapter: image.lm2:28051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28051)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0883894a9fdd6079).

  <a id="reading-method-capi_0883894a9fdd6079"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L28019)

  **Форма вызова [`glUniform4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L28019):**

  ```lm2
  image.gpu\sdl\glUniform4ui64NV(input_location input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:5876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5876) · [LMX adapter: image.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28009)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09364340b3906922).

  <a id="reading-method-capi_09364340b3906922"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L27827)

  **Форма вызова [`glUniform4ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L27827):**

  ```lm2
  image.gpu\sdl\glUniform4ui64vARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3745) · [LMX adapter: image.lm2:27797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27797) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b2aa9c68f21d19fe).

  <a id="reading-method-capi_b2aa9c68f21d19fe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L27889)

  **Форма вызова [`glUniform4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L27889):**

  ```lm2
  image.gpu\sdl\glUniform4ui64vNV(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:5880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5880) · [LMX adapter: image.lm2:27859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27859) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3019cd9641d645e2).

  <a id="reading-method-capi_3019cd9641d645e2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L28127)

  **Форма вызова [`glUniform4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L28127):**

  ```lm2
  image.gpu\sdl\glUniform4uiEXT(input_location input_v0 input_v1 input_v2 input_v3)
  ```

  Источник: [SDL_opengl_glext.h:7911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7911) · [LMX adapter: image.lm2:28108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28108) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e29ab3319b8aa5e6).

  <a id="reading-method-capi_e29ab3319b8aa5e6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4uiv`](../../docs/core_catalog/bindings/image.lm2#L27783)

  **Форма вызова [`glUniform4uiv`](../../docs/core_catalog/bindings/image.lm2#L27783):**

  ```lm2
  image.gpu\sdl\glUniform4uiv(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1550) · [LMX adapter: image.lm2:27718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27718) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_68cd0eff6a48415a).

  <a id="reading-method-capi_68cd0eff6a48415a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniform4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L27792)

  **Форма вызова [`glUniform4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L27792):**

  ```lm2
  image.gpu\sdl\glUniform4uivEXT(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7915) · [LMX adapter: image.lm2:27718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27718) · [glUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b409a378a441483e).

  <a id="reading-method-capi_b409a378a441483e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L38006)

  **Форма вызова [`glUniformBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L38006):**

  ```lm2
  image.gpu\sdl\glUniformBufferEXT(input_program input_location input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:6813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6813) · [LMX adapter: image.lm2:37997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37997) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a702bfddd837f71).

  <a id="reading-method-capi_7a702bfddd837f71"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformHandleui64ARB`](../../docs/core_catalog/bindings/image.lm2#L27926)

  **Форма вызова [`glUniformHandleui64ARB`](../../docs/core_catalog/bindings/image.lm2#L27926):**

  ```lm2
  image.gpu\sdl\glUniformHandleui64ARB(input_location input_value)
  ```

  Источник: [SDL_opengl_glext.h:3237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3237) · [LMX adapter: image.lm2:27919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27919)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_398df7808392bfe5).

  <a id="reading-method-capi_398df7808392bfe5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformHandleui64IMG`](../../docs/core_catalog/bindings/image.lm2#L27943)

  **Форма вызова [`glUniformHandleui64IMG`](../../docs/core_catalog/bindings/image.lm2#L27943):**

  ```lm2
  image.gpu\sdl\glUniformHandleui64IMG(input_location input_value)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2389) · [LMX adapter: image.lm2:27936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27936)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e7c9973827616832).

  <a id="reading-method-capi_e7c9973827616832"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformHandleui64NV`](../../docs/core_catalog/bindings/image.lm2#L27932)

  **Форма вызова [`glUniformHandleui64NV`](../../docs/core_catalog/bindings/image.lm2#L27932):**

  ```lm2
  image.gpu\sdl\glUniformHandleui64NV(input_location input_value)
  ```

  Источник: [SDL_opengl_glext.h:9905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9905) · [LMX adapter: image.lm2:27919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27919)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c0e3074c49fd431f).

  <a id="reading-method-capi_c0e3074c49fd431f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformHandleui64vARB`](../../docs/core_catalog/bindings/image.lm2#L27834)

  **Форма вызова [`glUniformHandleui64vARB`](../../docs/core_catalog/bindings/image.lm2#L27834):**

  ```lm2
  image.gpu\sdl\glUniformHandleui64vARB(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3238) · [LMX adapter: image.lm2:27797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27797)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8a7f0bfe1ac09ee2).

  <a id="reading-method-capi_8a7f0bfe1ac09ee2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformHandleui64vIMG`](../../docs/core_catalog/bindings/image.lm2#L27854)

  **Форма вызова [`glUniformHandleui64vIMG`](../../docs/core_catalog/bindings/image.lm2#L27854):**

  ```lm2
  image.gpu\sdl\glUniformHandleui64vIMG(input_location input_count input_value)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2390) · [LMX adapter: image.lm2:27845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27845)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a137c5a9863a7ee).

  <a id="reading-method-capi_1a137c5a9863a7ee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformHandleui64vNV`](../../docs/core_catalog/bindings/image.lm2#L27841)

  **Форма вызова [`glUniformHandleui64vNV`](../../docs/core_catalog/bindings/image.lm2#L27841):**

  ```lm2
  image.gpu\sdl\glUniformHandleui64vNV(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:9906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9906) · [LMX adapter: image.lm2:27797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27797)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24ee81efc2052449).

  <a id="reading-method-capi_24ee81efc2052449"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformSubroutinesuiv`](../../docs/core_catalog/bindings/image.lm2#L21965)

  **Форма вызова [`glUniformSubroutinesuiv`](../../docs/core_catalog/bindings/image.lm2#L21965):**

  ```lm2
  image.gpu\sdl\glUniformSubroutinesuiv(input_shadertype input_count input_indices)
  ```

  Источник: [SDL_opengl_glext.h:2085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2085) · [LMX adapter: image.lm2:21953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21953) · [glUniformSubroutines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniformSubroutines.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c083af4c4a935335).

  <a id="reading-method-capi_c083af4c4a935335"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformui64NV`](../../docs/core_catalog/bindings/image.lm2#L27966)

  **Форма вызова [`glUniformui64NV`](../../docs/core_catalog/bindings/image.lm2#L27966):**

  ```lm2
  image.gpu\sdl\glUniformui64NV(input_location input_value)
  ```

  Источник: [SDL_opengl_glext.h:11401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11401) · [LMX adapter: image.lm2:27959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27959)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a99b76077edf7574).

  <a id="reading-method-capi_a99b76077edf7574"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L27896)

  **Форма вызова [`glUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L27896):**

  ```lm2
  image.gpu\sdl\glUniformui64vNV(input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:11402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11402) · [LMX adapter: image.lm2:27859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27859)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4487d77ca98a517a).

  <a id="reading-method-capi_4487d77ca98a517a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\scb_apply_uniforms`](../../docs/core_catalog/bindings/image.lm2#L55234)

  записать команду применения униформы

  **Форма вызова [`scb_apply_uniforms`](../../docs/core_catalog/bindings/image.lm2#L55234):**

  ```lm2
  image.gpu\sokol\scb_apply_uniforms(input_cb input_ub_slot input_data)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1384) · [LMX adapter: image.lm2:55225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55225)

  Источник: [sokol_cmdbuf.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-429) · [LMX adapter: image.lm2:55225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55225) · [sokol_cmdbuf.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-430) · [LMX adapter: image.lm2:55225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55225)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0b23ca2b2e7d7f79).

  <a id="reading-method-capi_0b23ca2b2e7d7f79"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_apply_uniforms`](../../docs/core_catalog/bindings/image.lm2#L55015)

  **Форма вызова [`sg_apply_uniforms`](../../docs/core_catalog/bindings/image.lm2#L55015):**

  ```lm2
  image.gpu\sokol\sg_apply_uniforms(input_ub_slot input_data)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29711) · [LMX adapter: image.lm2:55009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55009)

  Источник: [sokol_gfx.h:6318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6318) · [LMX adapter: image.lm2:55009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55009) · [sokol_gfx.h:6318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6318) · [LMX adapter: image.lm2:55009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55009)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1f513f20dc749dec).

  <a id="reading-method-capi_1f513f20dc749dec"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-shaders-program-storage"></a>
### Загрузка и размещение программы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `shader`, `programs` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `pEntryPoint`, `pConstantIndex`, `pConstantValue`, `numSpecializationConstants` | Точка входа SPIR-V и параллельные массивы номеров/значений констант специализации с их количеством. |
| `n` | Количество объектов/ёмкость списка и выходные признаки размещения в памяти GPU. |

- [`image.gpu\glRequestResidentProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L29473)

  **Форма вызова [`glRequestResidentProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L29473):**

  ```lm2
  image.gpu\sdl\glRequestResidentProgramsNV(input_n input_programs)
  ```

  <a id="worked-capi_170fc4990ec6d6cb"></a>
  **Пример на LMX · `glRequestResidentProgramsNV`**

  Посчитаем вызовы `glRequestResidentProgramsNV` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glRequestResidentProgramsNV(n programs)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:12104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12104) · [LMX adapter: image.lm2:29454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29454) · [gl.xml:22778](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_170fc4990ec6d6cb).

  <a id="reading-method-capi_170fc4990ec6d6cb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSpecializeShader`](../../docs/core_catalog/bindings/image.lm2#L42140)

  **Форма вызова [`glSpecializeShader`](../../docs/core_catalog/bindings/image.lm2#L42140):**

  ```lm2
  image.gpu\sdl\glSpecializeShader(input_shader input_pEntryPoint input_numSpecializationConstants input_pConstantIndex input_pConstantValue)
  ```

  Источник: [SDL_opengl_glext.h:3171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3171) · [LMX adapter: image.lm2:42128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42128) · [gl.xml:23546](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23546)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9defd32a66ec1c31).

  <a id="reading-method-capi_9defd32a66ec1c31"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSpecializeShaderARB`](../../docs/core_catalog/bindings/image.lm2#L42149)

  **Форма вызова [`glSpecializeShaderARB`](../../docs/core_catalog/bindings/image.lm2#L42149):**

  ```lm2
  image.gpu\sdl\glSpecializeShaderARB(input_shader input_pEntryPoint input_numSpecializationConstants input_pConstantIndex input_pConstantValue)
  ```

  Источник: [SDL_opengl_glext.h:3672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3672) · [LMX adapter: image.lm2:42128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42128) · [gl.xml:23554](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23554)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2e402b09ecdafc4).

  <a id="reading-method-capi_c2e402b09ecdafc4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-shaders-program-params"></a>
### Параметры программ расширений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Программа, категория/номер параметра, номер привязки или слова параметра. |
| `limit` | Предельное число вершин, которое программа может сформировать. |

- [`image.gpu\glProgramVertexLimitNV`](../../docs/core_catalog/bindings/image.lm2#L18279)

  **Форма вызова [`glProgramVertexLimitNV`](../../docs/core_catalog/bindings/image.lm2#L18279):**

  ```lm2
  image.gpu\sdl\glProgramVertexLimitNV(input_target input_limit)
  ```

  <a id="worked-capi_9652e5b745440b7a"></a>
  **Пример на LMX · `glProgramVertexLimitNV`**

  Посчитаем вызовы `glProgramVertexLimitNV` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glProgramVertexLimitNV(target limit)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:10413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10413) · [LMX adapter: image.lm2:18272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18272) · [gl.xml:22071](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22071)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9652e5b745440b7a).

  <a id="reading-method-capi_9652e5b745440b7a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-shaders-components"></a>
### Компоненты и перестановки значений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `res`, `in` | Регистр результата, источник и индекс извлекаемой/вставляемой компоненты. |
| `outX`, `outY`, `outZ`, `outW` | Выбор компонентов источника для компонент результата X/Y/Z/W. |
| `index`, `swizzlex`, `swizzley`, `swizzlez`, `swizzlew` | Индекс viewport и перестановка/знаки его четырёх координат. |

- [`image.gpu\glSwizzleEXT`](../../docs/core_catalog/bindings/image.lm2#L40415)

  **Форма вызова [`glSwizzleEXT`](../../docs/core_catalog/bindings/image.lm2#L40415):**

  ```lm2
  image.gpu\sdl\glSwizzleEXT(input_res input_in input_outX input_outY input_outZ input_outW)
  ```

  Источник: [SDL_opengl_glext.h:9293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9293) · [LMX adapter: image.lm2:40404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40404) · [gl.xml:23755](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23755)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2fa9f5c62ed9ca66).

  <a id="reading-method-capi_2fa9f5c62ed9ca66"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glViewportSwizzleNV`](../../docs/core_catalog/bindings/image.lm2#L31016)

  **Форма вызова [`glViewportSwizzleNV`](../../docs/core_catalog/bindings/image.lm2#L31016):**

  ```lm2
  image.gpu\sdl\glViewportSwizzleNV(input_index input_swizzlex input_swizzley input_swizzlez input_swizzlew)
  ```

  <a id="worked-capi_9714d42c8d32bca2"></a>
  **Пример на LMX · `glViewportSwizzleNV`**

  Посчитаем вызовы `glViewportSwizzleNV` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glViewportSwizzleNV(index swizzlex swizzley swizzlez swizzlew)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:12249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12249) · [LMX adapter: image.lm2:31006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31006) · [gl.xml:29227](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29227)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9714d42c8d32bca2).

  <a id="reading-method-capi_9714d42c8d32bca2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-shaders-variants"></a>
### Константы и вариантные входы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `dst` | Идентификатор константы или variant-входа. |
| `type`, `value`, `addr` | Тип компонента и массив значения либо выходное место адреса данных. |
| `buffer`, `offset`, `stride` | Буфер, начальное смещение и шаг между записями в байтах. |

- [`image.gpu\glSetFragmentShaderConstantATI`](../../docs/core_catalog/bindings/image.lm2#L42318)

  **Форма вызова [`glSetFragmentShaderConstantATI`](../../docs/core_catalog/bindings/image.lm2#L42318):**

  ```lm2
  image.gpu\sdl\glSetFragmentShaderConstantATI(input_dst input_value)
  ```

  Источник: [SDL_opengl_glext.h:6517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6517) · [LMX adapter: image.lm2:42311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42311) · [gl.xml:23411](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23411)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48b6b4629ddc2154).

  <a id="reading-method-capi_48b6b4629ddc2154"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSetInvariantEXT`](../../docs/core_catalog/bindings/image.lm2#L33278)

  **Форма вызова [`glSetInvariantEXT`](../../docs/core_catalog/bindings/image.lm2#L33278):**

  ```lm2
  image.gpu\sdl\glSetInvariantEXT(input_id input_type input_addr)
  ```

  Источник: [SDL_opengl_glext.h:9298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9298) · [LMX adapter: image.lm2:33269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33269) · [gl.xml:23416](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23416)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42d629941ff8ab89).

  <a id="reading-method-capi_42d629941ff8ab89"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSetLocalConstantEXT`](../../docs/core_catalog/bindings/image.lm2#L33285)

  **Форма вызова [`glSetLocalConstantEXT`](../../docs/core_catalog/bindings/image.lm2#L33285):**

  ```lm2
  image.gpu\sdl\glSetLocalConstantEXT(input_id input_type input_addr)
  ```

  Источник: [SDL_opengl_glext.h:9299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9299) · [LMX adapter: image.lm2:33269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33269) · [gl.xml:23422](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23422)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_890f2eb71fedeab5).

  <a id="reading-method-capi_890f2eb71fedeab5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVariantArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L32535)

  **Форма вызова [`glVariantArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L32535):**

  ```lm2
  image.gpu\sdl\glVariantArrayObjectATI(input_id input_type input_stride input_buffer input_offset)
  ```

  Источник: [SDL_opengl_glext.h:6643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6643) · [LMX adapter: image.lm2:32523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32523) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dcf43400f79b025d).

  <a id="reading-method-capi_dcf43400f79b025d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVariantPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L33099)

  **Форма вызова [`glVariantPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L33099):**

  ```lm2
  image.gpu\sdl\glVariantPointerEXT(input_id input_type input_stride input_addr)
  ```

  Источник: [SDL_opengl_glext.h:9308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9308) · [LMX adapter: image.lm2:33088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33088) · [gl.xml:26773](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26773)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e594e29f9d0fd4b).

  <a id="reading-method-capi_6e594e29f9d0fd4b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVariantbvEXT`](../../docs/core_catalog/bindings/image.lm2#L41998)

  **Форма вызова [`glVariantbvEXT`](../../docs/core_catalog/bindings/image.lm2#L41998):**

  ```lm2
  image.gpu\sdl\glVariantbvEXT(input_id input_addr)
  ```

  <a id="worked-capi_9989391b43226bee"></a>
  **Пример на LMX · `glVariantbvEXT`**

  Посчитаем вызовы `glVariantbvEXT` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glVariantbvEXT(id addr)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:9300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9300) · [LMX adapter: image.lm2:41991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41991) · [gl.xml:26780](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26780)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9989391b43226bee).

  <a id="reading-method-capi_9989391b43226bee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVariantdvEXT`](../../docs/core_catalog/bindings/image.lm2#L42161)

  **Форма вызова [`glVariantdvEXT`](../../docs/core_catalog/bindings/image.lm2#L42161):**

  ```lm2
  image.gpu\sdl\glVariantdvEXT(input_id input_addr)
  ```

  Источник: [SDL_opengl_glext.h:9304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9304) · [LMX adapter: image.lm2:42154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42154) · [gl.xml:26785](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26785)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b891c197b016159).

  <a id="reading-method-capi_2b891c197b016159"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVariantfvEXT`](../../docs/core_catalog/bindings/image.lm2#L42329)

  **Форма вызова [`glVariantfvEXT`](../../docs/core_catalog/bindings/image.lm2#L42329):**

  ```lm2
  image.gpu\sdl\glVariantfvEXT(input_id input_addr)
  ```

  Источник: [SDL_opengl_glext.h:9303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9303) · [LMX adapter: image.lm2:42322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42322) · [gl.xml:26790](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26790)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_065a954e296740c2).

  <a id="reading-method-capi_065a954e296740c2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVariantivEXT`](../../docs/core_catalog/bindings/image.lm2#L42486)

  **Форма вызова [`glVariantivEXT`](../../docs/core_catalog/bindings/image.lm2#L42486):**

  ```lm2
  image.gpu\sdl\glVariantivEXT(input_id input_addr)
  ```

  Источник: [SDL_opengl_glext.h:9302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9302) · [LMX adapter: image.lm2:42479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42479) · [gl.xml:26795](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26795)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1809cdb7d7a707a6).

  <a id="reading-method-capi_1809cdb7d7a707a6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVariantsvEXT`](../../docs/core_catalog/bindings/image.lm2#L42663)

  **Форма вызова [`glVariantsvEXT`](../../docs/core_catalog/bindings/image.lm2#L42663):**

  ```lm2
  image.gpu\sdl\glVariantsvEXT(input_id input_addr)
  ```

  Источник: [SDL_opengl_glext.h:9301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9301) · [LMX adapter: image.lm2:42656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42656) · [gl.xml:26800](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26800)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_755dad40e3086bb8).

  <a id="reading-method-capi_755dad40e3086bb8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVariantubvEXT`](../../docs/core_catalog/bindings/image.lm2#L42792)

  **Форма вызова [`glVariantubvEXT`](../../docs/core_catalog/bindings/image.lm2#L42792):**

  ```lm2
  image.gpu\sdl\glVariantubvEXT(input_id input_addr)
  ```

  Источник: [SDL_opengl_glext.h:9305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9305) · [LMX adapter: image.lm2:42785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42785) · [gl.xml:26805](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26805)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5b64af263bccbd8c).

  <a id="reading-method-capi_5b64af263bccbd8c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVariantuivEXT`](../../docs/core_catalog/bindings/image.lm2#L42858)

  **Форма вызова [`glVariantuivEXT`](../../docs/core_catalog/bindings/image.lm2#L42858):**

  ```lm2
  image.gpu\sdl\glVariantuivEXT(input_id input_addr)
  ```

  Источник: [SDL_opengl_glext.h:9307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9307) · [LMX adapter: image.lm2:42851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42851) · [gl.xml:26810](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26810)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00ec1b29816b3d45).

  <a id="reading-method-capi_00ec1b29816b3d45"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVariantusvEXT`](../../docs/core_catalog/bindings/image.lm2#L42995)

  **Форма вызова [`glVariantusvEXT`](../../docs/core_catalog/bindings/image.lm2#L42995):**

  ```lm2
  image.gpu\sdl\glVariantusvEXT(input_id input_addr)
  ```

  Источник: [SDL_opengl_glext.h:9306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9306) · [LMX adapter: image.lm2:42988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42988) · [gl.xml:26815](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26815)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b099d5c0574833b8).

  <a id="reading-method-capi_b099d5c0574833b8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
