# Шейдеры, программы и uniform — 2

Шейдеры, программы и uniform — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L50695) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2277) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-shaders"></a>
## Шейдеры, программы и uniform

Шейдер описывает одну стадию вычислений, программа объединяет стадии. Uniform передаёт небольшие общие параметры: числа, векторы и матрицы. Сначала подготовьте программу, затем получите нужные параметры и задайте их значения.

Параметры кадра можно подготовить в обычной структуре LMX. Здесь заданы прозрачность и единичная матрица 4 × 4; передача в uniform использует соответствующую раскладку шейдера.

```lmx
FrameParameters:
    float: opacity 0.75
    [4][4]float: transform [[1.0 0.0 0.0 0.0] [0.0 1.0 0.0 0.0] [0.0 0.0 1.0 0.0] [0.0 0.0 0.0 1.0]]
```

<a id="family-shaders-lifetime"></a>
### Создание и компиляция

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `shader`, `shaderObj`, `shaders`, `shd` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `desc` | Стадия shader и описание создаваемого объекта: исходный код/байткод, точка входа и ресурсы. |
| `string`, `count`, `length`, `binary`, `binaryFormat` | Массив строк исходника и их длины либо бинарный код с длиной и форматом. count у ShaderSource — число строк, у ShaderBinary — число shader-объектов. |

- [`image\gpu\glReleaseShaderCompiler`](../../docs/core_catalog/bindings/image.lm2#L44273)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReleaseShaderCompiler()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:2230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2230)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4a7e5c217428b3ed).

- [`image\gpu\glShaderBinary`](../../docs/core_catalog/bindings/image.lm2#L27483)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glShaderBinary(count := input_count; shaders := input_shaders; binaryFormat := input_binaryFormat; binary := input_binary; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2231)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b5d0ae857aa282c).

- [`image\gpu\glShaderSource`](../../docs/core_catalog/bindings/image.lm2#L37194)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glShaderSource(shader := input_shader; count := input_count; string := input_string; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1074)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d35f8340d43c7f7).

- [`image\gpu\glShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L24534)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glShaderSourceARB(shaderObj := input_shaderObj; count := input_count; string := input_string; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4454)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e40bf5493f95cb3c).

- [`image\gpu\sg_alloc_shader`](../../docs/core_catalog/bindings/image.lm2#L54323)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_alloc_shader()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gfx.h:6394](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6394)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7782fbd68a4798e7).

- [`image\gpu\sg_dealloc_shader`](../../docs/core_catalog/bindings/image.lm2#L52004)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_dealloc_shader(shd := input_shd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6400](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6400)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_cb5d62c61610ace1).

- [`image\gpu\sg_destroy_shader`](../../docs/core_catalog/bindings/image.lm2#L52009)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_destroy_shader(shd := input_shd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6306](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6306)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8dde7e5d47f86f55).

- [`image\gpu\sg_fail_shader`](../../docs/core_catalog/bindings/image.lm2#L52014)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_fail_shader(shd := input_shd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6418](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6418)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_28c9d4493e8c0fb7).

- [`image\gpu\sg_init_shader`](../../docs/core_catalog/bindings/image.lm2#L53365)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_init_shader(shd := input_shd; desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6406](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6406)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_37749d756578ae63).

- [`image\gpu\sg_make_shader`](../../docs/core_catalog/bindings/image.lm2#L51133)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_make_shader(desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6300](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6300)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_85ba67e1db2b469a).

- [`image\gpu\sg_uninit_shader`](../../docs/core_catalog/bindings/image.lm2#L52019)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_uninit_shader(shd := input_shd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6412](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6412)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e33ca8d1e706e454).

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

- [`image\gpu\glShaderOp1EXT`](../../docs/core_catalog/bindings/image.lm2#L21799)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glShaderOp1EXT(op := input_op; res := input_res; arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46fed150fa6b3e2c).

- [`image\gpu\glShaderOp2EXT`](../../docs/core_catalog/bindings/image.lm2#L22150)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glShaderOp2EXT(op := input_op; res := input_res; arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51e27a8a6bfbccdd).

- [`image\gpu\glShaderOp3EXT`](../../docs/core_catalog/bindings/image.lm2#L22168)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glShaderOp3EXT(op := input_op; res := input_res; arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de2ab49a01d0ef90).

- [`image\gpu\glShaderStorageBlockBinding`](../../docs/core_catalog/bindings/image.lm2#L7167)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glShaderStorageBlockBinding(program := input_program; storageBlockIndex := input_storageBlockIndex; storageBlockBinding := input_storageBlockBinding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2791)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98f027aef250ff03).

- [`image\gpu\glUniformBlockBinding`](../../docs/core_catalog/bindings/image.lm2#L7232)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformBlockBinding(program := input_program; uniformBlockIndex := input_uniformBlockIndex; uniformBlockBinding := input_uniformBlockBinding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1676)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2330d1af67b280ed).

- [`image\gpu\glUseProgram`](../../docs/core_catalog/bindings/image.lm2#L7205)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUseProgram(program := input_program)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1075)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64846c70ade8bb67).

- [`image\gpu\glUseProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L5441)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUseProgramObjectARB(programObj := input_programObj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4459)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a24599f0281b031).

- [`image\gpu\glUseProgramStages`](../../docs/core_catalog/bindings/image.lm2#L28233)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUseProgramStages(pipeline := input_pipeline; stages := input_stages; program := input_program)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2238)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2de73d4c0614ef89).

- [`image\gpu\glUseProgramStagesEXT`](../../docs/core_catalog/bindings/image.lm2#L28246)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUseProgramStagesEXT(pipeline := input_pipeline; stages := input_stages; program := input_program)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1930)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edb4097e6287df72).

- [`image\gpu\glUseShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L21112)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUseShaderProgramEXT(type := input_type; program := input_program)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8433)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69238087e58ca790).

- [`image\gpu\glValidateProgram`](../../docs/core_catalog/bindings/image.lm2#L7210)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glValidateProgram(program := input_program)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1095)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_27615fe3ed2792e6).

- [`image\gpu\glValidateProgramARB`](../../docs/core_catalog/bindings/image.lm2#L5446)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glValidateProgramARB(programObj := input_programObj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4460)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b6818379f44cd78).

- [`image\gpu\glValidateProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L7114)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glValidateProgramPipeline(pipeline := input_pipeline)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2296)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ffee6a45b8d20c3).

- [`image\gpu\glValidateProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L7137)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glValidateProgramPipelineEXT(pipeline := input_pipeline)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1931)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_705c842f45e7afff).

<a id="family-shaders-matrix"></a>
### Матрицы uniform

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `transpose` | В OpenGL false читает компоненты по столбцам, true транспонирует вход по строкам. В OpenGL ES передаётся false. |
| `program`, `location` | Программа и location матрицы либо начала массива матриц. |
| `count`, `value` | Число матриц и их последовательные компоненты. В имени MatrixCxR C означает число столбцов, R — число строк. |

- [`image\gpu\glProgramUniformMatrix2dv`](../../docs/core_catalog/bindings/image.lm2#L35126)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2dv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2281)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9141a6745e31abe2).

- [`image\gpu\glProgramUniformMatrix2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35135)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2dvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7586)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dfec1c9dc32df5c4).

