# Диагностика и сведения о реализации

Диагностика и сведения о реализации — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L56224) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2633) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-diagnostics"></a>
## Диагностика и сведения о реализации

Сведения о драйвере и доступных возможностях помогают выбрать параметры работы. Метки и группы отладки связывают сообщения GPU с конкретными объектами и этапами кадра; callback получает сообщения диагностики.

Например, дайте буферу понятную метку и обрамите построение кадра группой отладки. Сообщение драйвера тогда можно сопоставить с именованным ресурсом и этапом работы.

<a id="family-diagnostics-markers"></a>
### Метки объектов и группы сообщений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `identifier`, `object`, `name`, `ptr`, `id` | Вид/идентификатор объекта, адрес sync или номер группы сообщений. |
| `label`, `message`, `marker`, `string`, `text`, `length`, `len`, `bufSize` | Текст метки/сообщения и длина; при чтении bufSize ограничивает выходной буфер, length возвращает фактическую длину. |
| `source`, `type`, `range`, `command_buffer` | Источник/вид сообщения, область именованных объектов либо командный буфер, в который вставляется метка. |

- [`image\gpu\InsertGPUDebugLabel`](../../docs/core_catalog/bindings/image.lm2#L45588)

  Вставляет произвольную строковую метку в поток вызовов command buffer.

  **Форма вызова [`SDL_InsertGPUDebugLabel`](../../docs/core_catalog/bindings/image.lm2#L45588):**

  ```lm2
  image\gpu\sdl\InsertGPUDebugLabel(input_command_buffer input_text)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Полезно для отладки.

  В Direct3D 12 для использования SDL_InsertGPUDebugLabel требуется, чтобы WinPixEventRuntime.dll находился в вашем PATH или в том же каталоге, что и ваш исполняемый файл. См. [здесь](https://devblogs.microsoft.com/pix/winpixeventruntime/) инструкции о том, как его получить.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1475)

  Источник: [SDL_gpu.h:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2984) · [Адаптер LMX: image.lm2:45581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45581) · [SDL_gpu.h:3000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3000) · [Адаптер LMX: image.lm2:45581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45581)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0678c502ace02201).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_InsertGPUDebugLabel](https://wiki.libsdl.org/SDL3/SDL_InsertGPUDebugLabel) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\PopGPUDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L48600)

  Завершает самую последнюю отправленную группу отладки.

  **Форма вызова [`SDL_PopGPUDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L48600):**

  ```lm2
  image\gpu\sdl\PopGPUDebugGroup(input_command_buffer)
  ```

  <a id="worked-capi_1b2e4bdc5810f645"></a>
  **Пример на LMX · `SDL_PopGPUDebugGroup`**

  Посчитаем вызовы `PopGPUDebugGroup` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\PopGPUDebugGroup(command_buffer)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В Direct3D 12 для использования SDL_PopGPUDebugGroup требуется, чтобы WinPixEventRuntime.dll находился в вашем PATH или в том же каталоге, что и ваш исполняемый файл. См. [здесь](https://devblogs.microsoft.com/pix/winpixeventruntime/) инструкции о том, как его получить.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PushGPUDebugGroup

  </details>

  **Реализация C:** [SDL_gpu.c:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1519)

  Источник: [SDL_gpu.h:3034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3034) · [Адаптер LMX: image.lm2:48595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48595) · [SDL_gpu.h:3048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3048) · [Адаптер LMX: image.lm2:48595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48595)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b2e4bdc5810f645).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_PopGPUDebugGroup](https://wiki.libsdl.org/SDL3/SDL_PopGPUDebugGroup) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\PushGPUDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L45577)

  Начинает группу отладки с произвольным именем.

  **Форма вызова [`SDL_PushGPUDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L45577):**

  ```lm2
  image\gpu\sdl\PushGPUDebugGroup(input_command_buffer input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используется для обозначения групп вызовов при просмотре потока вызовов command buffer в инструменте отладки графики.

  Каждый вызов SDL_PushGPUDebugGroup должен иметь соответствующий вызов SDL_PopGPUDebugGroup.

  В Direct3D 12 для использования SDL_PushGPUDebugGroup требуется, чтобы WinPixEventRuntime.dll находился в вашем PATH или в том же каталоге, что и ваш исполняемый файл. См. [здесь](https://devblogs.microsoft.com/pix/winpixeventruntime/) инструкции о том, как его получить.

  На некоторых бэкэндах (например, Metal) нажатие группы отладки во время прохода рендеринга/блитирования/вычисления создаст группу, область действия которой ограничена собственным проходом, а не командным buffer. Для достижения наилучших результатов, если вы отправляете группу отладки во время прохода, всегда добавляйте ее в одном и том же проходе.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_PopGPUDebugGroup

  </details>

  **Реализация C:** [SDL_gpu.c:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1497)

  Источник: [SDL_gpu.h:3004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3004) · [Адаптер LMX: image.lm2:45570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45570) · [SDL_gpu.h:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3030) · [Адаптер LMX: image.lm2:45570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45570)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e96422d3f2b6247).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_PushGPUDebugGroup](https://wiki.libsdl.org/SDL3/SDL_PushGPUDebugGroup) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAsyncMarkerSGIX`](../../docs/core_catalog/bindings/image.lm2#L8858)

  **Форма вызова [`glAsyncMarkerSGIX`](../../docs/core_catalog/bindings/image.lm2#L8858):**

  ```lm2
  image\gpu\sdl\glAsyncMarkerSGIX(input_marker)
  ```

  Источник: [SDL_opengl_glext.h:12581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12581) · [Адаптер LMX: image.lm2:8853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8853) · [gl.xml:7417](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7417)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_82d75b9c50f2de04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteAsyncMarkersSGIX`](../../docs/core_catalog/bindings/image.lm2#L40595)

  **Форма вызова [`glDeleteAsyncMarkersSGIX`](../../docs/core_catalog/bindings/image.lm2#L40595):**

  ```lm2
  image\gpu\sdl\glDeleteAsyncMarkersSGIX(input_marker input_range)
  ```

  Источник: [SDL_opengl_glext.h:12585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12585) · [Адаптер LMX: image.lm2:40588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40588) · [gl.xml:10710](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10710)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b0ca935efce9835).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenAsyncMarkersSGIX`](../../docs/core_catalog/bindings/image.lm2#L7974)

  **Форма вызова [`glGenAsyncMarkersSGIX`](../../docs/core_catalog/bindings/image.lm2#L7974):**

  ```lm2
  image\gpu\sdl\glGenAsyncMarkersSGIX(input_range)
  ```

  Источник: [SDL_opengl_glext.h:12584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12584) · [Адаптер LMX: image.lm2:7969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7969) · [gl.xml:12817](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12817)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_665aa3e8bd97889e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetObjectLabel`](../../docs/core_catalog/bindings/image.lm2#L24241)

  **Форма вызова [`glGetObjectLabel`](../../docs/core_catalog/bindings/image.lm2#L24241):**

  ```lm2
  image\gpu\sdl\glGetObjectLabel(input_identifier input_name input_bufSize input_length input_label)
  ```

  Источник: [SDL_opengl_glext.h:2809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2809) · [Адаптер LMX: image.lm2:24228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24228) · [gl.xml:14504](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14504)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8753daf2e299660).

  **По теме:** [DevDocs: glGetObjectLabel](https://devdocs.io/opengl~4/glgetobjectlabel.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetObjectLabelEXT`](../../docs/core_catalog/bindings/image.lm2#L24275)

  **Форма вызова [`glGetObjectLabelEXT`](../../docs/core_catalog/bindings/image.lm2#L24275):**

  ```lm2
  image\gpu\sdl\glGetObjectLabelEXT(input_type input_object input_bufSize input_length input_label)
  ```

  Источник: [SDL_opengl_glext.h:7068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7068) · [Адаптер LMX: image.lm2:24262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24262) · [gl.xml:14512](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14512)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5cfa8fb3fefda302).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetObjectLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L24258)

  **Форма вызова [`glGetObjectLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L24258):**

  ```lm2
  image\gpu\sdl\glGetObjectLabelKHR(input_identifier input_name input_bufSize input_length input_label)
  ```

  Источник: [SDL_opengles2_gl2ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-131) · [Адаптер LMX: image.lm2:24245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24245) · [gl.xml:14520](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14520)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f810203c55fb3e9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetObjectPtrLabel`](../../docs/core_catalog/bindings/image.lm2#L45359)

  **Форма вызова [`glGetObjectPtrLabel`](../../docs/core_catalog/bindings/image.lm2#L45359):**

  ```lm2
  image\gpu\sdl\glGetObjectPtrLabel(input_ptr input_bufSize input_length input_label)
  ```

  Источник: [SDL_opengl_glext.h:2811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2811) · [Адаптер LMX: image.lm2:45348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45348) · [gl.xml:14548](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14548)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3a08173c9de62bf).

  **По теме:** [DevDocs: glGetObjectPtrLabel](https://devdocs.io/opengl~4/glgetobjectptrlabel.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetObjectPtrLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L45374)

  **Форма вызова [`glGetObjectPtrLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L45374):**

  ```lm2
  image\gpu\sdl\glGetObjectPtrLabelKHR(input_ptr input_bufSize input_length input_label)
  ```

  Источник: [SDL_opengles2_gl2ext.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-133) · [Адаптер LMX: image.lm2:45363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45363) · [gl.xml:14555](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14555)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8e59075d43de0502).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInsertEventMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L30598)

  **Форма вызова [`glInsertEventMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L30598):**

  ```lm2
  image\gpu\sdl\glInsertEventMarkerEXT(input_length input_marker)
  ```

  Источник: [SDL_opengl_glext.h:7078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7078) · [Адаптер LMX: image.lm2:30591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30591) · [gl.xml:16781](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16781)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_33ee9e6c298434e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsAsyncMarkerSGIX`](../../docs/core_catalog/bindings/image.lm2#L8849)

  **Форма вызова [`glIsAsyncMarkerSGIX`](../../docs/core_catalog/bindings/image.lm2#L8849):**

  ```lm2
  image\gpu\sdl\glIsAsyncMarkerSGIX(input_marker)
  ```

  Источник: [SDL_opengl_glext.h:12586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12586) · [Адаптер LMX: image.lm2:8844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8844) · [gl.xml:16863](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16863)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9653442c48e7a59e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLabelObjectEXT`](../../docs/core_catalog/bindings/image.lm2#L24351)

  **Форма вызова [`glLabelObjectEXT`](../../docs/core_catalog/bindings/image.lm2#L24351):**

  ```lm2
  image\gpu\sdl\glLabelObjectEXT(input_type input_object input_length input_label)
  ```

  Источник: [SDL_opengl_glext.h:7067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7067) · [Адаптер LMX: image.lm2:24340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24340) · [gl.xml:17161](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e370064ec8a28002).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glObjectLabel`](../../docs/core_catalog/bindings/image.lm2#L24291)

  **Форма вызова [`glObjectLabel`](../../docs/core_catalog/bindings/image.lm2#L24291):**

  ```lm2
  image\gpu\sdl\glObjectLabel(input_identifier input_name input_length input_label)
  ```

  Источник: [SDL_opengl_glext.h:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2808) · [Адаптер LMX: image.lm2:24280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24280) · [gl.xml:19900](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19900)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_25903e32b91b893e).

  **По теме:** [DevDocs: glObjectLabel](https://devdocs.io/opengl~4/globjectlabel.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glObjectLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L24306)

  **Форма вызова [`glObjectLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L24306):**

  ```lm2
  image\gpu\sdl\glObjectLabelKHR(input_identifier input_name input_length input_label)
  ```

  Источник: [SDL_opengles2_gl2ext.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-130) · [Адаптер LMX: image.lm2:24295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24295) · [gl.xml:19907](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19907)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70f5c6dd6fde358f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glObjectPtrLabel`](../../docs/core_catalog/bindings/image.lm2#L45388)

  **Форма вызова [`glObjectPtrLabel`](../../docs/core_catalog/bindings/image.lm2#L45388):**

  ```lm2
  image\gpu\sdl\glObjectPtrLabel(input_ptr input_length input_label)
  ```

  Источник: [SDL_opengl_glext.h:2810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2810) · [Адаптер LMX: image.lm2:45379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45379) · [gl.xml:19915](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19915)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b516d637a0b41738).

  **По теме:** [DevDocs: glObjectPtrLabel](https://devdocs.io/opengl~4/globjectptrlabel.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glObjectPtrLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L45401)

  **Форма вызова [`glObjectPtrLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L45401):**

  ```lm2
  image\gpu\sdl\glObjectPtrLabelKHR(input_ptr input_length input_label)
  ```

  Источник: [SDL_opengles2_gl2ext.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-132) · [Адаптер LMX: image.lm2:45392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45392) · [gl.xml:19921](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19921)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56f64d2464fdcd6e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPopDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L48303)

  **Форма вызова [`glPopDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L48303):**

  ```lm2
  image\gpu\sdl\glPopDebugGroup()
  ```

  Источник: [SDL_opengl_glext.h:2807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2807) · [Адаптер LMX: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48178)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a71c71e2b97a0190).

  **По теме:** [DevDocs: glPopDebugGroup](https://devdocs.io/opengl~4/glpopdebuggroup.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPopDebugGroupKHR`](../../docs/core_catalog/bindings/image.lm2#L48453)

  **Форма вызова [`glPopDebugGroupKHR`](../../docs/core_catalog/bindings/image.lm2#L48453):**

  ```lm2
  image\gpu\sdl\glPopDebugGroupKHR()
  ```

  Источник: [SDL_opengles2_gl2ext.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-129) · [Адаптер LMX: image.lm2:48443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48443)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4f89d879f9c346f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPopGroupMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L48308)

  **Форма вызова [`glPopGroupMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L48308):**

  ```lm2
  image\gpu\sdl\glPopGroupMarkerEXT()
  ```

  Источник: [SDL_opengl_glext.h:7080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7080) · [Адаптер LMX: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48178)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c994696837fe8a6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPushDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L24321)

  **Форма вызова [`glPushDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L24321):**

  ```lm2
  image\gpu\sdl\glPushDebugGroup(input_source input_id input_length input_message)
  ```

  Источник: [SDL_opengl_glext.h:2806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2806) · [Адаптер LMX: image.lm2:24310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24310) · [gl.xml:22098](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22098)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_456cb9e8bb862ee4).

  **По теме:** [DevDocs: glPushDebugGroup](https://devdocs.io/opengl~4/glpushdebuggroup.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPushDebugGroupKHR`](../../docs/core_catalog/bindings/image.lm2#L24336)

  **Форма вызова [`glPushDebugGroupKHR`](../../docs/core_catalog/bindings/image.lm2#L24336):**

  ```lm2
  image\gpu\sdl\glPushDebugGroupKHR(input_source input_id input_length input_message)
  ```

  Источник: [SDL_opengles2_gl2ext.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-128) · [Адаптер LMX: image.lm2:24325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24325) · [gl.xml:22105](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22105)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea09c3ff0a5776d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPushGroupMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L30604)

  **Форма вызова [`glPushGroupMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L30604):**

  ```lm2
  image\gpu\sdl\glPushGroupMarkerEXT(input_length input_marker)
  ```

  Источник: [SDL_opengl_glext.h:7079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7079) · [Адаптер LMX: image.lm2:30591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30591) · [gl.xml:22113](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22113)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b119a95ca527527d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStringMarkerGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L30149)

  **Форма вызова [`glStringMarkerGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L30149):**

  ```lm2
  image\gpu\sdl\glStringMarkerGREMEDY(input_len input_string)
  ```

  Источник: [SDL_opengl_glext.h:9400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9400) · [Адаптер LMX: image.lm2:30142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30142) · [gl.xml:23745](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23745)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73fb423d9ea931bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sg_pop_debug_group`](../../docs/core_catalog/bindings/image.lm2#L58664)

  **Форма вызова [`sg_pop_debug_group`](../../docs/core_catalog/bindings/image.lm2#L58664):**

  ```lm2
  image\gpu\sokol\sg_pop_debug_group()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30113) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

  Источник: [sokol_gfx.h:6292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6292) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_37265cdaeacc12d3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6292 (sokol: sg_pop_debug_group)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6292) · [Адаптер LMX: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58557)

- [`image\gpu\sg_push_debug_group`](../../docs/core_catalog/bindings/image.lm2#L56301)

  **Форма вызова [`sg_push_debug_group`](../../docs/core_catalog/bindings/image.lm2#L56301):**

  ```lm2
  image\gpu\sokol\sg_push_debug_group(input_name)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30106) · [Адаптер LMX: image.lm2:56297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56297)

  Источник: [sokol_gfx.h:6291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6291) · [Адаптер LMX: image.lm2:56297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56297) · [sokol_gfx.h:6291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6291) · [Адаптер LMX: image.lm2:56297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56297)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_553395a61496c229).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6291 (sokol: sg_push_debug_group)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6291) · [Адаптер LMX: image.lm2:56297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56297)

<a id="family-diagnostics-messages"></a>
### Получение и управление сообщениями

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `callback`, `userParam`, `user_data`, `ctx` | Обработчик сообщения и его пользовательские данные/контекст. Данные сохраняются до отключения обработчика. |
| `source`, `sources`, `type`, `types`, `severity`, `severities`, `category`, `categories`, `id`, `ids`, `count`, `enabled` | Фильтры источника, вида, важности и номера сообщения; enabled включает выбранные сообщения, count задаёт число записей. |
| `message`, `messageLog`, `buf`, `bufSize`, `length`, `lengths` | Текст сообщения или буфер журнала, ёмкость в байтах и длины возвращённых сообщений. |
| `renderer`, `str`, `x`, `y` | Renderer, текст и экранные координаты для отладочной печати. |
| `fmt`, `varargs`, `filename`, `line_nr`, `tag`, `log_item`, `log_level` | Формат и аргументы сообщения, файл/строка, подсистема и код/уровень записи журнала. |

- [`image\gpu\RenderDebugText`](../../docs/core_catalog/bindings/image.lm2#L46744)

  Нарисуйте текст отладки в SDL_Renderer.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderDebugText`](../../docs/core_catalog/bindings/image.lm2#L46744):**

  ```lm2
  image\gpu\sdl\RenderDebugText(input_renderer input_x input_y input_str)
  ```

  <a id="worked-capi_9909b83c0c330c66"></a>
  **Пример на LMX · `SDL_RenderDebugText`**

  Сохраним ответ `RenderDebugText` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\RenderDebugText(renderer x y str)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function преобразует текстовую строку в SDL_Renderer. Обратите внимание, что это удобная function для отладки с серьезными ограничениями, которая не предназначена для использования в производственных приложениях и играх.

  Среди этих ограничений:

  - Он принимает строки UTF-8 , но отображает только символы ASCII.
  - Имеет одинарный крошечный размер (8х8 пикселей). Вы можете использовать логическое представление или SDL_SetRenderScale(), чтобы настроить его.
  - Он использует простой, жестко закодированный растровый шрифт. Он не позволяет выбирать разные шрифты и не поддерживает truetype для правильного масштабирования.
  - Он не выполняет перенос слов и не рассматривает символы новой строки как разрыв строки. Если текст выходит из окна, он исчез.

  Для серьезного рендеринга текста есть несколько хороших вариантов, например SDL_ttf, stb_truetype,  или другие внешние библиотеки.

  При первом использовании это создаст внутреннюю texture для рендеринга глифов.
  Эта texture будет жить до тех пор, пока рендерер не будет уничтожен.

  Текст рисуется цветом, заданным SDL_SetRenderDrawColor().

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderDebugTextFormat
  са: SDL_DEBUG_TEXT_FONT_CHARACTER_SIZE

  </details>

  **Реализация C:** [SDL_render.c:6010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-6010)

  Источник: [SDL_render.h:2817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2817) · [Адаптер LMX: image.lm2:46731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46731) · [SDL_render.h:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2856) · [Адаптер LMX: image.lm2:46731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46731)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9909b83c0c330c66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderDebugText](https://wiki.libsdl.org/SDL3/SDL_RenderDebugText) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderDebugTextFormat`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad3ee8c3b4f8cb2b)

  Нарисуйте текст отладки в SDL_Renderer.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова `SDL_RenderDebugTextFormat`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function будет отображать string format в стиле printf() для средства визуализации.
  Обратите внимание, что это удобная function для отладки с серьезными ограничениями, и она не предназначена для использования в производственных приложениях и играх.

  Полный список ограничений и другую полезную информацию см. в SDL_RenderDebugText.

  ... дополнительные parameter, соответствующие token % в string `fmt`, если таковые имеются.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderDebugText
  са: SDL_DEBUG_TEXT_FONT_CHARACTER_SIZE

  </details>

  **Реализация C:** [SDL_render.c:6039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-6039)

  Источник: [SDL_render.h:2858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2858) · [Описание LMX: platform_extra_sdl3.lmx:5774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5774) · [SDL_render.h:2884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2884) · [Описание LMX: platform_extra_sdl3.lmx:5774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-5774)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad3ee8c3b4f8cb2b).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderDebugTextFormat](https://wiki.libsdl.org/SDL3/SDL_RenderDebugTextFormat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDebugMessageCallback`](../../docs/core_catalog/bindings/image.lm2#L12610)

  **Форма вызова [`glDebugMessageCallback`](../../docs/core_catalog/bindings/image.lm2#L12610):**

  ```lm2
  image\gpu\sdl\glDebugMessageCallback(input_callback input_userParam)
  ```

  Источник: [SDL_opengl_glext.h:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2804) · [Адаптер LMX: image.lm2:12603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12603) · [gl.xml:10573](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10573)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8465ab63cb5faf44).

  **По теме:** [DevDocs: glDebugMessageCallback](https://devdocs.io/opengl~4/gldebugmessagecallback.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDebugMessageCallbackAMD`](../../docs/core_catalog/bindings/image.lm2#L12574)

  **Форма вызова [`glDebugMessageCallbackAMD`](../../docs/core_catalog/bindings/image.lm2#L12574):**

  ```lm2
  image\gpu\sdl\glDebugMessageCallbackAMD(input_callback input_userParam)
  ```

  Источник: [SDL_opengl_glext.h:5719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5719) · [Адаптер LMX: image.lm2:12567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12567) · [gl.xml:10578](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10578)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43461cddb74d8aad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDebugMessageCallbackARB`](../../docs/core_catalog/bindings/image.lm2#L12586)

  **Форма вызова [`glDebugMessageCallbackARB`](../../docs/core_catalog/bindings/image.lm2#L12586):**

  ```lm2
  image\gpu\sdl\glDebugMessageCallbackARB(input_callback input_userParam)
  ```

  Источник: [SDL_opengl_glext.h:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3370) · [Адаптер LMX: image.lm2:12579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12579) · [gl.xml:10583](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10583)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f8ee3fb86ca90e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDebugMessageCallbackKHR`](../../docs/core_catalog/bindings/image.lm2#L12598)

  **Форма вызова [`glDebugMessageCallbackKHR`](../../docs/core_catalog/bindings/image.lm2#L12598):**

  ```lm2
  image\gpu\sdl\glDebugMessageCallbackKHR(input_callback input_userParam)
  ```

  Источник: [SDL_opengles2_gl2ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-126) · [Адаптер LMX: image.lm2:12591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12591) · [gl.xml:10589](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10589)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0171df224bc5bab1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDebugMessageControl`](../../docs/core_catalog/bindings/image.lm2#L13769)

  **Форма вызова [`glDebugMessageControl`](../../docs/core_catalog/bindings/image.lm2#L13769):**

  ```lm2
  image\gpu\sdl\glDebugMessageControl(input_source input_type input_severity input_count input_ids input_enabled)
  ```

  Источник: [SDL_opengl_glext.h:2802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2802) · [Адаптер LMX: image.lm2:13753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13753) · [glDebugMessageControl.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDebugMessageControl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d13d382c10bca226).

  **По теме:** [DevDocs: glDebugMessageControl](https://devdocs.io/opengl~4/gldebugmessagecontrol.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDebugMessageControlARB`](../../docs/core_catalog/bindings/image.lm2#L13780)

  **Форма вызова [`glDebugMessageControlARB`](../../docs/core_catalog/bindings/image.lm2#L13780):**

  ```lm2
  image\gpu\sdl\glDebugMessageControlARB(input_source input_type input_severity input_count input_ids input_enabled)
  ```

  Источник: [SDL_opengl_glext.h:3368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3368) · [Адаптер LMX: image.lm2:13753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13753) · [glDebugMessageControl.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDebugMessageControl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ecf61f198be926ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L13800)

  **Форма вызова [`glDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L13800):**

  ```lm2
  image\gpu\sdl\glDebugMessageControlKHR(input_source input_type input_severity input_count input_ids input_enabled)
  ```

  Источник: [SDL_opengles2_gl2ext.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-124) · [Адаптер LMX: image.lm2:13784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13784) · [glDebugMessageControl.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDebugMessageControl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b4cc2741c92c867).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDebugMessageEnableAMD`](../../docs/core_catalog/bindings/image.lm2#L16192)

  **Форма вызова [`glDebugMessageEnableAMD`](../../docs/core_catalog/bindings/image.lm2#L16192):**

  ```lm2
  image\gpu\sdl\glDebugMessageEnableAMD(input_category input_severity input_count input_ids input_enabled)
  ```

  Источник: [SDL_opengl_glext.h:5717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5717) · [Адаптер LMX: image.lm2:16179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16179) · [gl.xml:10624](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10624)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f2491980211e5a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDebugMessageInsert`](../../docs/core_catalog/bindings/image.lm2#L16317)

  **Форма вызова [`glDebugMessageInsert`](../../docs/core_catalog/bindings/image.lm2#L16317):**

  ```lm2
  image\gpu\sdl\glDebugMessageInsert(input_source input_type input_id input_severity input_length input_buf)
  ```

  Источник: [SDL_opengl_glext.h:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2803) · [Адаптер LMX: image.lm2:16302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16302) · [gl.xml:10632](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10632)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37c4bacbc1125c1e).

  **По теме:** [DevDocs: glDebugMessageInsert](https://devdocs.io/opengl~4/gldebugmessageinsert.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDebugMessageInsertAMD`](../../docs/core_catalog/bindings/image.lm2#L16611)

  **Форма вызова [`glDebugMessageInsertAMD`](../../docs/core_catalog/bindings/image.lm2#L16611):**

  ```lm2
  image\gpu\sdl\glDebugMessageInsertAMD(input_category input_severity input_id input_length input_buf)
  ```

  Источник: [SDL_opengl_glext.h:5718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5718) · [Адаптер LMX: image.lm2:16598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16598) · [gl.xml:10641](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10641)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5ce28063105d9e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDebugMessageInsertARB`](../../docs/core_catalog/bindings/image.lm2#L16327)

  **Форма вызова [`glDebugMessageInsertARB`](../../docs/core_catalog/bindings/image.lm2#L16327):**

  ```lm2
  image\gpu\sdl\glDebugMessageInsertARB(input_source input_type input_id input_severity input_length input_buf)
  ```

  Источник: [SDL_opengl_glext.h:3369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3369) · [Адаптер LMX: image.lm2:16302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16302) · [gl.xml:10649](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10649)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a74c07ece553b95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDebugMessageInsertKHR`](../../docs/core_catalog/bindings/image.lm2#L16346)

  **Форма вызова [`glDebugMessageInsertKHR`](../../docs/core_catalog/bindings/image.lm2#L16346):**

  ```lm2
  image\gpu\sdl\glDebugMessageInsertKHR(input_source input_type input_id input_severity input_length input_buf)
  ```

  Источник: [SDL_opengles2_gl2ext.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-125) · [Адаптер LMX: image.lm2:16331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16331) · [gl.xml:10659](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10659)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb3de46ff5aab074).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetDebugMessageLog`](../../docs/core_catalog/bindings/image.lm2#L41027)

  **Форма вызова [`glGetDebugMessageLog`](../../docs/core_catalog/bindings/image.lm2#L41027):**

  ```lm2
  image\gpu\sdl\glGetDebugMessageLog(input_count input_bufSize input_sources input_types input_ids input_severities input_lengths input_messageLog)
  ```

  Источник: [SDL_opengl_glext.h:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2805) · [Адаптер LMX: image.lm2:41007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41007) · [glGetDebugMessageLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetDebugMessageLog.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84a649ea6bd4eebf).

  **По теме:** [DevDocs: glGetDebugMessageLog](https://devdocs.io/opengl~4/glgetdebugmessagelog.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetDebugMessageLogAMD`](../../docs/core_catalog/bindings/image.lm2#L41086)

  **Форма вызова [`glGetDebugMessageLogAMD`](../../docs/core_catalog/bindings/image.lm2#L41086):**

  ```lm2
  image\gpu\sdl\glGetDebugMessageLogAMD(input_count input_bufSize input_categories input_severities input_ids input_lengths input_message)
  ```

  Источник: [SDL_opengl_glext.h:5720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5720) · [Адаптер LMX: image.lm2:41069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41069) · [gl.xml:13537](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13537)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ebb4fbb669750fe).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetDebugMessageLogARB`](../../docs/core_catalog/bindings/image.lm2#L41040)

  **Форма вызова [`glGetDebugMessageLogARB`](../../docs/core_catalog/bindings/image.lm2#L41040):**

  ```lm2
  image\gpu\sdl\glGetDebugMessageLogARB(input_count input_bufSize input_sources input_types input_ids input_severities input_lengths input_messageLog)
  ```

  Источник: [SDL_opengl_glext.h:3371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3371) · [Адаптер LMX: image.lm2:41007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41007) · [glGetDebugMessageLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetDebugMessageLog.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c1326e68d11e15a).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetDebugMessageLogKHR`](../../docs/core_catalog/bindings/image.lm2#L41064)

  **Форма вызова [`glGetDebugMessageLogKHR`](../../docs/core_catalog/bindings/image.lm2#L41064):**

  ```lm2
  image\gpu\sdl\glGetDebugMessageLogKHR(input_count input_bufSize input_sources input_types input_ids input_severities input_lengths input_messageLog)
  ```

  Источник: [SDL_opengles2_gl2ext.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-127) · [Адаптер LMX: image.lm2:41044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41044) · [glGetDebugMessageLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetDebugMessageLog.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e2144c92a8341c85).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetError`](../../docs/core_catalog/bindings/image.lm2#L48146)

  **Форма вызова [`glGetError`](../../docs/core_catalog/bindings/image.lm2#L48146):**

  ```lm2
  image\gpu\sdl\glGetError()
  ```

  Источник: [SDL_opengl.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-868) · [Адаптер LMX: image.lm2:48141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48141)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0bd5ca52e65cd25b).

  **По теме:** [DevDocs: glGetError](https://devdocs.io/opengl~4/glgeterror.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sgl_context_error`](../../docs/core_catalog/bindings/image.lm2#L61103)

  **Форма вызова [`sgl_context_error`](../../docs/core_catalog/bindings/image.lm2#L61103):**

  ```lm2
  image\gpu\sokol\sgl_context_error(input_ctx)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3719) · [Адаптер LMX: image.lm2:61098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61098)

  Источник: [sokol_gl.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-837) · [Адаптер LMX: image.lm2:61098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61098)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e63e39ccee0d5ee3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:837 (sokol: sgl_context_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-837) · [Адаптер LMX: image.lm2:61098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-61098)

- [`image\gpu\sgl_error`](../../docs/core_catalog/bindings/image.lm2#L58532)

  **Форма вызова [`sgl_error`](../../docs/core_catalog/bindings/image.lm2#L58532):**

  ```lm2
  image\gpu\sokol\sgl_error()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3707) · [Адаптер LMX: image.lm2:58527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58527)

  Источник: [sokol_gl.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-836) · [Адаптер LMX: image.lm2:58527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58527)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3153398117d01318).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:836 (sokol: sgl_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-836) · [Адаптер LMX: image.lm2:58527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58527)

- [`image\gpu\slog_func`](../../docs/core_catalog/bindings/image.lm2#L56981)

  Подключите эту function к элементу структуры logger.func при инициализации любого из заголовков sokol. Например, для sokol_audio.h это будет выглядеть так:

  **Форма вызова [`slog_func`](../../docs/core_catalog/bindings/image.lm2#L56981):**

  ```lm2
  image\gpu\sokol\slog_func(input_tag input_log_level input_log_item input_message input_line_nr input_filename input_user_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  saudio_setup(&(saudio_desc){ .logger = { .func = slog_func } });

  </details>

  **Реализация в заголовке:** [sokol_log.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=ru#line-252) · [Адаптер LMX: image.lm2:56963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56963)

  Источник: [sokol_log.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=ru#line-124) · [Адаптер LMX: image.lm2:56963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56963) · [sokol_log.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_log.h&lang=ru#line-134) · [Адаптер LMX: image.lm2:56963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56963)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ccf8395681f46c77).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

<a id="family-diagnostics-capabilities"></a>
### Драйверы и возможности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `name`, `index` | Запрашиваемая строка возможностей/драйвера и её индекс. |
| `driverControl`, `driverControls`, `num`, `size` | Идентификатор настройки драйвера либо выходной список, его ёмкость и количество. |
| `driverControlString`, `bufSize`, `length` | Буфер описания настройки, его ёмкость и фактическая длина строки. |

- [`image\gpu\GetGPUDriver`](../../docs/core_catalog/bindings/image.lm2#L10686)

  Получите имя встроенного драйвера GPU.

  **Результат:** имя драйвера GPU с заданным **index**.

  **Форма вызова [`SDL_GetGPUDriver`](../../docs/core_catalog/bindings/image.lm2#L10686):**

  ```lm2
  image\gpu\sdl\GetGPUDriver(input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Драйверы GPU представлены в том порядке, в котором они обычно проверяются при инициализации.

  Имена драйверов представляют собой простые идентификаторы с низким ASCII, например "vulkan",
  "metal"  или "direct3d12". Они никогда не содержат символов Юникода и не являются именами собственными.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetNumGPUDrivers

  </details>

  **Реализация C:** [SDL_gpu.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-768)

  Источник: [SDL_gpu.h:2448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2448) · [Адаптер LMX: image.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10679) · [SDL_gpu.h:2465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2465) · [Адаптер LMX: image.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10679)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b11dee73f3ca112e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GetGPUDriver](https://wiki.libsdl.org/SDL3/SDL_GetGPUDriver) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetNumGPUDrivers`](../../docs/core_catalog/bindings/image.lm2#L48479)

  Получите количество драйверов GPU, скомпилированных в SDL.

  **Результат:** количество встроенных драйверов GPU.

  **Форма вызова [`SDL_GetNumGPUDrivers`](../../docs/core_catalog/bindings/image.lm2#L48479):**

  ```lm2
  image\gpu\sdl\GetNumGPUDrivers()
  ```

  <a id="worked-capi_30764ace3500210b"></a>
  **Пример на LMX · `SDL_GetNumGPUDrivers`**

  Сравним результат `GetNumGPUDrivers` с порогом 16, включая саму границу.

  ```lm2
  int: measured := image\gpu\sdl\GetNumGPUDrivers()
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetGPUDriver

  </details>

  **Реализация C:** [SDL_gpu.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-759)

  Источник: [SDL_gpu.h:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2437) · [Адаптер LMX: image.lm2:48472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48472) · [SDL_gpu.h:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2446) · [Адаптер LMX: image.lm2:48472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48472)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30764ace3500210b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GetNumGPUDrivers](https://wiki.libsdl.org/SDL3/SDL_GetNumGPUDrivers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetNumRenderDrivers`](../../docs/core_catalog/bindings/image.lm2#L48486)

  Получите количество драйверов 2D-рендеринга, доступных для текущего дисплея.

  **Результат:** количество встроенных драйверов рендеринга.

  **Форма вызова [`SDL_GetNumRenderDrivers`](../../docs/core_catalog/bindings/image.lm2#L48486):**

  ```lm2
  image\gpu\sdl\GetNumRenderDrivers()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Драйвер рендеринга — это набор кода, который обрабатывает рендеринг и управление texture на конкретном дисплее. Обычно есть только один, но у некоторых драйверов может быть несколько с разными возможностями.

  Их может не быть, если SDL был скомпилирован без поддержки рендеринга.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateRenderer
  са: SDL_GetRenderDriver

  </details>

  **Реализация C:** [SDL_render.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-892)

  Источник: [SDL_render.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-174) · [Адаптер LMX: image.lm2:48472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48472) · [SDL_render.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-192) · [Адаптер LMX: image.lm2:48472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48472)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91a2ffae1ecc01b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumRenderDrivers](https://wiki.libsdl.org/SDL3/SDL_GetNumRenderDrivers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderDriver`](../../docs/core_catalog/bindings/image.lm2#L10693)

  Используйте эту function, чтобы получить имя встроенного драйвера 2D-рендеринга.

  **Результат:** имя драйвера рендеринга по запрошенному index или NULL, если указан неверный index.

  **Форма вызова [`SDL_GetRenderDriver`](../../docs/core_catalog/bindings/image.lm2#L10693):**

  ```lm2
  image\gpu\sdl\GetRenderDriver(input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Список драйверов рендеринга приведен в том порядке, в котором они обычно инициализируются по умолчанию; драйверы, которые кажется разумнее выбрать первыми (насколько считают разработчики SDL), находятся в списке раньше.

  Имена драйверов представляют собой простые идентификаторы с низким ASCII, например "opengl",
  "direct3d12"  или "metal". Они никогда не содержат символов Юникода и не являются именами собственными.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetNumRenderDrivers

  </details>

  **Реализация C:** [SDL_render.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-901)

  Источник: [SDL_render.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-194) · [Адаптер LMX: image.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10679) · [SDL_render.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-216) · [Адаптер LMX: image.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10679)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c7aca7f490b0227d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderDriver](https://wiki.libsdl.org/SDL3/SDL_GetRenderDriver) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableDriverControlQCOM`](../../docs/core_catalog/bindings/image.lm2#L8453)

  **Форма вызова [`glDisableDriverControlQCOM`](../../docs/core_catalog/bindings/image.lm2#L8453):**

  ```lm2
  image\gpu\sdl\glDisableDriverControlQCOM(input_driverControl)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3832) · [Адаптер LMX: image.lm2:8448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8448) · [gl.xml:11092](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11092)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8a8034f3eb4d2ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableDriverControlQCOM`](../../docs/core_catalog/bindings/image.lm2#L8458)

  **Форма вызова [`glEnableDriverControlQCOM`](../../docs/core_catalog/bindings/image.lm2#L8458):**

  ```lm2
  image\gpu\sdl\glEnableDriverControlQCOM(input_driverControl)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3831) · [Адаптер LMX: image.lm2:8448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8448) · [gl.xml:11789](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11789)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fea27627aa57b98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetDriverControlStringQCOM`](../../docs/core_catalog/bindings/image.lm2#L41102)

  **Форма вызова [`glGetDriverControlStringQCOM`](../../docs/core_catalog/bindings/image.lm2#L41102):**

  ```lm2
  image\gpu\sdl\glGetDriverControlStringQCOM(input_driverControl input_bufSize input_length input_driverControlString)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3830) · [Адаптер LMX: image.lm2:41091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41091) · [gl.xml:13603](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13603)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_596aa07deae38a24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetDriverControlsQCOM`](../../docs/core_catalog/bindings/image.lm2#L45452)

  **Форма вызова [`glGetDriverControlsQCOM`](../../docs/core_catalog/bindings/image.lm2#L45452):**

  ```lm2
  image\gpu\sdl\glGetDriverControlsQCOM(input_num input_size input_driverControls)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3829) · [Адаптер LMX: image.lm2:45443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45443) · [gl.xml:13610](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13610)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8bb992ef73f403d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetString`](../../docs/core_catalog/bindings/image.lm2#L5007)

  **Форма вызова [`glGetString`](../../docs/core_catalog/bindings/image.lm2#L5007):**

  ```lm2
  image\gpu\sdl\glGetString(input_name)
  ```

  Источник: [SDL_opengl.h:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-870) · [Адаптер LMX: image.lm2:5001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5001) · [glGetString.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetString.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5005b01d03aca8f1).

  **По теме:** [DevDocs: glGetString](https://devdocs.io/opengl~4/glgetstring.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetStringi`](../../docs/core_catalog/bindings/image.lm2#L23505)

  **Форма вызова [`glGetStringi`](../../docs/core_catalog/bindings/image.lm2#L23505):**

  ```lm2
  image\gpu\sdl\glGetStringi(input_name input_index)
  ```

  Источник: [SDL_opengl_glext.h:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1559) · [Адаптер LMX: image.lm2:23497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23497) · [glGetString.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetString.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fab46294236d331).

  **По теме:** [DevDocs: glGetStringi](https://devdocs.io/opengl~4/glgetstring.xhtml#glGetStringi) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-diagnostics-names"></a>
### Имена графических ресурсов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `buffer`, `text` | Устройство SDL, его буфер и отладочное имя, присваиваемое этому буферу. |

- [`image\gpu\SetGPUBufferName`](../../docs/core_catalog/bindings/image.lm2#L45969)

  Устанавливает произвольную строковую константу для обозначения buffer.

  **Форма вызова [`SDL_SetGPUBufferName`](../../docs/core_catalog/bindings/image.lm2#L45969):**

  ```lm2
  image\gpu\sdl\SetGPUBufferName(input_device input_buffer input_text)
  ```

  <a id="worked-capi_d875618aea54ec70"></a>
  **Пример на LMX · `SDL_SetGPUBufferName`**

  Вызовем `SetGPUBufferName` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\SetGPUBufferName(device buffer text)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вместо этой function следует использовать SDL_PROP_GPU_BUFFER_CREATE_NAME_STRING с SDL_CreateGPUBuffer, чтобы избежать проблем с thread-safe.

  Именование отладки

  thread-safe: эта function не является thread-safe, вы должны убедиться, что buffer не используется одновременно каким-либо другим thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUBuffer

  </details>

  **Реализация C:** [SDL_gpu.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1433)

  Источник: [SDL_gpu.c:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1431) · [SDL_gpu.h:2939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2939) · [Адаптер LMX: image.lm2:45960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45960)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d875618aea54ec70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_SetGPUBufferName](https://wiki.libsdl.org/SDL3/SDL_SetGPUBufferName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-diagnostics-valid"></a>
### Состояние подсистемы

**Аргументы**

Аргументов нет: sg_isvalid проверяет, подготовлена ли текущая графическая подсистема Sokol.

- [`image\gpu\sg_isvalid`](../../docs/core_catalog/bindings/image.lm2#L58260)

  **Форма вызова [`sg_isvalid`](../../docs/core_catalog/bindings/image.lm2#L58260):**

  ```lm2
  image\gpu\sokol\sg_isvalid()
  ```

  <a id="worked-capi_5ba9f62d7d2ec7ef"></a>
  **Пример на LMX · `sg_isvalid`**

  Сохраним ответ `sg_isvalid` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sokol\sg_isvalid()
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [sokol_gfx.h:28818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28818) · [Адаптер LMX: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

  Источник: [sokol_gfx.h:6288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6288) · [Адаптер LMX: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5ba9f62d7d2ec7ef).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6288 (sokol: sg_isvalid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6288) · [Адаптер LMX: image.lm2:58201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58201)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
