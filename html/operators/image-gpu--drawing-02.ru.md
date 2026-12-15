# Рисование и dispatch — 2

Рисование и dispatch — библиотека Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54036) | Окно приложения, ввод, графика и загрузка ресурсов. |

<a id="purpose-drawing"></a>
## Рисование и dispatch

Команда рисования использует подготовленные вершины, программу, ресурсы и состояние. Индексные формы читают порядок вершин из отдельного буфера; indirect-формы получают параметры команды из памяти. Dispatch запускает вычислительные группы.

<a id="family-drawing-pipeline"></a>
### Подготовка pipeline

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `pip` | Pipeline с графическими или вычислительными стадиями. |
| `desc` | Описание создаваемого pipeline и его состояние. |
| `ctx` | Контекст/командный буфер либо проход, в котором pipeline станет текущим. |

- [`image\gpu\sg_alloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56100)

  **Форма вызова [`sg_alloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56100):**

  ```lm2
  image\gpu\sokol\sg_alloc_pipeline()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28943) · [LMX adapter: image.lm2:56095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56095)

  Источник: [sokol_gfx.h:6395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6395) · [LMX adapter: image.lm2:56095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56095)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1f290f1c1e6f4239).

  <a id="reading-method-capi_1f290f1c1e6f4239"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sg_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57401)

  **Форма вызова [`sg_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57401):**

  ```lm2
  image\gpu\sokol\sg_apply_pipeline(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29604) · [LMX adapter: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  Источник: [sokol_gfx.h:6316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6316) · [LMX adapter: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_087c95bdd70e1fc1).

  <a id="reading-method-capi_087c95bdd70e1fc1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sg_dealloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57406)

  **Форма вызова [`sg_dealloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57406):**

  ```lm2
  image\gpu\sokol\sg_dealloc_pipeline(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29009) · [LMX adapter: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  Источник: [sokol_gfx.h:6401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6401) · [LMX adapter: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a1a2599832a1157c).

  <a id="reading-method-capi_a1a2599832a1157c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sg_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57411)

  **Форма вызова [`sg_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57411):**

  ```lm2
  image\gpu\sokol\sg_destroy_pipeline(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29489) · [LMX adapter: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  Источник: [sokol_gfx.h:6307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6307) · [LMX adapter: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_626ef9fba6e99613).

  <a id="reading-method-capi_626ef9fba6e99613"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sg_fail_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57416)

  **Форма вызова [`sg_fail_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57416):**

  ```lm2
  image\gpu\sokol\sg_fail_pipeline(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29267) · [LMX adapter: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  Источник: [sokol_gfx.h:6419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6419) · [LMX adapter: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2d100f4f909997ac).

  <a id="reading-method-capi_2d100f4f909997ac"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sg_init_pipeline`](../../docs/core_catalog/bindings/image.lm2#L55393)

  **Форма вызова [`sg_init_pipeline`](../../docs/core_catalog/bindings/image.lm2#L55393):**

  ```lm2
  image\gpu\sokol\sg_init_pipeline(input_pip input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29099) · [LMX adapter: image.lm2:55387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55387)

  Источник: [sokol_gfx.h:6407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6407) · [LMX adapter: image.lm2:55387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55387)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c0710656402da259).

  <a id="reading-method-capi_c0710656402da259"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sg_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56665)

  **Форма вызова [`sg_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56665):**

  ```lm2
  image\gpu\sokol\sg_make_pipeline(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29395) · [LMX adapter: image.lm2:56660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56660)

  Источник: [sokol_gfx.h:6301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6301) · [LMX adapter: image.lm2:56660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56660)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b63352b3c89bbde6).

  <a id="reading-method-capi_b63352b3c89bbde6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sg_uninit_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57421)

  **Форма вызова [`sg_uninit_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57421):**

  ```lm2
  image\gpu\sokol\sg_uninit_pipeline(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29187) · [LMX adapter: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  Источник: [sokol_gfx.h:6413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6413) · [LMX adapter: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9dec7817e6c0bcc3).

  <a id="reading-method-capi_9dec7817e6c0bcc3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_context_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L55487)

  **Форма вызова [`sgl_context_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L55487):**

  ```lm2
  image\gpu\sokol\sgl_context_make_pipeline(input_ctx input_desc)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3806) · [LMX adapter: image.lm2:55480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55480)

  Источник: [sokol_gl.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-858) · [LMX adapter: image.lm2:55480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55480)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_25fb5c8f94cf28c3).

  <a id="reading-method-capi_25fb5c8f94cf28c3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57758)

  **Форма вызова [`sgl_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57758):**

  ```lm2
  image\gpu\sokol\sgl_destroy_pipeline(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3816) · [LMX adapter: image.lm2:57754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57754)

  Источник: [sokol_gl.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-859) · [LMX adapter: image.lm2:57754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57754) · [sokol_gl.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-859) · [LMX adapter: image.lm2:57754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57754)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_38ca8a850fa82d96).

  <a id="reading-method-capi_38ca8a850fa82d96"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_load_default_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56367)

  function stack конвейера

  **Форма вызова [`sgl_load_default_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56367):**

  ```lm2
  image\gpu\sokol\sgl_load_default_pipeline()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3831) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-872) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186) · [sokol_gl.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-873) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_42c7fa91916ee927).

  <a id="reading-method-capi_42c7fa91916ee927"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_load_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57763)

  **Форма вызова [`sgl_load_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57763):**

  ```lm2
  image\gpu\sokol\sgl_load_pipeline(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3821) · [LMX adapter: image.lm2:57754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57754)

  Источник: [sokol_gl.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-874) · [LMX adapter: image.lm2:57754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57754) · [sokol_gl.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-874) · [LMX adapter: image.lm2:57754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57754)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bfa25dc48b097ed2).

  <a id="reading-method-capi_bfa25dc48b097ed2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56684)

  создавать и уничтожать object конвейера

  **Форма вызова [`sgl_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56684):**

  ```lm2
  image\gpu\sokol\sgl_make_pipeline(input_desc)
  ```

  <a id="worked-capi_4e0c25d81ab4eef2"></a>
  **Пример на LMX · `sgl_make_pipeline`**

  Соберём входные данные для `sgl_make_pipeline` в одном описании метода.

  ```lm2
  ReadSglMakePipeline:
      const: desc :@image\gpu\sokol\sg_pipeline_desc
      return: image\gpu\sokol\sgl_pipeline
      run:
          return: image\gpu\sokol\sgl_make_pipeline(desc)
  ```

  При вызове `run` получим значение типа `sgl_pipeline`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [sokol_gl.h:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3796) · [LMX adapter: image.lm2:56678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56678)

  Источник: [sokol_gl.h:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-856) · [LMX adapter: image.lm2:56678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56678) · [sokol_gl.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-857) · [LMX adapter: image.lm2:56678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56678)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4e0c25d81ab4eef2).

  <a id="reading-method-capi_4e0c25d81ab4eef2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_pop_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56398)

  **Форма вызова [`sgl_pop_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56398):**

  ```lm2
  image\gpu\sokol\sgl_pop_pipeline()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3856) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-876) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8529810bf5c52993).

  <a id="reading-method-capi_8529810bf5c52993"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_push_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56408)

  **Форма вызова [`sgl_push_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56408):**

  ```lm2
  image\gpu\sokol\sgl_push_pipeline()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3841) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-875) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_008136473ccbe664).

  <a id="reading-method-capi_008136473ccbe664"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-drawing-compute"></a>