- [`image\gpu\glProgramUniformMatrix2fv`](../../docs/core_catalog/bindings/image.lm2#L34955)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2fv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2278)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fa68c3409d2680a).

- [`image\gpu\glProgramUniformMatrix2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L34964)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2fvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7480)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_402b6872a11b66f2).

- [`image\gpu\glProgramUniformMatrix2x3dv`](../../docs/core_catalog/bindings/image.lm2#L35144)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2x3dv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a6f60f7e33b3089).

- [`image\gpu\glProgramUniformMatrix2x3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35153)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2x3dvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7589)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7bb60b581f4f7c25).

- [`image\gpu\glProgramUniformMatrix2x3fv`](../../docs/core_catalog/bindings/image.lm2#L34973)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2x3fv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2284)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d86bc60a2c6a42e6).

- [`image\gpu\glProgramUniformMatrix2x3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L34982)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2x3fvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7483)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3036c7c8d4842f5f).

- [`image\gpu\glProgramUniformMatrix2x4dv`](../../docs/core_catalog/bindings/image.lm2#L35162)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2x4dv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7427b743a6ef2aef).

- [`image\gpu\glProgramUniformMatrix2x4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35171)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2x4dvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7590)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4bc3129748295cd8).

- [`image\gpu\glProgramUniformMatrix2x4fv`](../../docs/core_catalog/bindings/image.lm2#L34991)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2x4fv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2286)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c7f8f9e257017947).

- [`image\gpu\glProgramUniformMatrix2x4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35000)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix2x4fvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7485)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e724a4f2c6b46413).

- [`image\gpu\glProgramUniformMatrix3dv`](../../docs/core_catalog/bindings/image.lm2#L35180)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3dv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_535300a229a2b42e).

- [`image\gpu\glProgramUniformMatrix3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35189)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3dvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7587)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_454e092234c21502).

- [`image\gpu\glProgramUniformMatrix3fv`](../../docs/core_catalog/bindings/image.lm2#L35009)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3fv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2279)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a36380775b0ccf9).

- [`image\gpu\glProgramUniformMatrix3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35018)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3fvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7481)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fcb247b814486909).

- [`image\gpu\glProgramUniformMatrix3x2dv`](../../docs/core_catalog/bindings/image.lm2#L35198)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3x2dv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_955532e7eb3cd99e).

- [`image\gpu\glProgramUniformMatrix3x2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35207)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3x2dvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7591)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1cd6b12b5f30e317).

- [`image\gpu\glProgramUniformMatrix3x2fv`](../../docs/core_catalog/bindings/image.lm2#L35027)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3x2fv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2285)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aac420e29c7974e4).

- [`image\gpu\glProgramUniformMatrix3x2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35036)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3x2fvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd48e0bbe9355572).

- [`image\gpu\glProgramUniformMatrix3x4dv`](../../docs/core_catalog/bindings/image.lm2#L35216)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3x4dv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2294)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a739bf3fc5f544f).

- [`image\gpu\glProgramUniformMatrix3x4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35225)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3x4dvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7592)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e34ae1cc8fc65f98).

- [`image\gpu\glProgramUniformMatrix3x4fv`](../../docs/core_catalog/bindings/image.lm2#L35045)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3x4fv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2288)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_45c9735ba5ce5651).

- [`image\gpu\glProgramUniformMatrix3x4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35054)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix3x4fvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7487)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a4c6e199f0d2188).

- [`image\gpu\glProgramUniformMatrix4dv`](../../docs/core_catalog/bindings/image.lm2#L35234)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4dv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2283)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6411f6b9d9b0e777).

- [`image\gpu\glProgramUniformMatrix4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35243)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4dvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7588)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d51509084fe80ee5).

- [`image\gpu\glProgramUniformMatrix4fv`](../../docs/core_catalog/bindings/image.lm2#L35063)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4fv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2280)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95f6b1a46deaed90).

- [`image\gpu\glProgramUniformMatrix4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35072)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4fvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_827765199d332483).

- [`image\gpu\glProgramUniformMatrix4x2dv`](../../docs/core_catalog/bindings/image.lm2#L35252)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4x2dv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2293)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40a2b5d3f6795f97).

- [`image\gpu\glProgramUniformMatrix4x2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35261)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4x2dvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f14a6cc6d367550f).

- [`image\gpu\glProgramUniformMatrix4x2fv`](../../docs/core_catalog/bindings/image.lm2#L35081)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4x2fv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2287)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_166012bb7f5b16a1).

- [`image\gpu\glProgramUniformMatrix4x2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35090)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4x2fvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7486)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5320672310de0ee1).

- [`image\gpu\glProgramUniformMatrix4x3dv`](../../docs/core_catalog/bindings/image.lm2#L35270)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4x3dv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2295)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a28396caa9bb6ab7).

- [`image\gpu\glProgramUniformMatrix4x3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35279)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4x3dvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7594)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f66d10fd764bb31c).

