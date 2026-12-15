# Рисование и dispatch — 2

Рисование и dispatch — библиотека Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L54036) | Окно приложения, ввод, графика и загрузка ресурсов. |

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

  **Реализация в заголовке:** [sokol_gfx.h:28943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28943) · [Адаптер LMX: image.lm2:56095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56095)

  Источник: [sokol_gfx.h:6395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6395) · [Адаптер LMX: image.lm2:56095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56095)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1f290f1c1e6f4239).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6395 (sokol: sg_alloc_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6395) · [Адаптер LMX: image.lm2:56095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56095)

- [`image\gpu\sg_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57401)

  **Форма вызова [`sg_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57401):**

  ```lm2
  image\gpu\sokol\sg_apply_pipeline(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29604) · [Адаптер LMX: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  Источник: [sokol_gfx.h:6316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6316) · [Адаптер LMX: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_087c95bdd70e1fc1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6316 (sokol: sg_apply_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6316) · [Адаптер LMX: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

- [`image\gpu\sg_dealloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57406)

  **Форма вызова [`sg_dealloc_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57406):**

  ```lm2
  image\gpu\sokol\sg_dealloc_pipeline(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29009) · [Адаптер LMX: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  Источник: [sokol_gfx.h:6401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6401) · [Адаптер LMX: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a1a2599832a1157c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6401 (sokol: sg_dealloc_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6401) · [Адаптер LMX: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

- [`image\gpu\sg_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57411)

  **Форма вызова [`sg_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57411):**

  ```lm2
  image\gpu\sokol\sg_destroy_pipeline(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29489) · [Адаптер LMX: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  Источник: [sokol_gfx.h:6307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6307) · [Адаптер LMX: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_626ef9fba6e99613).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6307 (sokol: sg_destroy_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6307) · [Адаптер LMX: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

- [`image\gpu\sg_fail_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57416)

  **Форма вызова [`sg_fail_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57416):**

  ```lm2
  image\gpu\sokol\sg_fail_pipeline(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29267) · [Адаптер LMX: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  Источник: [sokol_gfx.h:6419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6419) · [Адаптер LMX: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2d100f4f909997ac).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6419 (sokol: sg_fail_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6419) · [Адаптер LMX: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

- [`image\gpu\sg_init_pipeline`](../../docs/core_catalog/bindings/image.lm2#L55393)

  **Форма вызова [`sg_init_pipeline`](../../docs/core_catalog/bindings/image.lm2#L55393):**

  ```lm2
  image\gpu\sokol\sg_init_pipeline(input_pip input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29099) · [Адаптер LMX: image.lm2:55387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55387)

  Источник: [sokol_gfx.h:6407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6407) · [Адаптер LMX: image.lm2:55387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55387)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c0710656402da259).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6407 (sokol: sg_init_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6407) · [Адаптер LMX: image.lm2:55387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55387)

- [`image\gpu\sg_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56665)

  **Форма вызова [`sg_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56665):**

  ```lm2
  image\gpu\sokol\sg_make_pipeline(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29395) · [Адаптер LMX: image.lm2:56660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56660)

  Источник: [sokol_gfx.h:6301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6301) · [Адаптер LMX: image.lm2:56660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56660)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b63352b3c89bbde6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6301 (sokol: sg_make_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6301) · [Адаптер LMX: image.lm2:56660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56660)

- [`image\gpu\sg_uninit_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57421)

  **Форма вызова [`sg_uninit_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57421):**

  ```lm2
  image\gpu\sokol\sg_uninit_pipeline(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29187) · [Адаптер LMX: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  Источник: [sokol_gfx.h:6413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6413) · [Адаптер LMX: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9dec7817e6c0bcc3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6413 (sokol: sg_uninit_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6413) · [Адаптер LMX: image.lm2:57397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57397)

- [`image\gpu\sgl_context_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L55487)

  **Форма вызова [`sgl_context_make_pipeline`](../../docs/core_catalog/bindings/image.lm2#L55487):**

  ```lm2
  image\gpu\sokol\sgl_context_make_pipeline(input_ctx input_desc)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3806) · [Адаптер LMX: image.lm2:55480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55480)

  Источник: [sokol_gl.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-858) · [Адаптер LMX: image.lm2:55480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55480)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_25fb5c8f94cf28c3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:858 (sokol: sgl_context_make_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-858) · [Адаптер LMX: image.lm2:55480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55480)

- [`image\gpu\sgl_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57758)

  **Форма вызова [`sgl_destroy_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57758):**

  ```lm2
  image\gpu\sokol\sgl_destroy_pipeline(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3816) · [Адаптер LMX: image.lm2:57754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57754)

  Источник: [sokol_gl.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-859) · [Адаптер LMX: image.lm2:57754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57754) · [sokol_gl.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-859) · [Адаптер LMX: image.lm2:57754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57754)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_38ca8a850fa82d96).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:859 (sokol: sgl_destroy_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-859) · [Адаптер LMX: image.lm2:57754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57754)

- [`image\gpu\sgl_load_default_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56367)

  function stack конвейера

  **Форма вызова [`sgl_load_default_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56367):**

  ```lm2
  image\gpu\sokol\sgl_load_default_pipeline()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3831) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-872) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186) · [sokol_gl.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-873) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_42c7fa91916ee927).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:873 (sokol: sgl_load_default_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-873) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

- [`image\gpu\sgl_load_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57763)

  **Форма вызова [`sgl_load_pipeline`](../../docs/core_catalog/bindings/image.lm2#L57763):**

  ```lm2
  image\gpu\sokol\sgl_load_pipeline(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3821) · [Адаптер LMX: image.lm2:57754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57754)

  Источник: [sokol_gl.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-874) · [Адаптер LMX: image.lm2:57754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57754) · [sokol_gl.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-874) · [Адаптер LMX: image.lm2:57754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57754)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bfa25dc48b097ed2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:874 (sokol: sgl_load_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-874) · [Адаптер LMX: image.lm2:57754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57754)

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

  **Реализация в заголовке:** [sokol_gl.h:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3796) · [Адаптер LMX: image.lm2:56678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56678)

  Источник: [sokol_gl.h:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-856) · [Адаптер LMX: image.lm2:56678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56678) · [sokol_gl.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-857) · [Адаптер LMX: image.lm2:56678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56678)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4e0c25d81ab4eef2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:857 (sokol: sgl_make_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-857) · [Адаптер LMX: image.lm2:56678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56678)

- [`image\gpu\sgl_pop_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56398)

  **Форма вызова [`sgl_pop_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56398):**

  ```lm2
  image\gpu\sokol\sgl_pop_pipeline()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3856) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-876) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8529810bf5c52993).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:876 (sokol: sgl_pop_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-876) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

- [`image\gpu\sgl_push_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56408)

  **Форма вызова [`sgl_push_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56408):**

  ```lm2
  image\gpu\sokol\sgl_push_pipeline()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3841) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-875) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_008136473ccbe664).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:875 (sokol: sgl_push_pipeline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-875) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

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

  **Реализация в заголовке:** [sokol_gfx.h:29798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29798) · [Адаптер LMX: image.lm2:54654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54654)

  Источник: [sokol_gfx.h:6322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6322) · [Адаптер LMX: image.lm2:54654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54654) · [sokol_gfx.h:6322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6322) · [Адаптер LMX: image.lm2:54654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54654)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_56f13cf1957ec1e6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6322 (sokol: sg_dispatch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6322) · [Адаптер LMX: image.lm2:54654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54654)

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

  **Реализация в заголовке:** [sokol_gfx.h:29817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29817) · [Адаптер LMX: image.lm2:55348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55348)

  Источник: [sokol_gfx.h:6323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6323) · [Адаптер LMX: image.lm2:55348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55348) · [sokol_gfx.h:6323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6323) · [Адаптер LMX: image.lm2:55348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55348)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a79e48141c6eb60e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6323 (sokol: sg_dispatch_indirect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6323) · [Адаптер LMX: image.lm2:55348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55348)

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

  **Реализация в заголовке:** [sokol_gfx.h:29772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29772) · [Адаптер LMX: image.lm2:55348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55348)

  Источник: [sokol_gfx.h:6321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6321) · [Адаптер LMX: image.lm2:55348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55348) · [sokol_gfx.h:6321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6321) · [Адаптер LMX: image.lm2:55348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55348)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9224b9376933d079).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6321 (sokol: sg_draw_indirect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6321) · [Адаптер LMX: image.lm2:55348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55348)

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

  **Реализация в заголовке:** [sokol_gfx.h:29742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29742) · [Адаптер LMX: image.lm2:54579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54579)

  Источник: [sokol_gfx.h:6319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6319) · [Адаптер LMX: image.lm2:54579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54579)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_04b22cb3e6c17b60).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6319 (sokol: sg_draw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6319) · [Адаптер LMX: image.lm2:54579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54579)

- [`image\gpu\sg_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L54575)

  **Форма вызова [`sg_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L54575):**

  ```lm2
  image\gpu\sokol\sg_draw_ex(input_base_element input_num_elements input_num_instances input_base_vertex input_base_instance)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29757) · [Адаптер LMX: image.lm2:54567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54567)

  Источник: [sokol_gfx.h:6320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6320) · [Адаптер LMX: image.lm2:54567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54567) · [sokol_gfx.h:6320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6320) · [Адаптер LMX: image.lm2:54567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54567)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_51f83e33ee2361ae).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6320 (sokol: sg_draw_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6320) · [Адаптер LMX: image.lm2:54567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54567)

- [`image\gpu\sg_mtl_render_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L55693)

  Metal: возвращает преобразованный __bridge MTLRenderCommandEncoder при внутреннем проходе рендеринга (в противном случае — ноль)

  **Форма вызова [`sg_mtl_render_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L55693):**

  ```lm2
  image\gpu\sokol\sg_mtl_render_command_encoder()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30672) · [Адаптер LMX: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  Источник: [sokol_gfx.h:6565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6565) · [Адаптер LMX: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597) · [sokol_gfx.h:6566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6566) · [Адаптер LMX: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_25f96e04dc0d3def).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6566 (sokol: sg_mtl_render_command_encoder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6566) · [Адаптер LMX: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

- [`image\gpu\sgl_begin_line_strip`](../../docs/core_catalog/bindings/image.lm2#L56308)

  **Форма вызова [`sgl_begin_line_strip`](../../docs/core_catalog/bindings/image.lm2#L56308):**

  ```lm2
  image\gpu\sokol\sgl_begin_line_strip()
  ```

  **Реализация в заголовке:** [sokol_gl.h:4006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4006) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-909) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fb695e57fb81b6d4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:909 (sokol: sgl_begin_line_strip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-909) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

- [`image\gpu\sgl_begin_lines`](../../docs/core_catalog/bindings/image.lm2#L56313)

  **Форма вызова [`sgl_begin_lines`](../../docs/core_catalog/bindings/image.lm2#L56313):**

  ```lm2
  image\gpu\sokol\sgl_begin_lines()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3996) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-908) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_98db00389677cf27).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:908 (sokol: sgl_begin_lines)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-908) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