### Вычисления и копирование

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `num_groups_x`, `num_groups_y`, `num_groups_z` | Количество рабочих групп по каждой оси. |
| `buf`, `offset` | Буфер indirect-команды и её байтовое смещение. При indirect размеры запуска читаются из этого буфера. |

- [`image\gpu\sg_dispatch`](../../docs/core_catalog/bindings/image.lm2#L54660)

  **Форма вызова [`sg_dispatch`](../../docs/core_catalog/bindings/image.lm2#L54660):**

  ```lm2
  image\gpu\sokol\sg_dispatch(input_num_groups_x input_num_groups_y input_num_groups_z)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29798) · [LMX adapter: image.lm2:54654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54654)

  Источник: [sokol_gfx.h:6322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6322) · [LMX adapter: image.lm2:54654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54654) · [sokol_gfx.h:6322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6322) · [LMX adapter: image.lm2:54654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54654)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_56f13cf1957ec1e6).

  <a id="reading-method-capi_56f13cf1957ec1e6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sg_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L55354)

  **Форма вызова [`sg_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L55354):**

  ```lm2
  image\gpu\sokol\sg_dispatch_indirect(input_buf input_offset)
  ```

  <a id="worked-capi_a79e48141c6eb60e"></a>
  **Пример на LMX · `sg_dispatch_indirect`**

  Посчитаем вызовы `sg_dispatch_indirect` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sokol\sg_dispatch_indirect(buf offset)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [sokol_gfx.h:29817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29817) · [LMX adapter: image.lm2:55348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55348)

  Источник: [sokol_gfx.h:6323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6323) · [LMX adapter: image.lm2:55348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55348) · [sokol_gfx.h:6323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6323) · [LMX adapter: image.lm2:55348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55348)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a79e48141c6eb60e).

  <a id="reading-method-capi_a79e48141c6eb60e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-drawing-indirect"></a>