- [`image\gpu\glProgramUniformMatrix4x3fv`](../../docs/core_catalog/bindings/image.lm2#L35099)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4x3fv(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2289)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6921f9c90e623556).

- [`image\gpu\glProgramUniformMatrix4x3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35108)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformMatrix4x3fvEXT(program := input_program; location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7488)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80e1d10b9b9bfa32).

- [`image\gpu\glUniformMatrix2dv`](../../docs/core_catalog/bindings/image.lm2#L25659)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix2dv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2070)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12f13f4f35bd91f9).

- [`image\gpu\glUniformMatrix2fv`](../../docs/core_catalog/bindings/image.lm2#L25500)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix2fv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1092)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_419285d58dfbea65).

- [`image\gpu\glUniformMatrix2fvARB`](../../docs/core_catalog/bindings/image.lm2#L25508)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix2fvARB(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4477)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57e6da802c16ce07).

- [`image\gpu\glUniformMatrix2x3dv`](../../docs/core_catalog/bindings/image.lm2#L25667)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix2x3dv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2073)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc393402d723ee19).

- [`image\gpu\glUniformMatrix2x3fv`](../../docs/core_catalog/bindings/image.lm2#L25516)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix2x3fv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1168)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ea55814da505b8b).

- [`image\gpu\glUniformMatrix2x3fvNV`](../../docs/core_catalog/bindings/image.lm2#L25603)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix2x3fvNV(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3180)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbce0933b7c4958a).

- [`image\gpu\glUniformMatrix2x4dv`](../../docs/core_catalog/bindings/image.lm2#L25675)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix2x4dv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2074)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_feb28563b6141012).

- [`image\gpu\glUniformMatrix2x4fv`](../../docs/core_catalog/bindings/image.lm2#L25524)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix2x4fv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1170)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b8f0065a62899f9).

- [`image\gpu\glUniformMatrix2x4fvNV`](../../docs/core_catalog/bindings/image.lm2#L25611)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix2x4fvNV(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3182)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55b5832b56179f57).

- [`image\gpu\glUniformMatrix3dv`](../../docs/core_catalog/bindings/image.lm2#L25683)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix3dv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2071)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_79b0ffea8ce40686).

- [`image\gpu\glUniformMatrix3fv`](../../docs/core_catalog/bindings/image.lm2#L25532)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix3fv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1093)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e12779c7ddded86).

- [`image\gpu\glUniformMatrix3fvARB`](../../docs/core_catalog/bindings/image.lm2#L25540)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix3fvARB(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4478)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dd6bc5135392637f).

- [`image\gpu\glUniformMatrix3x2dv`](../../docs/core_catalog/bindings/image.lm2#L25691)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix3x2dv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2075)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ef24df668e0f6c2).

- [`image\gpu\glUniformMatrix3x2fv`](../../docs/core_catalog/bindings/image.lm2#L25548)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix3x2fv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1169)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf100c09f6eb1c5c).

- [`image\gpu\glUniformMatrix3x2fvNV`](../../docs/core_catalog/bindings/image.lm2#L25619)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix3x2fvNV(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3181)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81a3782853d669fd).

- [`image\gpu\glUniformMatrix3x4dv`](../../docs/core_catalog/bindings/image.lm2#L25699)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix3x4dv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2076)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41be6a5cb437d3b0).

- [`image\gpu\glUniformMatrix3x4fv`](../../docs/core_catalog/bindings/image.lm2#L25556)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix3x4fv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1172)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71e99335fb934c02).

- [`image\gpu\glUniformMatrix3x4fvNV`](../../docs/core_catalog/bindings/image.lm2#L25627)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix3x4fvNV(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6eee38a300146b2c).

- [`image\gpu\glUniformMatrix4dv`](../../docs/core_catalog/bindings/image.lm2#L25707)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix4dv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2072)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41c370790a451845).

- [`image\gpu\glUniformMatrix4fv`](../../docs/core_catalog/bindings/image.lm2#L25564)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix4fv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1094)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c4d65d37b670185).

- [`image\gpu\glUniformMatrix4fvARB`](../../docs/core_catalog/bindings/image.lm2#L25572)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix4fvARB(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4479)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4fa8ea0264ebab08).

- [`image\gpu\glUniformMatrix4x2dv`](../../docs/core_catalog/bindings/image.lm2#L25715)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix4x2dv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2077)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0232658d0fb5b834).

- [`image\gpu\glUniformMatrix4x2fv`](../../docs/core_catalog/bindings/image.lm2#L25580)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix4x2fv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1171)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5d03e580caa24e97).

- [`image\gpu\glUniformMatrix4x2fvNV`](../../docs/core_catalog/bindings/image.lm2#L25635)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix4x2fvNV(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3183)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc6465d021881c26).

- [`image\gpu\glUniformMatrix4x3dv`](../../docs/core_catalog/bindings/image.lm2#L25723)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix4x3dv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2078)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a93011d5acf0dafb).

- [`image\gpu\glUniformMatrix4x3fv`](../../docs/core_catalog/bindings/image.lm2#L25588)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix4x3fv(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b5bf5b1737c8580f).

- [`image\gpu\glUniformMatrix4x3fvNV`](../../docs/core_catalog/bindings/image.lm2#L25643)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformMatrix4x3fvNV(location := input_location; count := input_count; transpose := input_transpose; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:3185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3185)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b00f6678073e9e55).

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

- [`image\gpu\glProgramUniform3f`](../../docs/core_catalog/bindings/image.lm2#L34121)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3f(program := input_program; location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37f7e3704a740ebc).

- [`image\gpu\glProgramUniform3fEXT`](../../docs/core_catalog/bindings/image.lm2#L34130)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3fEXT(program := input_program; location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7466)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57c5978d946d687d).

- [`image\gpu\glProgramUniform3fv`](../../docs/core_catalog/bindings/image.lm2#L35487)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3fv(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2265)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ddd30392878e603).

- [`image\gpu\glProgramUniform3fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35495)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3fvEXT(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7474)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbd493a9516d82e1).