- [`image\gpu\sgl_begin_points`](../../docs/core_catalog/bindings/image.lm2#L56319)

  определить примитивы, каждое начало/конец — это одна команда рисования

  **Форма вызова [`sgl_begin_points`](../../docs/core_catalog/bindings/image.lm2#L56319):**

  ```lm2
  image\gpu\sokol\sgl_begin_points()
  ```

  **Реализация в заголовке:** [sokol_gl.h:3986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3986) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-906) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186) · [sokol_gl.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-907) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_204c33df1aeea532).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:907 (sokol: sgl_begin_points)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-907) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

- [`image\gpu\sgl_begin_quads`](../../docs/core_catalog/bindings/image.lm2#L56324)

  **Форма вызова [`sgl_begin_quads`](../../docs/core_catalog/bindings/image.lm2#L56324):**

  ```lm2
  image\gpu\sokol\sgl_begin_quads()
  ```

  **Реализация в заголовке:** [sokol_gl.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4036) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-912) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_14de6b79ade390bd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:912 (sokol: sgl_begin_quads)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-912) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

- [`image\gpu\sgl_begin_triangle_strip`](../../docs/core_catalog/bindings/image.lm2#L56329)

  **Форма вызова [`sgl_begin_triangle_strip`](../../docs/core_catalog/bindings/image.lm2#L56329):**

  ```lm2
  image\gpu\sokol\sgl_begin_triangle_strip()
  ```

  **Реализация в заголовке:** [sokol_gl.h:4026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4026) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-911) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6a7e834834804c21).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:911 (sokol: sgl_begin_triangle_strip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-911) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