### Indirect-команды

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf`, `offset` | Командный буфер и адрес/смещение массива indirect-команд в байтах. |

- [`image\gpu\sg_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L55360)

  **Форма вызова [`sg_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L55360):**

  ```lm2
  image\gpu\sokol\sg_draw_indirect(input_buf input_offset)
  ```

  <a id="worked-capi_9224b9376933d079"></a>
  **Пример на LMX · `sg_draw_indirect`**

  Посчитаем вызовы `sg_draw_indirect` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sokol\sg_draw_indirect(buf offset)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [sokol_gfx.h:29772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29772) · [LMX adapter: image.lm2:55348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55348)

  Источник: [sokol_gfx.h:6321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6321) · [LMX adapter: image.lm2:55348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55348) · [sokol_gfx.h:6321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6321) · [LMX adapter: image.lm2:55348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55348)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9224b9376933d079).

  <a id="reading-method-capi_9224b9376933d079"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-drawing-geometry"></a>
### Геометрия и рисование

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `base_element`, `num_elements` | Начальный элемент и число вершин либо индексов в текущих привязках Sokol. Вид примитива задаётся выбранным pipeline. |
| `ctx`, `layer_id` | Графический проход/контекст или командный буфер и слой рисования. |
| `base_vertex`, `base_instance`, `num_instances` | Смещение индексов вершин, первый экземпляр и число экземпляров. |
| `s` | Источник/назначение пикселей, формат, выбранное состояние и маски очистки/сохранения; s задаёт общее масштабирование в Sokol. |

- [`image\gpu\sg_draw`](../../docs/core_catalog/bindings/image.lm2#L54585)

  **Форма вызова [`sg_draw`](../../docs/core_catalog/bindings/image.lm2#L54585):**

  ```lm2
  image\gpu\sokol\sg_draw(input_base_element input_num_elements input_num_instances)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29742) · [LMX adapter: image.lm2:54579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54579)

  Источник: [sokol_gfx.h:6319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6319) · [LMX adapter: image.lm2:54579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54579)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_04b22cb3e6c17b60).

  <a id="reading-method-capi_04b22cb3e6c17b60"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sg_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L54575)

  **Форма вызова [`sg_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L54575):**

  ```lm2
  image\gpu\sokol\sg_draw_ex(input_base_element input_num_elements input_num_instances input_base_vertex input_base_instance)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29757) · [LMX adapter: image.lm2:54567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54567)

  Источник: [sokol_gfx.h:6320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6320) · [LMX adapter: image.lm2:54567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54567) · [sokol_gfx.h:6320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6320) · [LMX adapter: image.lm2:54567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54567)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_51f83e33ee2361ae).

  <a id="reading-method-capi_51f83e33ee2361ae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sg_mtl_render_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L55693)

  Metal: возвращает преобразованный __bridge MTLRenderCommandEncoder при внутреннем проходе рендеринга (в противном случае — ноль)

  **Форма вызова [`sg_mtl_render_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L55693):**

  ```lm2
  image\gpu\sokol\sg_mtl_render_command_encoder()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30672) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  Источник: [sokol_gfx.h:6565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6565) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597) · [sokol_gfx.h:6566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6566) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_25f96e04dc0d3def).

  <a id="reading-method-capi_25f96e04dc0d3def"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_begin_line_strip`](../../docs/core_catalog/bindings/image.lm2#L56308)

  **Форма вызова [`sgl_begin_line_strip`](../../docs/core_catalog/bindings/image.lm2#L56308):**

  ```lm2
  image\gpu\sokol\sgl_begin_line_strip()
  ```

  **Реализация в заголовке:** [sokol_gl.h:4006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4006) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-909) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fb695e57fb81b6d4).

  <a id="reading-method-capi_fb695e57fb81b6d4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_begin_lines`](../../docs/core_catalog/bindings/image.lm2#L56313)

  **Форма вызова [`sgl_begin_lines`](../../docs/core_catalog/bindings/image.lm2#L56313):**

  ```lm2
  image\gpu\sokol\sgl_begin_lines()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3996) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-908) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_98db00389677cf27).

  <a id="reading-method-capi_98db00389677cf27"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_begin_points`](../../docs/core_catalog/bindings/image.lm2#L56319)

  определить примитивы, каждое начало/конец — это одна команда рисования

  **Форма вызова [`sgl_begin_points`](../../docs/core_catalog/bindings/image.lm2#L56319):**

  ```lm2
  image\gpu\sokol\sgl_begin_points()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3986) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-906) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186) · [sokol_gl.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-907) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_204c33df1aeea532).

  <a id="reading-method-capi_204c33df1aeea532"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_begin_quads`](../../docs/core_catalog/bindings/image.lm2#L56324)

  **Форма вызова [`sgl_begin_quads`](../../docs/core_catalog/bindings/image.lm2#L56324):**

  ```lm2
  image\gpu\sokol\sgl_begin_quads()
  ```

  **Реализация в заголовке:** [sokol_gl.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4036) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-912) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_14de6b79ade390bd).

  <a id="reading-method-capi_14de6b79ade390bd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_begin_triangle_strip`](../../docs/core_catalog/bindings/image.lm2#L56329)

  **Форма вызова [`sgl_begin_triangle_strip`](../../docs/core_catalog/bindings/image.lm2#L56329):**

  ```lm2
  image\gpu\sokol\sgl_begin_triangle_strip()
  ```

  **Реализация в заголовке:** [sokol_gl.h:4026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4026) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-911) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6a7e834834804c21).

  <a id="reading-method-capi_6a7e834834804c21"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_begin_triangles`](../../docs/core_catalog/bindings/image.lm2#L56334)

  **Форма вызова [`sgl_begin_triangles`](../../docs/core_catalog/bindings/image.lm2#L56334):**

  ```lm2
  image\gpu\sokol\sgl_begin_triangles()
  ```

  **Реализация в заголовке:** [sokol_gl.h:4016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4016) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-910) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4677b5059928f731).

  <a id="reading-method-capi_4677b5059928f731"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_context_draw`](../../docs/core_catalog/bindings/image.lm2#L57739)

  **Форма вызова [`sgl_context_draw`](../../docs/core_catalog/bindings/image.lm2#L57739):**

  ```lm2
  image\gpu\sokol\sgl_context_draw(input_ctx)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4526) · [LMX adapter: image.lm2:57735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57735)

  Источник: [sokol_gl.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-852) · [LMX adapter: image.lm2:57735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57735)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_049504034cdcbdf7).

  <a id="reading-method-capi_049504034cdcbdf7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L55475)

  **Форма вызова [`sgl_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L55475):**

  ```lm2
  image\gpu\sokol\sgl_context_draw_layer(input_ctx input_layer_id)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4534) · [LMX adapter: image.lm2:55469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55469)

  Источник: [sokol_gl.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-854) · [LMX adapter: image.lm2:55469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55469) · [sokol_gl.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-854) · [LMX adapter: image.lm2:55469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55469)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6c02092d90a094f4).

  <a id="reading-method-capi_6c02092d90a094f4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_draw`](../../docs/core_catalog/bindings/image.lm2#L56351)

  рисовать записанные команды (вызов внутри прохода рендеринга sokol-gfx)

  **Форма вызова [`sgl_draw`](../../docs/core_catalog/bindings/image.lm2#L56351):**

  ```lm2
  image\gpu\sokol\sgl_draw()
  ```

  **Реализация в заголовке:** [sokol_gl.h:4510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4510) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-850) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186) · [sokol_gl.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-851) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5048fe8a00160d67).

  <a id="reading-method-capi_5048fe8a00160d67"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L54645)

  **Форма вызова [`sgl_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L54645):**

  ```lm2
  image\gpu\sokol\sgl_draw_layer(input_layer_id)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4518) · [LMX adapter: image.lm2:54630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54630)

  Источник: [sokol_gl.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-853) · [LMX adapter: image.lm2:54630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54630) · [sokol_gl.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-853) · [LMX adapter: image.lm2:54630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54630)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1a739532b9e0943e).

  <a id="reading-method-capi_1a739532b9e0943e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_point_size`](../../docs/core_catalog/bindings/image.lm2#L54344)

  **Форма вызова [`sgl_point_size`](../../docs/core_catalog/bindings/image.lm2#L54344):**

  ```lm2
  image\gpu\sokol\sgl_point_size(input_s)
  ```

  <a id="worked-capi_ef167be65ddc6c34"></a>
  **Пример на LMX · `sgl_point_size`**

  Посчитаем вызовы `sgl_point_size` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sokol\sgl_point_size(s)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [sokol_gl.h:4110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4110) · [LMX adapter: image.lm2:54340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54340)

  Источник: [sokol_gl.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-904) · [LMX adapter: image.lm2:54340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54340) · [sokol_gl.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-904) · [LMX adapter: image.lm2:54340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54340)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ef167be65ddc6c34).

  <a id="reading-method-capi_ef167be65ddc6c34"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-drawing-state"></a>