- [`image\gpu\glProgramUniform3i`](../../docs/core_catalog/bindings/image.lm2#L34428)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3i(program := input_program; location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2262)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90160557467ba305).

- [`image\gpu\glProgramUniform3i64ARB`](../../docs/core_catalog/bindings/image.lm2#L34317)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3i64ARB(program := input_program; location := input_location; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3752)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06f56cbef6110f5a).

- [`image\gpu\glProgramUniform3i64NV`](../../docs/core_catalog/bindings/image.lm2#L34263)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3i64NV(program := input_program; location := input_location; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5885)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_271f4a2f11d32aef).

- [`image\gpu\glProgramUniform3i64vARB`](../../docs/core_catalog/bindings/image.lm2#L35543)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3i64vARB(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3756)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a251af5ba280e56).

- [`image\gpu\glProgramUniform3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L35359)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3i64vNV(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5889)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_416a6f479e0e2352).

- [`image\gpu\glProgramUniform3iEXT`](../../docs/core_catalog/bindings/image.lm2#L34437)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3iEXT(program := input_program; location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7470)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0ceadd63f38ef55).

- [`image\gpu\glProgramUniform3iv`](../../docs/core_catalog/bindings/image.lm2#L35599)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3iv(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2263)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4cfcad4663c3f70a).

- [`image\gpu\glProgramUniform3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L35607)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3ivEXT(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7478)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9407d0069586a79f).

- [`image\gpu\glProgramUniform3ui`](../../docs/core_catalog/bindings/image.lm2#L36265)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3ui(program := input_program; location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2268)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39e8d3481a2f5255).

- [`image\gpu\glProgramUniform3ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L36187)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3ui64ARB(program := input_program; location := input_location; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3760)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f1a9687f9f6bfb9).

- [`image\gpu\glProgramUniform3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L36133)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3ui64NV(program := input_program; location := input_location; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5893)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0532803ce3302899).

- [`image\gpu\glProgramUniform3ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L35655)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3ui64vARB(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3764)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe57dab130578863).

- [`image\gpu\glProgramUniform3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L35311)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3ui64vNV(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5897)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fec63a731386fb09).

- [`image\gpu\glProgramUniform3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L36274)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3uiEXT(program := input_program; location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7501)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0d66edaffffa4281).

- [`image\gpu\glProgramUniform3uiv`](../../docs/core_catalog/bindings/image.lm2#L35749)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3uiv(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2269)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8e4c1b6a3a86d289).

- [`image\gpu\glProgramUniform3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L35757)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform3uivEXT(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7505)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8b315a1425dba8a4).

- [`image\gpu\glProgramUniform4d`](../../docs/core_catalog/bindings/image.lm2#L33736)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4d(program := input_program; location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2; v3 := input_v3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2274)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_984c675af405f7ea).

- [`image\gpu\glProgramUniform4dEXT`](../../docs/core_catalog/bindings/image.lm2#L33755)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4dEXT(program := input_program; location := input_location; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7581)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_481cfad1056e26cd).

- [`image\gpu\glProgramUniform4dv`](../../docs/core_catalog/bindings/image.lm2#L35431)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4dv(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2275)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7904656d384e6152).

- [`image\gpu\glProgramUniform4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L35439)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4dvEXT(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7585)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8bd40ec7340e33d).

- [`image\gpu\glProgramUniform4f`](../../docs/core_catalog/bindings/image.lm2#L34150)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4f(program := input_program; location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2; v3 := input_v3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2272)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f83eda5d8eaf5014).

- [`image\gpu\glProgramUniform4fEXT`](../../docs/core_catalog/bindings/image.lm2#L34160)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4fEXT(program := input_program; location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2; v3 := input_v3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7467)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_000e12a0ab051b57).

- [`image\gpu\glProgramUniform4fv`](../../docs/core_catalog/bindings/image.lm2#L35503)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4fv(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2273)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c53a2b7c1cffbfb).

- [`image\gpu\glProgramUniform4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L35511)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4fvEXT(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7475)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c1e3a685c5ff04a).

- [`image\gpu\glProgramUniform4i`](../../docs/core_catalog/bindings/image.lm2#L34457)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4i(program := input_program; location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2; v3 := input_v3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2270)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de7c4e02cda38c64).

- [`image\gpu\glProgramUniform4i64ARB`](../../docs/core_catalog/bindings/image.lm2#L34337)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4i64ARB(program := input_program; location := input_location; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3753)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fbd1316896615ace).

- [`image\gpu\glProgramUniform4i64NV`](../../docs/core_catalog/bindings/image.lm2#L34283)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4i64NV(program := input_program; location := input_location; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5886)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc455d84751af46f).

- [`image\gpu\glProgramUniform4i64vARB`](../../docs/core_catalog/bindings/image.lm2#L35551)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4i64vARB(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3757)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_807b5d87f09ad3a9).

- [`image\gpu\glProgramUniform4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L35367)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4i64vNV(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5890)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_924556c07ae6807f).

- [`image\gpu\glProgramUniform4iEXT`](../../docs/core_catalog/bindings/image.lm2#L34467)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4iEXT(program := input_program; location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2; v3 := input_v3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7471)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_daf2a420405f8432).

- [`image\gpu\glProgramUniform4iv`](../../docs/core_catalog/bindings/image.lm2#L35615)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4iv(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2271)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed0100764abef57b).

- [`image\gpu\glProgramUniform4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L35623)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4ivEXT(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7479)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aadfc68812b0c199).

- [`image\gpu\glProgramUniform4ui`](../../docs/core_catalog/bindings/image.lm2#L36294)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4ui(program := input_program; location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2; v3 := input_v3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2276)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5043190ec7b37e81).

- [`image\gpu\glProgramUniform4ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L36207)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4ui64ARB(program := input_program; location := input_location; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3761)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b97e3fab661bcfe).

- [`image\gpu\glProgramUniform4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L36153)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4ui64NV(program := input_program; location := input_location; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5894)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2ab8eddfe5e1ceb3).

- [`image\gpu\glProgramUniform4ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L35663)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4ui64vARB(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3765)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9e60e22cf55ea65).

- [`image\gpu\glProgramUniform4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L35319)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4ui64vNV(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5898)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_acdb7ba3bae149ba).

- [`image\gpu\glProgramUniform4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L36304)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4uiEXT(program := input_program; location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2; v3 := input_v3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7502)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3663568a7735c6c5).

- [`image\gpu\glProgramUniform4uiv`](../../docs/core_catalog/bindings/image.lm2#L35765)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4uiv(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2277)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0bbf035ef0dadf18).

- [`image\gpu\glProgramUniform4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L35773)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniform4uivEXT(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7506)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_548bebad6b007022).

- [`image\gpu\glProgramUniformHandleui64ARB`](../../docs/core_catalog/bindings/image.lm2#L36039)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformHandleui64ARB(program := input_program; location := input_location; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3239)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d70d0985589e79ba).

- [`image\gpu\glProgramUniformHandleui64IMG`](../../docs/core_catalog/bindings/image.lm2#L36059)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformHandleui64IMG(program := input_program; location := input_location; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:2391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2391)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70fe1b5ed5d52135).

- [`image\gpu\glProgramUniformHandleui64NV`](../../docs/core_catalog/bindings/image.lm2#L36046)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformHandleui64NV(program := input_program; location := input_location; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9907)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa43039d29269b1d).

- [`image\gpu\glProgramUniformHandleui64vARB`](../../docs/core_catalog/bindings/image.lm2#L35678)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformHandleui64vARB(program := input_program; location := input_location; count := input_count; values := input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3240)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1eb37f372cf568dd).

- [`image\gpu\glProgramUniformHandleui64vIMG`](../../docs/core_catalog/bindings/image.lm2#L35701)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformHandleui64vIMG(program := input_program; location := input_location; count := input_count; values := input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:2392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2392)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_989774908cab2281).

- [`image\gpu\glProgramUniformHandleui64vNV`](../../docs/core_catalog/bindings/image.lm2#L35686)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformHandleui64vNV(program := input_program; location := input_location; count := input_count; values := input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9908)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95f609bc73b85ee7).

- [`image\gpu\glProgramUniformui64NV`](../../docs/core_catalog/bindings/image.lm2#L36086)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformui64NV(program := input_program; location := input_location; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11403)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32cb47a3fe813005).

- [`image\gpu\glProgramUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L35327)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramUniformui64vNV(program := input_program; location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11404)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c742251519f2bfee).

- [`image\gpu\glUniform1d`](../../docs/core_catalog/bindings/image.lm2#L24658)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1d(location := input_location; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2062)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d06d86cfc7cf423e).

- [`image\gpu\glUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L25737)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1dv(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2066)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_34092d30a30cde13).

- [`image\gpu\glUniform1f`](../../docs/core_catalog/bindings/image.lm2#L25008)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1f(location := input_location; v0 := input_v0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1076)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e7ebf419005e5dbf).

- [`image\gpu\glUniform1fARB`](../../docs/core_catalog/bindings/image.lm2#L25014)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1fARB(location := input_location; v0 := input_v0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4461)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eebcf684d813e668).

- [`image\gpu\glUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L25772)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1fv(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1084)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ecdbe773dbbeaa3d).

- [`image\gpu\glUniform1fvARB`](../../docs/core_catalog/bindings/image.lm2#L25779)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1fvARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4469)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ea7c1ffe1074a28).

- [`image\gpu\glUniform1i`](../../docs/core_catalog/bindings/image.lm2#L5555)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1i(location := input_location; v0 := input_v0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1080)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_adfff1ee6104b460).

- [`image\gpu\glUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L25131)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1i64ARB(location := input_location; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3730)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff103d06b877a234).

- [`image\gpu\glUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L25143)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1i64NV(location := input_location; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5865)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a5c0aea9b8b662d).

- [`image\gpu\glUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L25870)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1i64vARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3734)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40bc8a8855d224f9).

- [`image\gpu\glUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L25835)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1i64vNV(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5869)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4d5d67ec397d8ea9).

- [`image\gpu\glUniform1iARB`](../../docs/core_catalog/bindings/image.lm2#L5561)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1iARB(location := input_location; v0 := input_v0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4465)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1911c1cc4f598c7f).

- [`image\gpu\glUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L25905)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1iv(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1088)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_645d17033ab2d88e).

- [`image\gpu\glUniform1ivARB`](../../docs/core_catalog/bindings/image.lm2#L25912)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1ivARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4473)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ec5fd02cf7b84bf4).

- [`image\gpu\glUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L26133)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1ui(location := input_location; v0 := input_v0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1543)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e0220c548d1cec8f).

- [`image\gpu\glUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L26179)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1ui64ARB(location := input_location; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3738)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19bd1747f8d7509f).

- [`image\gpu\glUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L26202)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1ui64NV(location := input_location; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5873)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f47af4b85ee414c6).

- [`image\gpu\glUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L26010)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1ui64vARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3742)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d0c8d4ae096fad93).

- [`image\gpu\glUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L25968)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1ui64vNV(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5877)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dbe27bd9821bf752).

- [`image\gpu\glUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L26139)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1uiEXT(location := input_location; v0 := input_v0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7908)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a0279a15d5986dc).

- [`image\gpu\glUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L26072)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1uiv(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1547)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57aad093ad3d102e).

- [`image\gpu\glUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L26079)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform1uivEXT(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7912)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ac460e089d78a355).

- [`image\gpu\glUniform2d`](../../docs/core_catalog/bindings/image.lm2#L24672)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2d(location := input_location; x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2063)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e16c01ae4e818cd).

- [`image\gpu\glUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L25744)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2dv(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2067)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8124d83f36ddcb44).

- [`image\gpu\glUniform2f`](../../docs/core_catalog/bindings/image.lm2#L25028)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2f(location := input_location; v0 := input_v0; v1 := input_v1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1077)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b76ad471906ba094).

- [`image\gpu\glUniform2fARB`](../../docs/core_catalog/bindings/image.lm2#L25035)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2fARB(location := input_location; v0 := input_v0; v1 := input_v1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4462)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e676acdfbdfb6789).

- [`image\gpu\glUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L25786)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2fv(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1085)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_258a23030a09d0c7).

- [`image\gpu\glUniform2fvARB`](../../docs/core_catalog/bindings/image.lm2#L25793)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2fvARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4470)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4a9ea0f01d41cc3).

- [`image\gpu\glUniform2i`](../../docs/core_catalog/bindings/image.lm2#L5574)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2i(location := input_location; v0 := input_v0; v1 := input_v1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1081)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58ae6e6a7a51a00d).

- [`image\gpu\glUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L25205)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2i64ARB(location := input_location; x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3731)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b63f4252b732336a).

- [`image\gpu\glUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L25157)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2i64NV(location := input_location; x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5866)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e554a33c3c5a40e6).

- [`image\gpu\glUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L25877)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2i64vARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3735)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a21155023e244dcc).

- [`image\gpu\glUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L25842)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2i64vNV(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5870)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_331c056f802c3e28).

- [`image\gpu\glUniform2iARB`](../../docs/core_catalog/bindings/image.lm2#L5581)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2iARB(location := input_location; v0 := input_v0; v1 := input_v1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4466)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c17f5411dcc45d6).

- [`image\gpu\glUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L25919)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2iv(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1089)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3076f878117e34a).

- [`image\gpu\glUniform2ivARB`](../../docs/core_catalog/bindings/image.lm2#L25926)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2ivARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4474)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12131d6b1b073792).

- [`image\gpu\glUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L26312)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2ui(location := input_location; v0 := input_v0; v1 := input_v1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1544)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_760b239b050d5a7a).

- [`image\gpu\glUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L26264)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2ui64ARB(location := input_location; x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3739)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54fc4e961ec93b4a).

- [`image\gpu\glUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L26216)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2ui64NV(location := input_location; x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5874)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1bfb01fbbac6bfe).

- [`image\gpu\glUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L26017)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2ui64vARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3743)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_766eb468b0f90192).

- [`image\gpu\glUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L25975)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2ui64vNV(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5878)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a562be31c72d1621).

- [`image\gpu\glUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L26319)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2uiEXT(location := input_location; v0 := input_v0; v1 := input_v1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7909)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c0c93fa08641dfb7).

- [`image\gpu\glUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L26086)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2uiv(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1548)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5da6e54edf273255).

- [`image\gpu\glUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L26093)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform2uivEXT(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7913)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3027e54ec6299b06).

- [`image\gpu\glUniform3d`](../../docs/core_catalog/bindings/image.lm2#L24701)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3d(location := input_location; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2064)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc0008f9c28ab042).

- [`image\gpu\glUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L25751)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3dv(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2068)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51ef3da8d8308d0a).