- [`image\gpu\sgl_begin_triangles`](../../docs/core_catalog/bindings/image.lm2#L56334)

  **Форма вызова [`sgl_begin_triangles`](../../docs/core_catalog/bindings/image.lm2#L56334):**

  ```lm2
  image\gpu\sokol\sgl_begin_triangles()
  ```

  **Реализация в заголовке:** [sokol_gl.h:4016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4016) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-910) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4677b5059928f731).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:910 (sokol: sgl_begin_triangles)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-910) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

- [`image\gpu\sgl_context_draw`](../../docs/core_catalog/bindings/image.lm2#L57739)

  **Форма вызова [`sgl_context_draw`](../../docs/core_catalog/bindings/image.lm2#L57739):**

  ```lm2
  image\gpu\sokol\sgl_context_draw(input_ctx)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4526) · [Адаптер LMX: image.lm2:57735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57735)

  Источник: [sokol_gl.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-852) · [Адаптер LMX: image.lm2:57735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57735)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_049504034cdcbdf7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:852 (sokol: sgl_context_draw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-852) · [Адаптер LMX: image.lm2:57735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57735)

- [`image\gpu\sgl_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L55475)

  **Форма вызова [`sgl_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L55475):**

  ```lm2
  image\gpu\sokol\sgl_context_draw_layer(input_ctx input_layer_id)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4534) · [Адаптер LMX: image.lm2:55469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55469)

  Источник: [sokol_gl.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-854) · [Адаптер LMX: image.lm2:55469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55469) · [sokol_gl.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-854) · [Адаптер LMX: image.lm2:55469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55469)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6c02092d90a094f4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:854 (sokol: sgl_context_draw_layer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-854) · [Адаптер LMX: image.lm2:55469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55469)

- [`image\gpu\sgl_draw`](../../docs/core_catalog/bindings/image.lm2#L56351)

  рисовать записанные команды (вызов внутри прохода рендеринга sokol-gfx)

  **Форма вызова [`sgl_draw`](../../docs/core_catalog/bindings/image.lm2#L56351):**

  ```lm2
  image\gpu\sokol\sgl_draw()
  ```

  **Реализация в заголовке:** [sokol_gl.h:4510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4510) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gl.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-850) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186) · [sokol_gl.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-851) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5048fe8a00160d67).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:851 (sokol: sgl_draw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-851) · [Адаптер LMX: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

- [`image\gpu\sgl_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L54645)

  **Форма вызова [`sgl_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L54645):**

  ```lm2
  image\gpu\sokol\sgl_draw_layer(input_layer_id)
  ```

  **Реализация в заголовке:** [sokol_gl.h:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4518) · [Адаптер LMX: image.lm2:54630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54630)

  Источник: [sokol_gl.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-853) · [Адаптер LMX: image.lm2:54630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54630) · [sokol_gl.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-853) · [Адаптер LMX: image.lm2:54630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54630)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1a739532b9e0943e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:853 (sokol: sgl_draw_layer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-853) · [Адаптер LMX: image.lm2:54630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54630)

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

  **Реализация в заголовке:** [sokol_gl.h:4110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-4110) · [Адаптер LMX: image.lm2:54340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54340)

  Источник: [sokol_gl.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-904) · [Адаптер LMX: image.lm2:54340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54340) · [sokol_gl.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-904) · [Адаптер LMX: image.lm2:54340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54340)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ef167be65ddc6c34).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:904 (sokol: sgl_point_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-904) · [Адаптер LMX: image.lm2:54340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54340)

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

  **Реализация в заголовке:** [sokol_gfx.h:29585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29585) · [Адаптер LMX: image.lm2:54972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54972)

  Источник: [sokol_gfx.h:6314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6314) · [Адаптер LMX: image.lm2:54972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54972)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_86db32f9d39f32da).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6314 (sokol: sg_apply_scissor_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6314) · [Адаптер LMX: image.lm2:54972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54972)