### Параметры команды

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `listener` | Командный буфер и обработчик уведомления о завершении commit. |
| `x`, `y`, `w`, `h`, `width`, `height`, `origin_top_left` | Координаты/размеры прямоугольника и положение начала координат. |

- [`image\gpu\sg_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L54981)

  **Форма вызова [`sg_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L54981):**

  ```lm2
  image\gpu\sokol\sg_apply_scissor_rect(input_x input_y input_width input_height input_origin_top_left)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29585) · [LMX adapter: image.lm2:54972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54972)

  Источник: [sokol_gfx.h:6314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6314) · [LMX adapter: image.lm2:54972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54972)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_86db32f9d39f32da).

  <a id="reading-method-capi_86db32f9d39f32da"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sg_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L54791)

  **Форма вызова [`sg_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L54791):**

  ```lm2
  image\gpu\sokol\sg_apply_scissor_rectf(input_x input_y input_width input_height input_origin_top_left)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29600) · [LMX adapter: image.lm2:54782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54782)

  Источник: [sokol_gfx.h:6315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6315) · [LMX adapter: image.lm2:54782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54782)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a2b04e4f0e06e0de).

  <a id="reading-method-capi_a2b04e4f0e06e0de"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sg_remove_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L57183)

  **Форма вызова [`sg_remove_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L57183):**

  ```lm2
  image\gpu\sokol\sg_remove_commit_listener(input_listener)
  ```

  <a id="worked-capi_31aaf36b0a60203d"></a>
  **Пример на LMX · `sg_remove_commit_listener`**

  Сохраним ответ `sg_remove_commit_listener` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool image\gpu\sokol\sg_remove_commit_listener(listener)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [sokol_gfx.h:30124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30124) · [LMX adapter: image.lm2:57173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57173)

  Источник: [sokol_gfx.h:6294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6294) · [LMX adapter: image.lm2:57173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57173) · [sokol_gfx.h:6294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6294) · [LMX adapter: image.lm2:57173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57173)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_31aaf36b0a60203d).

  <a id="reading-method-capi_31aaf36b0a60203d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L54959)

  **Форма вызова [`sgl_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L54959):**

  ```lm2
  image\gpu\sokol\sgl_scissor_rect(input_x input_y input_w input_h input_origin_top_left)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3924) · [LMX adapter: image.lm2:54950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54950)

  Источник: [sokol_gl.h:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-865) · [LMX adapter: image.lm2:54950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54950)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b35f951c7a46b327).

  <a id="reading-method-capi_b35f951c7a46b327"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image\gpu\sgl_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L54769)

  **Форма вызова [`sgl_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L54769):**

  ```lm2
  image\gpu\sokol\sgl_scissor_rectf(input_x input_y input_w input_h input_origin_top_left)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3943) · [LMX adapter: image.lm2:54760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54760)

  Источник: [sokol_gl.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-866) · [LMX adapter: image.lm2:54760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54760)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_46622a81d022613b).

  <a id="reading-method-capi_46622a81d022613b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