- [`image\gpu\glUniform3f`](../../docs/core_catalog/bindings/image.lm2#L25064)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3f(location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1078)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_953bbd1db92e903a).

- [`image\gpu\glUniform3fARB`](../../docs/core_catalog/bindings/image.lm2#L25072)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3fARB(location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4463)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_606dc3f07489b640).

- [`image\gpu\glUniform3fv`](../../docs/core_catalog/bindings/image.lm2#L25800)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3fv(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1086)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_25822df8c065f951).

- [`image\gpu\glUniform3fvARB`](../../docs/core_catalog/bindings/image.lm2#L25807)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3fvARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4471)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ab5c5b487bb8160).

- [`image\gpu\glUniform3i`](../../docs/core_catalog/bindings/image.lm2#L5596)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3i(location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1082)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e0fd4b4ae93bddf).

- [`image\gpu\glUniform3i64ARB`](../../docs/core_catalog/bindings/image.lm2#L25221)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3i64ARB(location := input_location; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3732)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78df6599f6c8dff1).

- [`image\gpu\glUniform3i64NV`](../../docs/core_catalog/bindings/image.lm2#L25173)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3i64NV(location := input_location; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5867)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ddc09fc6d4e15ef).

- [`image\gpu\glUniform3i64vARB`](../../docs/core_catalog/bindings/image.lm2#L25884)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3i64vARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3736)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f74728b9b200f12e).

- [`image\gpu\glUniform3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L25849)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3i64vNV(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5871)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c05c4c7731450e8).

- [`image\gpu\glUniform3iARB`](../../docs/core_catalog/bindings/image.lm2#L5604)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3iARB(location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4467)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d2936b5929303564).

- [`image\gpu\glUniform3iv`](../../docs/core_catalog/bindings/image.lm2#L25933)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3iv(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1090)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e659778ea92dd2da).

- [`image\gpu\glUniform3ivARB`](../../docs/core_catalog/bindings/image.lm2#L25940)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3ivARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4475)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c0bb7d8ceda7fc1).

- [`image\gpu\glUniform3ui`](../../docs/core_catalog/bindings/image.lm2#L26335)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3ui(location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1545)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a95192749c1c036).

- [`image\gpu\glUniform3ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L26280)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3ui64ARB(location := input_location; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3740)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a47bfdb3c2ac0ac3).

- [`image\gpu\glUniform3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L26232)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3ui64NV(location := input_location; x := input_x; y := input_y; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5875)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3124f9d0b154c559).

- [`image\gpu\glUniform3ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L26024)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3ui64vARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3744)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e3ae3e4f583b1d92).

- [`image\gpu\glUniform3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L25982)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3ui64vNV(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5879)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f69ca8b2fd80d587).

- [`image\gpu\glUniform3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L26343)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3uiEXT(location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7910)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_394edf82b38dc6bb).

- [`image\gpu\glUniform3uiv`](../../docs/core_catalog/bindings/image.lm2#L26100)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3uiv(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1549)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db5ad1e86541dd83).

- [`image\gpu\glUniform3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L26107)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform3uivEXT(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7914)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ac0c89fa06110bbb).

- [`image\gpu\glUniform4d`](../../docs/core_catalog/bindings/image.lm2#L24719)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4d(location := input_location; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2065)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5de37cec0cb0950).

- [`image\gpu\glUniform4dv`](../../docs/core_catalog/bindings/image.lm2#L25758)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4dv(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2069)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8b819e4f35ea6567).

- [`image\gpu\glUniform4f`](../../docs/core_catalog/bindings/image.lm2#L25090)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4f(location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2; v3 := input_v3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1079)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_acae80b7828832c2).

- [`image\gpu\glUniform4fARB`](../../docs/core_catalog/bindings/image.lm2#L25099)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4fARB(location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2; v3 := input_v3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4464)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce93fa968f001d9a).

- [`image\gpu\glUniform4fv`](../../docs/core_catalog/bindings/image.lm2#L25814)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4fv(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1087)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dd27ef01899cc236).

- [`image\gpu\glUniform4fvARB`](../../docs/core_catalog/bindings/image.lm2#L25821)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4fvARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4472)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_628142a39626d7d1).

- [`image\gpu\glUniform4i`](../../docs/core_catalog/bindings/image.lm2#L5621)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4i(location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2; v3 := input_v3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1083)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eca0ec73394edbd5).

- [`image\gpu\glUniform4i64ARB`](../../docs/core_catalog/bindings/image.lm2#L25239)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4i64ARB(location := input_location; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3733)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_609fa41e55d1d10d).

- [`image\gpu\glUniform4i64NV`](../../docs/core_catalog/bindings/image.lm2#L25191)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4i64NV(location := input_location; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5868)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea27f7df91a5f2be).

- [`image\gpu\glUniform4i64vARB`](../../docs/core_catalog/bindings/image.lm2#L25891)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4i64vARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3737)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7f898afafb7366e).

- [`image\gpu\glUniform4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L25856)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4i64vNV(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5872)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a84f3ac7c8aef170).

- [`image\gpu\glUniform4iARB`](../../docs/core_catalog/bindings/image.lm2#L5630)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4iARB(location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2; v3 := input_v3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4468)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_986d0ad8f1b3bdd2).

- [`image\gpu\glUniform4iv`](../../docs/core_catalog/bindings/image.lm2#L25947)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4iv(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1091)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e295950af4f2cbac).

- [`image\gpu\glUniform4ivARB`](../../docs/core_catalog/bindings/image.lm2#L25954)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4ivARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4476)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_621cd0510ca514c8).

- [`image\gpu\glUniform4ui`](../../docs/core_catalog/bindings/image.lm2#L26361)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4ui(location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2; v3 := input_v3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1546)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c88bfb3db2004066).

- [`image\gpu\glUniform4ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L26298)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4ui64ARB(location := input_location; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3741)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0883894a9fdd6079).

- [`image\gpu\glUniform4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L26250)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4ui64NV(location := input_location; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5876)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09364340b3906922).

- [`image\gpu\glUniform4ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L26031)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4ui64vARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3745)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b2aa9c68f21d19fe).

- [`image\gpu\glUniform4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L25989)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4ui64vNV(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5880)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3019cd9641d645e2).

- [`image\gpu\glUniform4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L26370)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4uiEXT(location := input_location; v0 := input_v0; v1 := input_v1; v2 := input_v2; v3 := input_v3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7911)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e29ab3319b8aa5e6).

- [`image\gpu\glUniform4uiv`](../../docs/core_catalog/bindings/image.lm2#L26114)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4uiv(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1550)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_68cd0eff6a48415a).

- [`image\gpu\glUniform4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L26121)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniform4uivEXT(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:7915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7915)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b409a378a441483e).

- [`image\gpu\glUniformBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L36005)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformBufferEXT(program := input_program; location := input_location; buffer := input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6813)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a702bfddd837f71).

- [`image\gpu\glUniformHandleui64ARB`](../../docs/core_catalog/bindings/image.lm2#L26151)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformHandleui64ARB(location := input_location; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3237)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_398df7808392bfe5).

- [`image\gpu\glUniformHandleui64IMG`](../../docs/core_catalog/bindings/image.lm2#L26168)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformHandleui64IMG(location := input_location; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:2389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2389)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e7c9973827616832).

- [`image\gpu\glUniformHandleui64NV`](../../docs/core_catalog/bindings/image.lm2#L26157)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformHandleui64NV(location := input_location; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9905)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c0e3074c49fd431f).

- [`image\gpu\glUniformHandleui64vARB`](../../docs/core_catalog/bindings/image.lm2#L26038)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformHandleui64vARB(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3238)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8a7f0bfe1ac09ee2).

- [`image\gpu\glUniformHandleui64vIMG`](../../docs/core_catalog/bindings/image.lm2#L26058)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformHandleui64vIMG(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:2390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2390)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a137c5a9863a7ee).

- [`image\gpu\glUniformHandleui64vNV`](../../docs/core_catalog/bindings/image.lm2#L26045)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformHandleui64vNV(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9906)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24ee81efc2052449).

- [`image\gpu\glUniformSubroutinesuiv`](../../docs/core_catalog/bindings/image.lm2#L20369)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformSubroutinesuiv(shadertype := input_shadertype; count := input_count; indices := input_indices)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2085)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c083af4c4a935335).

- [`image\gpu\glUniformui64NV`](../../docs/core_catalog/bindings/image.lm2#L26191)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformui64NV(location := input_location; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11401)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a99b76077edf7574).

- [`image\gpu\glUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L25996)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glUniformui64vNV(location := input_location; count := input_count; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11402)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4487d77ca98a517a).

- [`image\gpu\scb_apply_uniforms`](../../docs/core_catalog/bindings/image.lm2#L53120)

  записать команду применения униформы

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\scb_apply_uniforms(cb := input_cb; ub_slot := input_ub_slot; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_cmdbuf.h:429](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L429) · [sokol_cmdbuf.h:430](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0b23ca2b2e7d7f79).

- [`image\gpu\sg_apply_uniforms`](../../docs/core_catalog/bindings/image.lm2#L53770)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_apply_uniforms(ub_slot := input_ub_slot; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6318](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6318)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1f513f20dc749dec).

<a id="family-shaders-program-storage"></a>
### Загрузка и размещение программы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `shader`, `programs` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `pEntryPoint`, `pConstantIndex`, `pConstantValue`, `numSpecializationConstants` | Точка входа SPIR-V и параллельные массивы номеров/значений констант специализации с их количеством. |
| `n` | Количество объектов/ёмкость списка и выходные признаки размещения в памяти GPU. |

- [`image\gpu\glRequestResidentProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L27261)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glRequestResidentProgramsNV(n := input_n; programs := input_programs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_170fc4990ec6d6cb).

- [`image\gpu\glSpecializeShader`](../../docs/core_catalog/bindings/image.lm2#L40187)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glSpecializeShader(shader := input_shader; pEntryPoint := input_pEntryPoint; numSpecializationConstants := input_numSpecializationConstants; pConstantIndex := input_pConstantIndex; pConstantValue := input_pConstantValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3171)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9defd32a66ec1c31).

- [`image\gpu\glSpecializeShaderARB`](../../docs/core_catalog/bindings/image.lm2#L40196)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glSpecializeShaderARB(shader := input_shader; pEntryPoint := input_pEntryPoint; numSpecializationConstants := input_numSpecializationConstants; pConstantIndex := input_pConstantIndex; pConstantValue := input_pConstantValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3672)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2e402b09ecdafc4).

<a id="family-shaders-program-params"></a>
### Параметры программ расширений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Программа, категория/номер параметра, номер привязки или слова параметра. |
| `limit` | Предельное число вершин, которое программа может сформировать. |

- [`image\gpu\glProgramVertexLimitNV`](../../docs/core_catalog/bindings/image.lm2#L17083)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glProgramVertexLimitNV(target := input_target; limit := input_limit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10413)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9652e5b745440b7a).

<a id="family-shaders-components"></a>
### Компоненты и перестановки значений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `res`, `in` | Регистр результата, источник и индекс извлекаемой/вставляемой компоненты. |
| `outX`, `outY`, `outZ`, `outW` | Выбор компонентов источника для компонент результата X/Y/Z/W. |
| `index`, `swizzlex`, `swizzley`, `swizzlez`, `swizzlew` | Индекс viewport и перестановка/знаки его четырёх координат. |

- [`image\gpu\glSwizzleEXT`](../../docs/core_catalog/bindings/image.lm2#L38466)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glSwizzleEXT(res := input_res; in := input_in; outX := input_outX; outY := input_outY; outZ := input_outZ; outW := input_outW)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9293)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2fa9f5c62ed9ca66).

- [`image\gpu\glViewportSwizzleNV`](../../docs/core_catalog/bindings/image.lm2#L29194)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glViewportSwizzleNV(index := input_index; swizzlex := input_swizzlex; swizzley := input_swizzley; swizzlez := input_swizzlez; swizzlew := input_swizzlew)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12249)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9714d42c8d32bca2).

<a id="family-shaders-variants"></a>
### Константы и вариантные входы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `dst` | Идентификатор константы или variant-входа. |
| `type`, `value`, `addr` | Тип компонента и массив значения либо выходное место адреса данных. |
| `buffer`, `offset`, `stride` | Буфер, начальное смещение и шаг между записями в байтах. |

- [`image\gpu\glSetFragmentShaderConstantATI`](../../docs/core_catalog/bindings/image.lm2#L40345)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glSetFragmentShaderConstantATI(dst := input_dst; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6517)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48b6b4629ddc2154).

- [`image\gpu\glSetInvariantEXT`](../../docs/core_catalog/bindings/image.lm2#L31858)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glSetInvariantEXT(id := input_id; type := input_type; addr := input_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9298)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42d629941ff8ab89).

- [`image\gpu\glSetLocalConstantEXT`](../../docs/core_catalog/bindings/image.lm2#L31865)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glSetLocalConstantEXT(id := input_id; type := input_type; addr := input_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9299)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_890f2eb71fedeab5).

- [`image\gpu\glVariantArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L30802)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVariantArrayObjectATI(id := input_id; type := input_type; stride := input_stride; buffer := input_buffer; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6643)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dcf43400f79b025d).

- [`image\gpu\glVariantPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L31443)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVariantPointerEXT(id := input_id; type := input_type; stride := input_stride; addr := input_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9308)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e594e29f9d0fd4b).

- [`image\gpu\glVariantbvEXT`](../../docs/core_catalog/bindings/image.lm2#L40053)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVariantbvEXT(id := input_id; addr := input_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9300)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9989391b43226bee).

- [`image\gpu\glVariantdvEXT`](../../docs/core_catalog/bindings/image.lm2#L40208)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVariantdvEXT(id := input_id; addr := input_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9304)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b891c197b016159).

- [`image\gpu\glVariantfvEXT`](../../docs/core_catalog/bindings/image.lm2#L40356)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVariantfvEXT(id := input_id; addr := input_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_065a954e296740c2).

- [`image\gpu\glVariantivEXT`](../../docs/core_catalog/bindings/image.lm2#L40528)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVariantivEXT(id := input_id; addr := input_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9302)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1809cdb7d7a707a6).

- [`image\gpu\glVariantsvEXT`](../../docs/core_catalog/bindings/image.lm2#L40660)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVariantsvEXT(id := input_id; addr := input_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9301)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_755dad40e3086bb8).

- [`image\gpu\glVariantubvEXT`](../../docs/core_catalog/bindings/image.lm2#L40773)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVariantubvEXT(id := input_id; addr := input_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9305)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5b64af263bccbd8c).

- [`image\gpu\glVariantuivEXT`](../../docs/core_catalog/bindings/image.lm2#L40868)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVariantuivEXT(id := input_id; addr := input_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9307)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00ec1b29816b3d45).

- [`image\gpu\glVariantusvEXT`](../../docs/core_catalog/bindings/image.lm2#L40957)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glVariantusvEXT(id := input_id; addr := input_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9306)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b099d5c0574833b8).

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