- [`image\gpu\sg_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L54791)

  **Форма вызова [`sg_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L54791):**

  ```lm2
  image\gpu\sokol\sg_apply_scissor_rectf(input_x input_y input_width input_height input_origin_top_left)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29600) · [Адаптер LMX: image.lm2:54782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54782)

  Источник: [sokol_gfx.h:6315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6315) · [Адаптер LMX: image.lm2:54782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54782)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a2b04e4f0e06e0de).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6315 (sokol: sg_apply_scissor_rectf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6315) · [Адаптер LMX: image.lm2:54782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54782)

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

  **Реализация в заголовке:** [sokol_gfx.h:30124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30124) · [Адаптер LMX: image.lm2:57173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57173)

  Источник: [sokol_gfx.h:6294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6294) · [Адаптер LMX: image.lm2:57173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57173) · [sokol_gfx.h:6294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6294) · [Адаптер LMX: image.lm2:57173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57173)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_31aaf36b0a60203d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6294 (sokol: sg_remove_commit_listener)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6294) · [Адаптер LMX: image.lm2:57173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57173)

- [`image\gpu\sgl_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L54959)

  **Форма вызова [`sgl_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L54959):**

  ```lm2
  image\gpu\sokol\sgl_scissor_rect(input_x input_y input_w input_h input_origin_top_left)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3924) · [Адаптер LMX: image.lm2:54950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54950)

  Источник: [sokol_gl.h:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-865) · [Адаптер LMX: image.lm2:54950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54950)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b35f951c7a46b327).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:865 (sokol: sgl_scissor_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-865) · [Адаптер LMX: image.lm2:54950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54950)

- [`image\gpu\sgl_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L54769)

  **Форма вызова [`sgl_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L54769):**

  ```lm2
  image\gpu\sokol\sgl_scissor_rectf(input_x input_y input_w input_h input_origin_top_left)
  ```

  **Реализация в заголовке:** [sokol_gl.h:3943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-3943) · [Адаптер LMX: image.lm2:54760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54760)

  Источник: [sokol_gl.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-866) · [Адаптер LMX: image.lm2:54760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54760)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_46622a81d022613b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gl.h:866 (sokol: sgl_scissor_rectf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=ru#line-866) · [Адаптер LMX: image.lm2:54760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54760)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
