# Графика и GPU

Графика и GPU — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L54962) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2661) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Устройства, контексты и поверхности — 1](image-gpu--context-01.ru.md) | 300 |
| [Устройства, контексты и поверхности — 2](image-gpu--context-02.ru.md) | 20 |
| [Буферы и передача данных](image-gpu--buffers.ru.md) | 160 |
| [Текстуры, изображения и sampler — 1](image-gpu--textures-01.ru.md) | 300 |
| [Текстуры, изображения и sampler — 2](image-gpu--textures-02.ru.md) | 301 |
| [Текстуры, изображения и sampler — 3](image-gpu--textures-03.ru.md) | 63 |
| [Шейдеры, программы и uniform — 1](image-gpu--shaders-01.ru.md) | 301 |
| [Шейдеры, программы и uniform — 2](image-gpu--shaders-02.ru.md) | 259 |
| [Вершины и атрибуты — 1](image-gpu--vertices-01.ru.md) | 324 |
| [Вершины и атрибуты — 2](image-gpu--vertices-02.ru.md) | 284 |
| [Кадровые буферы и render targets](image-gpu--framebuffers.ru.md) | 157 |
| [Координаты и преобразования](image-gpu--transforms.ru.md) | 150 |
| [Цвет, глубина и raster state — 1](image-gpu--raster-state-01.ru.md) | 283 |
| [Цвет, глубина и raster state — 2](image-gpu--raster-state-02.ru.md) | 62 |
| [Рисование и dispatch — 1](image-gpu--drawing-01.ru.md) | 249 |
| [Рисование и dispatch — 2](image-gpu--drawing-02.ru.md) | 37 |
| [Команды и графические pipeline](image-gpu--commands.ru.md) | 114 |
| [Обработка пикселей и свёртки](image-gpu--image-processing.ru.md) | 113 |
| [Синхронизация GPU](image-gpu--synchronization.ru.md) | 87 |
| [Запросы состояния и результатов](image-gpu--queries.ru.md) | 164 |
| [Диагностика и сведения о реализации](image-gpu--diagnostics.ru.md) | 61 |

## Содержание

- [Загрузка ресурсов](#purpose-loading)
- [Геометрические примитивы](#purpose-geometry)
- [Запись результатов обработки вершин](#purpose-feedback)
- [Вычисление поверхностей и tessellation](#purpose-surfaces)
- [Совместное использование видеоресурсов](#purpose-interop)
- [Выбор объектов и идентификаторы](#purpose-selection)
- [Отладочный текст](#purpose-debug-text)
- [Время и счётчики кадров](#purpose-timing)
- [Параметры приложения](#purpose-arguments)

<a id="purpose-loading"></a>
## Загрузка ресурсов

Загрузка отделяет запрос ресурса от обработки поступивших данных. Настройте загрузчик, отправьте запрос, регулярно продвигайте его работу и сохраняйте принимающий буфер до завершения запроса.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `desc`, `request` | Описание загружаемого ресурса или запроса: источник, получатель и настройки загрузки. |
| `h`, `buffer` | Идентификатор запроса и буфер, предоставляемый загрузчику. Сохраняйте буфер до завершения запроса. |

- [`image\gpu\sfetch_bind_buffer`](../../docs/core_catalog/bindings/image.lm2#L56268)

  привязать buffer данных к запросу (запрос в настоящее время не должен иметь привязки к buffer, должен вызываться из callback ответа

  **Форма вызова [`sfetch_bind_buffer`](../../docs/core_catalog/bindings/image.lm2#L56268):**

  ```lm2
  image\gpu\sokol\sfetch_bind_buffer(input_h input_buffer)
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2748) · [Адаптер LMX: image.lm2:56260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56260)

  Источник: [sokol_fetch.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1105) · [Адаптер LMX: image.lm2:56260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56260) · [sokol_fetch.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1106) · [Адаптер LMX: image.lm2:56260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56260)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_29e32547e7c87923).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_cancel`](../../docs/core_catalog/bindings/image.lm2#L58311)

  отменить запрос, который находится в стадии выполнения (вызовет callback ответа с помощью .cancelled + .finished)

  **Форма вызова [`sfetch_cancel`](../../docs/core_catalog/bindings/image.lm2#L58311):**

  ```lm2
  image\gpu\sokol\sfetch_cancel(input_h)
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2795) · [Адаптер LMX: image.lm2:58306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58306)

  Источник: [sokol_fetch.h:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1109) · [Адаптер LMX: image.lm2:58306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58306) · [sokol_fetch.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1110) · [Адаптер LMX: image.lm2:58306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58306)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1d1d0999cd245bf5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_continue`](../../docs/core_catalog/bindings/image.lm2#L58317)

  продолжить приостановленный запрос

  **Форма вызова [`sfetch_continue`](../../docs/core_catalog/bindings/image.lm2#L58317):**

  ```lm2
  image\gpu\sokol\sfetch_continue(input_h)
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2785) · [Адаптер LMX: image.lm2:58306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58306)

  Источник: [sokol_fetch.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1113) · [Адаптер LMX: image.lm2:58306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58306) · [sokol_fetch.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1114) · [Адаптер LMX: image.lm2:58306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58306)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d57e6fa33b499ea4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_desc`](../../docs/core_catalog/bindings/image.lm2#L56944)

  получить структуру desc, переданную в sfetch_setup()

  **Форма вызова [`sfetch_desc`](../../docs/core_catalog/bindings/image.lm2#L56944):**

  ```lm2
  image\gpu\sokol\sfetch_desc()
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2679) · [Адаптер LMX: image.lm2:56938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56938)

  Источник: [sokol_fetch.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1091) · [Адаптер LMX: image.lm2:56938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56938) · [sokol_fetch.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1092) · [Адаптер LMX: image.lm2:56938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56938)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e030d28b9a93e786).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_dowork`](../../docs/core_catalog/bindings/image.lm2#L57186)

  выполняет покадровую работу, перемещает запросы в thread IO и из них, а также вызывает callback ответов

  **Форма вызова [`sfetch_dowork`](../../docs/core_catalog/bindings/image.lm2#L57186):**

  ```lm2
  image\gpu\sokol\sfetch_dowork()
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2729) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_fetch.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1102) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111) · [sokol_fetch.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1103) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c816a048b9fc50a1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_handle_valid`](../../docs/core_catalog/bindings/image.lm2#L58291)

  вернуть true, если handle действителен *и* запрос активен

  **Форма вызова [`sfetch_handle_valid`](../../docs/core_catalog/bindings/image.lm2#L58291):**

  ```lm2
  image\gpu\sokol\sfetch_handle_valid(input_h)
  ```

  <a id="worked-capi_a423a31cacd78c04"></a>
  **Пример на LMX · `sfetch_handle_valid`**

  Сохраним ответ `sfetch_handle_valid` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sokol\sfetch_handle_valid(h)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [sokol_fetch.h:2693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2693) · [Адаптер LMX: image.lm2:58285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58285)

  Источник: [sokol_fetch.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1100) · [Адаптер LMX: image.lm2:58285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58285) · [sokol_fetch.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1101) · [Адаптер LMX: image.lm2:58285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58285)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a423a31cacd78c04).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_max_path`](../../docs/core_catalog/bindings/image.lm2#L56735)

  вернуть значение значения конфигурации реализации SFETCH_MAX_PATH

  **Форма вызова [`sfetch_max_path`](../../docs/core_catalog/bindings/image.lm2#L56735):**

  ```lm2
  image\gpu\sokol\sfetch_max_path()
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2689) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  Источник: [sokol_fetch.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1095) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687) · [sokol_fetch.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1096) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_cd4725b56a252026).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_max_userdata_bytes`](../../docs/core_catalog/bindings/image.lm2#L56741)

  вернуть максимальный размер пользовательских данных в byte (SFETCH_MAX_USERDATA_UINT64 * sizeof(uint64_t))

  **Форма вызова [`sfetch_max_userdata_bytes`](../../docs/core_catalog/bindings/image.lm2#L56741):**

  ```lm2
  image\gpu\sokol\sfetch_max_userdata_bytes()
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2685) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  Источник: [sokol_fetch.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1093) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687) · [sokol_fetch.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1094) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_335889a590959b85).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_pause`](../../docs/core_catalog/bindings/image.lm2#L58323)

  приостановить запрос (будет вызывать callback ответа каждый frame с .paused)

  **Форма вызова [`sfetch_pause`](../../docs/core_catalog/bindings/image.lm2#L58323):**

  ```lm2
  image\gpu\sokol\sfetch_pause(input_h)
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2775) · [Адаптер LMX: image.lm2:58306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58306)

  Источник: [sokol_fetch.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1111) · [Адаптер LMX: image.lm2:58306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58306) · [sokol_fetch.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1112) · [Адаптер LMX: image.lm2:58306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58306)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_33535e37564a56ae).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_send`](../../docs/core_catalog/bindings/image.lm2#L57480)

  отправить запрос на выборку, получить handle для обратного запроса

  **Форма вызова [`sfetch_send`](../../docs/core_catalog/bindings/image.lm2#L57480):**

  ```lm2
  image\gpu\sokol\sfetch_send(input_request)
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2703) · [Адаптер LMX: image.lm2:57474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57474)

  Источник: [sokol_fetch.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1098) · [Адаптер LMX: image.lm2:57474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57474) · [sokol_fetch.h:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1099) · [Адаптер LMX: image.lm2:57474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57474)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_284b03b8528bb0ac).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_setup`](../../docs/core_catalog/bindings/image.lm2#L57469)

  настройка sokol-fetch (может вызываться в нескольких thread)

  **Форма вызова [`sfetch_setup`](../../docs/core_catalog/bindings/image.lm2#L57469):**

  ```lm2
  image\gpu\sokol\sfetch_setup(input_desc)
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2630) · [Адаптер LMX: image.lm2:57463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57463)

  Источник: [sokol_fetch.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1085) · [Адаптер LMX: image.lm2:57463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57463) · [sokol_fetch.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1086) · [Адаптер LMX: image.lm2:57463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57463)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4d0aa44ade260cb3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_shutdown`](../../docs/core_catalog/bindings/image.lm2#L57192)

  отказаться от context sokol-fetch

  **Форма вызова [`sfetch_shutdown`](../../docs/core_catalog/bindings/image.lm2#L57192):**

  ```lm2
  image\gpu\sokol\sfetch_shutdown()
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2658) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_fetch.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1087) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111) · [sokol_fetch.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1088) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6ac27dcbe143a197).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_unbind_buffer`](../../docs/core_catalog/bindings/image.lm2#L58302)

  очищает «binding buffer» запроса, возвращает pointer предыдущего buffer (может быть 0), должен вызываться из callback ответа

  **Форма вызова [`sfetch_unbind_buffer`](../../docs/core_catalog/bindings/image.lm2#L58302):**

  ```lm2
  image\gpu\sokol\sfetch_unbind_buffer(input_h)
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2760) · [Адаптер LMX: image.lm2:58295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58295)

  Источник: [sokol_fetch.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1107) · [Адаптер LMX: image.lm2:58295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58295) · [sokol_fetch.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1108) · [Адаптер LMX: image.lm2:58295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58295)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a7de266250cd401c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_valid`](../../docs/core_catalog/bindings/image.lm2#L56809)

  вернуть true, если sokol-fetch настроен

  **Форма вызова [`sfetch_valid`](../../docs/core_catalog/bindings/image.lm2#L56809):**

  ```lm2
  image\gpu\sokol\sfetch_valid()
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2674) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  Источник: [sokol_fetch.h:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1089) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755) · [sokol_fetch.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1090) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4d8a6f54865540f1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

<a id="purpose-geometry"></a>
## Геометрические примитивы

Генераторы примитивов заполняют массивы вершин и индексов. Сначала определите необходимые размеры, затем передайте память для выбранной формы: плоскости, куба, сферы, цилиндра или тора.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `state`, `params` | Состояние построителя mesh и параметры создаваемой фигуры. |
| `rings`, `sides`, `slices`, `stacks`, `tiles` | Число сегментов по окружности, вертикали или сетке; определяет детализацию фигуры. |
| `r`, `g`, `b`, `a` | Компоненты цвета геометрии. |
| `m`, `components`, `vertex_size` | Матрица преобразования, набор компонентов вершины и размер одной записи вершины. |

- [`image\gpu\sshape_box_sizes`](../../docs/core_catalog/bindings/image.lm2#L56436)

  **Форма вызова [`sshape_box_sizes`](../../docs/core_catalog/bindings/image.lm2#L56436):**

  ```lm2
  image\gpu\sokol\sshape_box_sizes(input_tiles input_vertex_size)
  ```

  **Реализация в заголовке:** [sokol_shape.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-961) · [Адаптер LMX: image.lm2:56429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56429)

  Источник: [sokol_shape.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-541) · [Адаптер LMX: image.lm2:56429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56429) · [sokol_shape.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-541) · [Адаптер LMX: image.lm2:56429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56429)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b90bcb20ce8f55e8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_box`](../../docs/core_catalog/bindings/image.lm2#L55985)

  **Форма вызова [`sshape_build_box`](../../docs/core_catalog/bindings/image.lm2#L55985):**

  ```lm2
  image\gpu\sokol\sshape_build_box(input_state input_params)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1068) · [Адаптер LMX: image.lm2:55978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55978)

  Источник: [sokol_shape.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-531) · [Адаптер LMX: image.lm2:55978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55978) · [sokol_shape.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-531) · [Адаптер LMX: image.lm2:55978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55978)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bb138bfb06eac307).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_cylinder`](../../docs/core_catalog/bindings/image.lm2#L55997)

  **Форма вызова [`sshape_build_cylinder`](../../docs/core_catalog/bindings/image.lm2#L55997):**

  ```lm2
  image\gpu\sokol\sshape_build_cylinder(input_state input_params)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1297) · [Адаптер LMX: image.lm2:55990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55990)

  Источник: [sokol_shape.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-533) · [Адаптер LMX: image.lm2:55990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55990) · [sokol_shape.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-533) · [Адаптер LMX: image.lm2:55990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55990)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2f3dfa252e28cfa1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_plane`](../../docs/core_catalog/bindings/image.lm2#L56010)

  function построения фигур

  **Форма вызова [`sshape_build_plane`](../../docs/core_catalog/bindings/image.lm2#L56010):**

  ```lm2
  image\gpu\sokol\sshape_build_plane(input_state input_params)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1021) · [Адаптер LMX: image.lm2:56002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56002)

  Источник: [sokol_shape.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-529) · [Адаптер LMX: image.lm2:56002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56002) · [sokol_shape.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-530) · [Адаптер LMX: image.lm2:56002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56002)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_88f769846cb783ff).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_sphere`](../../docs/core_catalog/bindings/image.lm2#L56022)

  **Форма вызова [`sshape_build_sphere`](../../docs/core_catalog/bindings/image.lm2#L56022):**

  ```lm2
  image\gpu\sokol\sshape_build_sphere(input_state input_params)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1182) · [Адаптер LMX: image.lm2:56015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56015)

  Источник: [sokol_shape.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-532) · [Адаптер LMX: image.lm2:56015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56015) · [sokol_shape.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-532) · [Адаптер LMX: image.lm2:56015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56015)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d7ef51bc1e0c4333).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_torus`](../../docs/core_catalog/bindings/image.lm2#L56034)

  **Форма вызова [`sshape_build_torus`](../../docs/core_catalog/bindings/image.lm2#L56034):**

  ```lm2
  image\gpu\sokol\sshape_build_torus(input_state input_params)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1388) · [Адаптер LMX: image.lm2:56027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56027)

  Источник: [sokol_shape.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-534) · [Адаптер LMX: image.lm2:56027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56027) · [sokol_shape.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-534) · [Адаптер LMX: image.lm2:56027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56027)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b5ece30fe812487b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_3b`](../../docs/core_catalog/bindings/image.lm2#L60180)

  **Форма вызова [`sshape_color_3b`](../../docs/core_catalog/bindings/image.lm2#L60180):**

  ```lm2
  image\gpu\sokol\sshape_color_3b(input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_shape.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-925) · [Адаптер LMX: image.lm2:60173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60173)

  Источник: [sokol_shape.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-560) · [Адаптер LMX: image.lm2:60173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60173)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b86514e8d10be983).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_3f`](../../docs/core_catalog/bindings/image.lm2#L55212)

  **Форма вызова [`sshape_color_3f`](../../docs/core_catalog/bindings/image.lm2#L55212):**

  ```lm2
  image\gpu\sokol\sshape_color_3f(input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_shape.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-917) · [Адаптер LMX: image.lm2:55205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55205)

  Источник: [sokol_shape.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-558) · [Адаптер LMX: image.lm2:55205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55205)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2ae104dc3333aff7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_4b`](../../docs/core_catalog/bindings/image.lm2#L60230)

  **Форма вызова [`sshape_color_4b`](../../docs/core_catalog/bindings/image.lm2#L60230):**

  ```lm2
  image\gpu\sokol\sshape_color_4b(input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_shape.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-921) · [Адаптер LMX: image.lm2:60222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60222)

  Источник: [sokol_shape.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-559) · [Адаптер LMX: image.lm2:60222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60222)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_cc5b69f5e5efd334).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_4f`](../../docs/core_catalog/bindings/image.lm2#L55242)

  вспомогательные function для создания упакованного значения цвета из чисел с плавающей запятой или byte

  **Форма вызова [`sshape_color_4f`](../../docs/core_catalog/bindings/image.lm2#L55242):**

  ```lm2
  image\gpu\sokol\sshape_color_4f(input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_shape.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-913) · [Адаптер LMX: image.lm2:55233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55233)

  Источник: [sokol_shape.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-556) · [Адаптер LMX: image.lm2:55233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55233) · [sokol_shape.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-557) · [Адаптер LMX: image.lm2:55233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55233)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e44a5a10b236f44b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L57765)

  **Форма вызова [`sshape_color_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L57765):**

  ```lm2
  image\gpu\sokol\sshape_color_vertex_attr_state(input_state)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1520) · [Адаптер LMX: image.lm2:57760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57760)

  Источник: [sokol_shape.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-554) · [Адаптер LMX: image.lm2:57760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57760)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_20d4510bb5648212).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_cylinder_sizes`](../../docs/core_catalog/bindings/image.lm2#L56468)

  **Форма вызова [`sshape_cylinder_sizes`](../../docs/core_catalog/bindings/image.lm2#L56468):**

  ```lm2
  image\gpu\sokol\sshape_cylinder_sizes(input_slices input_stacks input_vertex_size)
  ```

  **Реализация в заголовке:** [sokol_shape.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-983) · [Адаптер LMX: image.lm2:56460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56460)

  Источник: [sokol_shape.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-543) · [Адаптер LMX: image.lm2:56460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56460) · [sokol_shape.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-543) · [Адаптер LMX: image.lm2:56460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56460)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_57840825797312bf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_element_range`](../../docs/core_catalog/bindings/image.lm2#L57799)

  извлечь структуры desc sokol-gfx и диапазоны примитивов из состояния сборки

  **Форма вызова [`sshape_element_range`](../../docs/core_catalog/bindings/image.lm2#L57799):**

  ```lm2
  image\gpu\sokol\sshape_element_range(input_state)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1472) · [Адаптер LMX: image.lm2:57793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57793)

  Источник: [sokol_shape.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-546) · [Адаптер LMX: image.lm2:57793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57793) · [sokol_shape.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-547) · [Адаптер LMX: image.lm2:57793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57793)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e8fe70b4048cad60).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_index_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L57751)

  **Форма вызова [`sshape_index_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L57751):**

  ```lm2
  image\gpu\sokol\sshape_index_buffer_desc(input_state)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1461) · [Адаптер LMX: image.lm2:57746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57746)

  Источник: [sokol_shape.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-549) · [Адаптер LMX: image.lm2:57746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57746)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_10ddf5641d41d16f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_mat4`](../../docs/core_catalog/bindings/image.lm2#L55068)

  function адаптера для заполнения матричной структуры из универсального float[16] array

  **Форма вызова [`sshape_mat4`](../../docs/core_catalog/bindings/image.lm2#L55068):**

  ```lm2
  image\gpu\sokol\sshape_mat4(input_m)
  ```

  **Реализация в заголовке:** [sokol_shape.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-929) · [Адаптер LMX: image.lm2:55062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55062)

  Источник: [sokol_shape.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-562) · [Адаптер LMX: image.lm2:55062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55062) · [sokol_shape.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-563) · [Адаптер LMX: image.lm2:55062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55062)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_33b57831e88b8c83).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_mat4_transpose`](../../docs/core_catalog/bindings/image.lm2#L55073)

  **Форма вызова [`sshape_mat4_transpose`](../../docs/core_catalog/bindings/image.lm2#L55073):**

  ```lm2
  image\gpu\sokol\sshape_mat4_transpose(input_m)
  ```

  **Реализация в заголовке:** [sokol_shape.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-935) · [Адаптер LMX: image.lm2:55062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55062)

  Источник: [sokol_shape.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-564) · [Адаптер LMX: image.lm2:55062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55062) · [sokol_shape.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-564) · [Адаптер LMX: image.lm2:55062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55062)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_06a982e736453aa7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_normal_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L57770)

  **Форма вызова [`sshape_normal_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L57770):**

  ```lm2
  image\gpu\sokol\sshape_normal_vertex_attr_state(input_state)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1500) · [Адаптер LMX: image.lm2:57760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57760)

  Источник: [sokol_shape.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-552) · [Адаптер LMX: image.lm2:57760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57760)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_407b8db760dc964e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_plane_sizes`](../../docs/core_catalog/bindings/image.lm2#L56443)

  запросить требуемые размеры buffer vertex и index в byte

  **Форма вызова [`sshape_plane_sizes`](../../docs/core_catalog/bindings/image.lm2#L56443):**

  ```lm2
  image\gpu\sokol\sshape_plane_sizes(input_tiles input_vertex_size)
  ```

  **Реализация в заголовке:** [sokol_shape.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-950) · [Адаптер LMX: image.lm2:56429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56429)

  Источник: [sokol_shape.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-539) · [Адаптер LMX: image.lm2:56429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56429) · [sokol_shape.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-540) · [Адаптер LMX: image.lm2:56429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56429)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_54817bff2d3a6f29).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_position_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L57775)

  **Форма вызова [`sshape_position_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L57775):**

  ```lm2
  image\gpu\sokol\sshape_position_vertex_attr_state(input_state)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1492) · [Адаптер LMX: image.lm2:57760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57760)

  Источник: [sokol_shape.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-551) · [Адаптер LMX: image.lm2:57760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57760)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_861820bd17512a5b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_sphere_sizes`](../../docs/core_catalog/bindings/image.lm2#L56475)

  **Форма вызова [`sshape_sphere_sizes`](../../docs/core_catalog/bindings/image.lm2#L56475):**

  ```lm2
  image\gpu\sokol\sshape_sphere_sizes(input_slices input_stacks input_vertex_size)
  ```

  **Реализация в заголовке:** [sokol_shape.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-972) · [Адаптер LMX: image.lm2:56460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56460)

  Источник: [sokol_shape.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-542) · [Адаптер LMX: image.lm2:56460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56460) · [sokol_shape.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-542) · [Адаптер LMX: image.lm2:56460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56460)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e2a9c9a18b8afa52).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_texcoord_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L57780)

  **Форма вызова [`sshape_texcoord_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L57780):**

  ```lm2
  image\gpu\sokol\sshape_texcoord_vertex_attr_state(input_state)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1510) · [Адаптер LMX: image.lm2:57760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57760)

  Источник: [sokol_shape.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-553) · [Адаптер LMX: image.lm2:57760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57760)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_02bef11f0222fa28).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_torus_sizes`](../../docs/core_catalog/bindings/image.lm2#L56456)

  **Форма вызова [`sshape_torus_sizes`](../../docs/core_catalog/bindings/image.lm2#L56456):**

  ```lm2
  image\gpu\sokol\sshape_torus_sizes(input_sides input_rings input_vertex_size)
  ```

  **Реализация в заголовке:** [sokol_shape.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-994) · [Адаптер LMX: image.lm2:56448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56448)

  Источник: [sokol_shape.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-544) · [Адаптер LMX: image.lm2:56448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56448) · [sokol_shape.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-544) · [Адаптер LMX: image.lm2:56448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56448)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5499efa6c64e373b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_vertex_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L57756)

  **Форма вызова [`sshape_vertex_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L57756):**

  ```lm2
  image\gpu\sokol\sshape_vertex_buffer_desc(input_state)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1450) · [Адаптер LMX: image.lm2:57746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57746)

  Источник: [sokol_shape.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-548) · [Адаптер LMX: image.lm2:57746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57746)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a106733f86649417).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_vertex_buffer_layout_state`](../../docs/core_catalog/bindings/image.lm2#L57789)

  **Форма вызова [`sshape_vertex_buffer_layout_state`](../../docs/core_catalog/bindings/image.lm2#L57789):**

  ```lm2
  image\gpu\sokol\sshape_vertex_buffer_layout_state(input_state)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1485) · [Адаптер LMX: image.lm2:57784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57784)

  Источник: [sokol_shape.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-550) · [Адаптер LMX: image.lm2:57784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57784)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_021e4618d078fe8c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_vertex_size`](../../docs/core_catalog/bindings/image.lm2#L57741)

  вычислить размер vertex с учетом необязательных компонентов

  **Форма вызова [`sshape_vertex_size`](../../docs/core_catalog/bindings/image.lm2#L57741):**

  ```lm2
  image\gpu\sokol\sshape_vertex_size(input_components)
  ```

  <a id="worked-capi_a85b158b48f1748e"></a>
  **Пример на LMX · `sshape_vertex_size`**

  Сравним результат `sshape_vertex_size` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := image\gpu\sokol\sshape_vertex_size(components)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [sokol_shape.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-945) · [Адаптер LMX: image.lm2:57734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57734)

  Источник: [sokol_shape.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-536) · [Адаптер LMX: image.lm2:57734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57734) · [sokol_shape.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-537) · [Адаптер LMX: image.lm2:57734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57734)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a85b158b48f1748e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

<a id="purpose-feedback"></a>
## Запись результатов обработки вершин

Transform feedback записывает выходы обработки вершин в буферы. Выберите сохраняемые значения и целевые буферы, задайте границы записи и используйте полученные данные в последующих командах.

<a id="family-feedback-primitive-feedback"></a>
### Буфер описания обработанных примитивов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buffer`, `size`, `n` | Выходной массив feedback и его ёмкость в элементах. Подготовьте его до включения режима feedback. |
| `type` | Состав записи feedback: координаты, цвет и другие возвращаемые компоненты. |

- [`image\gpu\glFeedbackBuffer`](../../docs/core_catalog/bindings/image.lm2#L29026)

  Выбор и обратная связь

  **Форма вызова [`glFeedbackBuffer`](../../docs/core_catalog/bindings/image.lm2#L29026):**

  ```lm2
  image\gpu\sdl\glFeedbackBuffer(input_size input_type input_buffer)
  ```

  <a id="worked-capi_69a1dc77e914d539"></a>
  **Пример на LMX · `glFeedbackBuffer`**

  Посчитаем вызовы `glFeedbackBuffer` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glFeedbackBuffer(size givenType buffer)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1466) · [Адаптер LMX: image.lm2:29015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29015) · [SDL_opengl.h:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1470) · [Адаптер LMX: image.lm2:29015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29015)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69a1dc77e914d539).

  **По теме:** [DevDocs: glFeedbackBuffer](https://devdocs.io/opengl~2.1/glfeedbackbuffer.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFeedbackBufferxOES`](../../docs/core_catalog/bindings/image.lm2#L29041)

  **Форма вызова [`glFeedbackBufferxOES`](../../docs/core_catalog/bindings/image.lm2#L29041):**

  ```lm2
  image\gpu\sdl\glFeedbackBufferxOES(input_n input_type input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:5573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5573) · [Адаптер LMX: image.lm2:29031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29031) · [gl.xml:12126](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d71dd14c166926d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-feedback-capture"></a>
### Управление записью результатов вершин

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `primitiveMode` | Вид записываемых примитивов при BeginTransformFeedback: точки, линии или треугольники. End/Pause/Resume работают с текущей записью без аргументов. |

- [`image\gpu\glBeginTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L5229)

  **Форма вызова [`glBeginTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L5229):**

  ```lm2
  image\gpu\sdl\glBeginTransformFeedback(input_primitiveMode)
  ```

  <a id="worked-capi_794737f03d20cd01"></a>
  **Пример на LMX · `glBeginTransformFeedback`**

  Вызовем `glBeginTransformFeedback` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glBeginTransformFeedback(primitiveMode)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl_glext.h:1508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1508) · [Адаптер LMX: image.lm2:5224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5224) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_794737f03d20cd01).

  **По теме:** [DevDocs: glBeginTransformFeedback](https://devdocs.io/opengl~4/glbegintransformfeedback.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L5234)

  **Форма вызова [`glBeginTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L5234):**

  ```lm2
  image\gpu\sdl\glBeginTransformFeedbackEXT(input_primitiveMode)
  ```

  Источник: [SDL_opengl_glext.h:9022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9022) · [Адаптер LMX: image.lm2:5224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5224) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d728824b544aa206).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L5239)

  **Форма вызова [`glBeginTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L5239):**

  ```lm2
  image\gpu\sdl\glBeginTransformFeedbackNV(input_primitiveMode)
  ```

  Источник: [SDL_opengl_glext.h:11728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11728) · [Адаптер LMX: image.lm2:5224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5224) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bf24e74ec6b96ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L46537)

  **Форма вызова [`glEndTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L46537):**

  ```lm2
  image\gpu\sdl\glEndTransformFeedback()
  ```

  Источник: [SDL_opengl_glext.h:1509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1509) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de1bc631691c9218).

  **По теме:** [DevDocs: glEndTransformFeedback](https://devdocs.io/opengl~4/glbegintransformfeedback.xhtml#glEndTransformFeedback) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L46542)

  **Форма вызова [`glEndTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L46542):**

  ```lm2
  image\gpu\sdl\glEndTransformFeedbackEXT()
  ```

  Источник: [SDL_opengl_glext.h:9023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9023) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b125896be102a816).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L46547)

  **Форма вызова [`glEndTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L46547):**

  ```lm2
  image\gpu\sdl\glEndTransformFeedbackNV()
  ```

  Источник: [SDL_opengl_glext.h:11729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11729) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78540e94b7710381).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPauseTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L46597)

  **Форма вызова [`glPauseTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L46597):**

  ```lm2
  image\gpu\sdl\glPauseTransformFeedback()
  ```

  Источник: [SDL_opengl_glext.h:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2094) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab0c6bf432195381).

  **По теме:** [DevDocs: glPauseTransformFeedback](https://devdocs.io/opengl~4/glpausetransformfeedback.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPauseTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L46602)

  **Форма вызова [`glPauseTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L46602):**

  ```lm2
  image\gpu\sdl\glPauseTransformFeedbackNV()
  ```

  Источник: [SDL_opengl_glext.h:11761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11761) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc78e098182d06ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResumeTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L46637)

  **Форма вызова [`glResumeTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L46637):**

  ```lm2
  image\gpu\sdl\glResumeTransformFeedback()
  ```

  Источник: [SDL_opengl_glext.h:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2095) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9158146a2012d095).

  **По теме:** [DevDocs: glResumeTransformFeedback](https://devdocs.io/opengl~4/glresumetransformfeedback.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResumeTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L46642)

  **Форма вызова [`glResumeTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L46642):**

  ```lm2
  image\gpu\sdl\glResumeTransformFeedbackNV()
  ```

  Источник: [SDL_opengl_glext.h:11762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11762) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_560a204f6b4ecc43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-feedback-outputs"></a>
### Выбор выходов и целевых буферов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `size`, `length` | У Get*Varying size возвращает число элементов переменной, length — длину её имени. У TransformFeedbackBufferRange size задаёт длину подключаемого диапазона в байтах. |
| `program`, `xfb` | Программа с выходами вершинного этапа или объект transform feedback. |
| `varyings`, `name`, `attribs`, `locations`, `location`, `bufstreams`, `count` | Имена либо номера записываемых выходов и их количество. locations/attribs задают выбранные выходы, bufstreams — распределение по потокам. |
| `buffer`, `bufferMode`, `index`, `nbuffers` | Буфер назначения, режим совместного/раздельного хранения и индекс привязки. nbuffers — число описаний буферов. |
| `offset` | Смещение и длина диапазона буфера в байтах. Массивы offsets/sizes задают отдельный диапазон для каждого подключаемого буфера. |
| `bufSize`, `type` | Ёмкость буфера имени, фактическая длина имени и выходной тип запрашиваемой переменной. |

- [`image\gpu\glActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L42586)

  **Форма вызова [`glActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L42586):**

  ```lm2
  image\gpu\sdl\glActiveVaryingNV(input_program input_name)
  ```

  Источник: [SDL_opengl_glext.h:11735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11735) · [Адаптер LMX: image.lm2:42579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42579) · [gl.xml:7252](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7252)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ded9bbce6353872).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L41829)

  **Форма вызова [`glGetActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L41829):**

  ```lm2
  image\gpu\sdl\glGetActiveVaryingNV(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Источник: [SDL_opengl_glext.h:11737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11737) · [Адаптер LMX: image.lm2:41814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41814) · [gl.xml:13154](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4409ef4827000905).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbackVarying`](../../docs/core_catalog/bindings/image.lm2#L41840)

  **Форма вызова [`glGetTransformFeedbackVarying`](../../docs/core_catalog/bindings/image.lm2#L41840):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbackVarying(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Источник: [SDL_opengl_glext.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1513) · [Адаптер LMX: image.lm2:41814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41814) · [gl.xml:15745](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15745)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f61c1f2010ee61e).

  **По теме:** [DevDocs: glGetTransformFeedbackVarying](https://devdocs.io/opengl~4/glgettransformfeedbackvarying.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbackVaryingEXT`](../../docs/core_catalog/bindings/image.lm2#L41851)

  **Форма вызова [`glGetTransformFeedbackVaryingEXT`](../../docs/core_catalog/bindings/image.lm2#L41851):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbackVaryingEXT(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Источник: [SDL_opengl_glext.h:9028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9028) · [Адаптер LMX: image.lm2:41814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41814) · [gl.xml:15756](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15756)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2ae1cd954221c000).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbackVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L42313)

  **Форма вызова [`glGetTransformFeedbackVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L42313):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbackVaryingNV(input_program input_index input_location)
  ```

  Источник: [SDL_opengl_glext.h:11738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11738) · [Адаптер LMX: image.lm2:42305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42305) · [gl.xml:15767](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15767)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_60a39b3dddf81d85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVaryingLocationNV`](../../docs/core_catalog/bindings/image.lm2#L42575)

  **Форма вызова [`glGetVaryingLocationNV`](../../docs/core_catalog/bindings/image.lm2#L42575):**

  ```lm2
  image\gpu\sdl\glGetVaryingLocationNV(input_program input_name)
  ```

  <a id="worked-capi_8c892fc37d2a92d3"></a>
  **Пример на LMX · `glGetVaryingLocationNV`**

  Соберём входные данные для `glGetVaryingLocationNV` в одном описании метода.

  ```lm2
  ReadGlGetVaryingLocationNV:
      image\gpu\sdl\GLuint: program
      const: @image\gpu\sdl\GLchar: name
      return: image\gpu\sdl\GLAPI_GLint_APIENTRY
      run:
          return: image\gpu\sdl\glGetVaryingLocationNV(program name)
  ```

  При вызове `run` получим значение типа `GLAPI_GLint_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:11736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11736) · [Адаптер LMX: image.lm2:42536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42536) · [gl.xml:15957](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15957)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c892fc37d2a92d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L29734)

  **Форма вызова [`glTransformFeedbackAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L29734):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackAttribsNV(input_count input_attribs input_bufferMode)
  ```

  Источник: [SDL_opengl_glext.h:11730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11730) · [Адаптер LMX: image.lm2:29725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29725) · [gl.xml:25688](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25688)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28a94f5e48085a6e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackBufferBase`](../../docs/core_catalog/bindings/image.lm2#L9397)

  **Форма вызова [`glTransformFeedbackBufferBase`](../../docs/core_catalog/bindings/image.lm2#L9397):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackBufferBase(input_xfb input_index input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:3019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3019) · [Адаптер LMX: image.lm2:9390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9390) · [glTransformFeedbackBufferBase.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTransformFeedbackBufferBase.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8bd04977e7a4846).

  **По теме:** [DevDocs: glTransformFeedbackBufferBase](https://devdocs.io/opengl~4/gltransformfeedbackbufferbase.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackBufferRange`](../../docs/core_catalog/bindings/image.lm2#L42136)

  **Форма вызова [`glTransformFeedbackBufferRange`](../../docs/core_catalog/bindings/image.lm2#L42136):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackBufferRange(input_xfb input_index input_buffer input_offset input_size)
  ```

  Источник: [SDL_opengl_glext.h:3020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3020) · [Адаптер LMX: image.lm2:42125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42125) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_72a27dc53e1d78dd).

  **По теме:** [DevDocs: glTransformFeedbackBufferRange](https://devdocs.io/opengl~4/gltransformfeedbackbufferrange.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackStreamAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L29752)

  **Форма вызова [`glTransformFeedbackStreamAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L29752):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackStreamAttribsNV(input_count input_attribs input_nbuffers input_bufstreams input_bufferMode)
  ```

  Источник: [SDL_opengl_glext.h:11739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11739) · [Адаптер LMX: image.lm2:29739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29739) · [gl.xml:25708](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25708)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2fc9d0c135bf840c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackVaryings`](../../docs/core_catalog/bindings/image.lm2#L39851)

  **Форма вызова [`glTransformFeedbackVaryings`](../../docs/core_catalog/bindings/image.lm2#L39851):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackVaryings(input_program input_count input_varyings input_bufferMode)
  ```

  Источник: [SDL_opengl_glext.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1512) · [Адаптер LMX: image.lm2:39840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39840) · [gl.xml:25716](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25716)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6df4732aa48fdfc4).

  **По теме:** [DevDocs: glTransformFeedbackVaryings](https://devdocs.io/opengl~4/gltransformfeedbackvaryings.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackVaryingsEXT`](../../docs/core_catalog/bindings/image.lm2#L39859)

  **Форма вызова [`glTransformFeedbackVaryingsEXT`](../../docs/core_catalog/bindings/image.lm2#L39859):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackVaryingsEXT(input_program input_count input_varyings input_bufferMode)
  ```

  Источник: [SDL_opengl_glext.h:9027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9027) · [Адаптер LMX: image.lm2:39840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39840) · [gl.xml:25724](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25724)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ebbf81d0149b5dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackVaryingsNV`](../../docs/core_catalog/bindings/image.lm2#L40207)

  **Форма вызова [`glTransformFeedbackVaryingsNV`](../../docs/core_catalog/bindings/image.lm2#L40207):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackVaryingsNV(input_program input_count input_locations input_bufferMode)
  ```

  Источник: [SDL_opengl_glext.h:11734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11734) · [Адаптер LMX: image.lm2:40196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40196) · [gl.xml:25732](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25732)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73666372c3842a65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-feedback-reuse"></a>
### Рисование записанных результатов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id` | Объект transform feedback с ранее записанными вершинами. |
| `mode`, `stream`, `instancecount` | Вид примитива, выбранный поток и число экземпляров рисования. |

- [`image\gpu\glDrawTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L22708)

  **Форма вызова [`glDrawTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L22708):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedback(input_mode input_id)
  ```

  <a id="worked-capi_1040d0cb0e0793c5"></a>
  **Пример на LMX · `glDrawTransformFeedback`**

  Посчитаем вызовы `glDrawTransformFeedback` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glDrawTransformFeedback(mode id)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2096) · [Адаптер LMX: image.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22699) · [glDrawTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1040d0cb0e0793c5).

  **По теме:** [DevDocs: glDrawTransformFeedback](https://devdocs.io/opengl~4/gldrawtransformfeedback.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L22729)

  **Форма вызова [`glDrawTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L22729):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackEXT(input_mode input_id)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1402) · [Адаптер LMX: image.lm2:22720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22720) · [glDrawTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8db91860aed816ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackInstanced`](../../docs/core_catalog/bindings/image.lm2#L23431)

  **Форма вызова [`glDrawTransformFeedbackInstanced`](../../docs/core_catalog/bindings/image.lm2#L23431):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackInstanced(input_mode input_id input_instancecount)
  ```

  Источник: [SDL_opengl_glext.h:2458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2458) · [Адаптер LMX: image.lm2:23420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23420) · [glDrawTransformFeedbackInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48e218ba4f593c3e).

  **По теме:** [DevDocs: glDrawTransformFeedbackInstanced](https://devdocs.io/opengl~4/gldrawtransformfeedbackinstanced.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L23446)

  **Форма вызова [`glDrawTransformFeedbackInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L23446):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackInstancedEXT(input_mode input_id input_instancecount)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1403) · [Адаптер LMX: image.lm2:23435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23435) · [glDrawTransformFeedbackInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f9fb5efd40009dbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L22716)

  **Форма вызова [`glDrawTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L22716):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackNV(input_mode input_id)
  ```

  Источник: [SDL_opengl_glext.h:11763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11763) · [Адаптер LMX: image.lm2:22699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22699) · [glDrawTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78b84074e5a3917c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackStream`](../../docs/core_catalog/bindings/image.lm2#L23769)

  **Форма вызова [`glDrawTransformFeedbackStream`](../../docs/core_catalog/bindings/image.lm2#L23769):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackStream(input_mode input_id input_stream)
  ```

  Источник: [SDL_opengl_glext.h:2097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2097) · [Адаптер LMX: image.lm2:23758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23758) · [glDrawTransformFeedbackStream.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackStream.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_496f55aea08673c0).

  **По теме:** [DevDocs: glDrawTransformFeedbackStream](https://devdocs.io/opengl~4/gldrawtransformfeedbackstream.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackStreamInstanced`](../../docs/core_catalog/bindings/image.lm2#L23958)

  **Форма вызова [`glDrawTransformFeedbackStreamInstanced`](../../docs/core_catalog/bindings/image.lm2#L23958):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackStreamInstanced(input_mode input_id input_stream input_instancecount)
  ```

  Источник: [SDL_opengl_glext.h:2459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2459) · [Адаптер LMX: image.lm2:23945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23945) · [glDrawTransformFeedbackStreamInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackStreamInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be00e1f6d12d45b3).

  **По теме:** [DevDocs: glDrawTransformFeedbackStreamInstanced](https://devdocs.io/opengl~4/gldrawtransformfeedbackstreaminstanced.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-feedback-objects"></a>
### Объекты transform feedback и их состояние

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `ids`, `xfb`, `n` | Объект transform feedback либо массив объектов и его длина. Создание заполняет массив идентификаторов, удаление читает его. |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `pname`, `param` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `index` | Индекс запрашиваемой привязки буфера. |

- [`image\gpu\glBindTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L22820)

  **Форма вызова [`glBindTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L22820):**

  ```lm2
  image\gpu\sdl\glBindTransformFeedback(input_target input_id)
  ```

  Источник: [SDL_opengl_glext.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2090) · [Адаптер LMX: image.lm2:22792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22792) · [glBindTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7dbe54fa29b426b).

  **По теме:** [DevDocs: glBindTransformFeedback](https://devdocs.io/opengl~4/glbindtransformfeedback.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L22826)

  **Форма вызова [`glBindTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L22826):**

  ```lm2
  image\gpu\sdl\glBindTransformFeedbackNV(input_target input_id)
  ```

  Источник: [SDL_opengl_glext.h:11757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11757) · [Адаптер LMX: image.lm2:22792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22792) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c69a9d6d12a5c4f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L29401)

  **Форма вызова [`glCreateTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L29401):**

  ```lm2
  image\gpu\sdl\glCreateTransformFeedbacks(input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:3018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3018) · [Адаптер LMX: image.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29394) · [glCreateTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateTransformFeedbacks.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_276c5977203af395).

  **По теме:** [DevDocs: glCreateTransformFeedbacks](https://devdocs.io/opengl~4/glcreatetransformfeedbacks.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L29875)

  **Форма вызова [`glDeleteTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L29875):**

  ```lm2
  image\gpu\sdl\glDeleteTransformFeedbacks(input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2091) · [Адаптер LMX: image.lm2:29850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29850) · [glDeleteTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteTransformFeedbacks.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_658ce86beb49197d).

  **По теме:** [DevDocs: glDeleteTransformFeedbacks](https://devdocs.io/opengl~4/gldeletetransformfeedbacks.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L29881)

  **Форма вызова [`glDeleteTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L29881):**

  ```lm2
  image\gpu\sdl\glDeleteTransformFeedbacksNV(input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:11758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11758) · [Адаптер LMX: image.lm2:29850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29850) · [glDeleteTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteTransformFeedbacks.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3e6a929f9c00245).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L29425)

  **Форма вызова [`glGenTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L29425):**

  ```lm2
  image\gpu\sdl\glGenTransformFeedbacks(input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2092) · [Адаптер LMX: image.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29394) · [glGenTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenTransformFeedbacks.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91b1b1531e7d923f).

  **По теме:** [DevDocs: glGenTransformFeedbacks](https://devdocs.io/opengl~4/glgentransformfeedbacks.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L29431)

  **Форма вызова [`glGenTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L29431):**

  ```lm2
  image\gpu\sdl\glGenTransformFeedbacksNV(input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:11759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11759) · [Адаптер LMX: image.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29394) · [glGenTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenTransformFeedbacks.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cedb857cb3dce773).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbacki64_v`](../../docs/core_catalog/bindings/image.lm2#L33670)

  **Форма вызова [`glGetTransformFeedbacki64_v`](../../docs/core_catalog/bindings/image.lm2#L33670):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbacki64_v(input_xfb input_pname input_index input_param)
  ```

  Источник: [SDL_opengl_glext.h:3023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3023) · [Адаптер LMX: image.lm2:33656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33656) · [glGetTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_530dccaa29b4296a).

  **По теме:** [DevDocs: glGetTransformFeedbacki64_v](https://devdocs.io/opengl~4/glgettransformfeedback.xhtml#glGetTransformFeedbacki64_v) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbacki_v`](../../docs/core_catalog/bindings/image.lm2#L33651)

  **Форма вызова [`glGetTransformFeedbacki_v`](../../docs/core_catalog/bindings/image.lm2#L33651):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbacki_v(input_xfb input_pname input_index input_param)
  ```

  Источник: [SDL_opengl_glext.h:3022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3022) · [Адаптер LMX: image.lm2:33637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33637) · [glGetTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ececf2be88d287cd).

  **По теме:** [DevDocs: glGetTransformFeedbacki_v](https://devdocs.io/opengl~4/glgettransformfeedback.xhtml#glGetTransformFeedbacki_v) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbackiv`](../../docs/core_catalog/bindings/image.lm2#L34695)

  **Форма вызова [`glGetTransformFeedbackiv`](../../docs/core_catalog/bindings/image.lm2#L34695):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbackiv(input_xfb input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3021) · [Адаптер LMX: image.lm2:34683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34683) · [glGetTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c98c7b2e70a026ad).

  **По теме:** [DevDocs: glGetTransformFeedbackiv](https://devdocs.io/opengl~4/glgettransformfeedback.xhtml#glGetTransformFeedbackiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L8422)

  **Форма вызова [`glIsTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L8422):**

  ```lm2
  image\gpu\sdl\glIsTransformFeedback(input_id)
  ```

  <a id="worked-capi_804a145b1a094811"></a>
  **Пример на LMX · `glIsTransformFeedback`**

  Соберём входные данные для `glIsTransformFeedback` в одном описании метода.

  ```lm2
  ReadGlIsTransformFeedback:
      image\gpu\sdl\GLuint: id
      return: image\gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image\gpu\sdl\glIsTransformFeedback(id)
  ```

  При вызове `run` получим значение типа `GLAPI_GLboolean_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2093) · [Адаптер LMX: image.lm2:8397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8397) · [glIsTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_804a145b1a094811).

  **По теме:** [DevDocs: glIsTransformFeedback](https://devdocs.io/opengl~4/glistransformfeedback.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L8427)

  **Форма вызова [`glIsTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L8427):**

  ```lm2
  image\gpu\sdl\glIsTransformFeedbackNV(input_id)
  ```

  Источник: [SDL_opengl_glext.h:11760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11760) · [Адаптер LMX: image.lm2:8397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8397) · [glIsTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_07788fe4cab6ebe6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-surfaces"></a>
## Вычисление поверхностей и tessellation

Эти операции задают параметрические поверхности и параметры их разбиения. Контрольные точки описывают форму, а выбранный режим определяет получение примитивов для рисования.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ustride`, `vstride`, `packed` | В Map1/Map2 шаги задаются в элементах массива. У MapControlPointsNV ustride/vstride измеряются в байтах, packed выбирает плотное размещение контрольных точек. |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `points`, `coords`, `values` | Контрольные точки параметрической кривой/поверхности либо значения параметров patch. |
| `u`, `v`, `u1`, `u2`, `v1`, `v2`, `w1`, `w2` | Параметрические координаты и границы области по каждой оси. |
| `stride`, `wstride`, `order`, `uorder`, `vorder`, `worder` | Шаг между контрольными точками в элементах массива и число точек по соответствующей оси. |
| `i`, `j`, `i1`, `i2`, `j1`, `j2`, `un`, `vn`, `n`, `factor` | Индексы/границы сетки и её разбиение. factor задаёт коэффициент tessellation. |
| `mode`, `type`, `equation`, `mask`, `index`, `pname`, `param`, `params`, `value` | Режим вычисления, выбранный параметр поверхности/patch и его значение. equation задаёт коэффициенты плоскости отсечения; packed — упакованное значение. |

- [`image\gpu\glDeformSGIX`](../../docs/core_catalog/bindings/image.lm2#L3873)

  **Форма вызова [`glDeformSGIX`](../../docs/core_catalog/bindings/image.lm2#L3873):**

  ```lm2
  image\gpu\sdl\glDeformSGIX(input_mask)
  ```

  Источник: [SDL_opengl_glext.h:12830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12830) · [Адаптер LMX: image.lm2:3863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3863) · [gl.xml:10669](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10669)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e03489b20be1a62f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeformationMap3dSGIX`](../../docs/core_catalog/bindings/image.lm2#L13176)

  **Форма вызова [`glDeformationMap3dSGIX`](../../docs/core_catalog/bindings/image.lm2#L13176):**

  ```lm2
  image\gpu\sdl\glDeformationMap3dSGIX(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_w1 input_w2 input_wstride input_worder input_points)
  ```

  Источник: [SDL_opengl_glext.h:12828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12828) · [Адаптер LMX: image.lm2:13151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13151) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a116dde71c8b8b43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeformationMap3fSGIX`](../../docs/core_catalog/bindings/image.lm2#L18454)

  **Форма вызова [`glDeformationMap3fSGIX`](../../docs/core_catalog/bindings/image.lm2#L18454):**

  ```lm2
  image\gpu\sdl\glDeformationMap3fSGIX(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_w1 input_w2 input_wstride input_worder input_points)
  ```

  Источник: [SDL_opengl_glext.h:12829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12829) · [Адаптер LMX: image.lm2:18429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18429) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_74e0b11ade6363e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1d`](../../docs/core_catalog/bindings/image.lm2#L4533)

  **Форма вызова [`glEvalCoord1d`](../../docs/core_catalog/bindings/image.lm2#L4533):**

  ```lm2
  image\gpu\sdl\glEvalCoord1d(input_u)
  ```

  Источник: [SDL_opengl.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1424) · [Адаптер LMX: image.lm2:4527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4527) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a64f8ac7be1306ed).

  **По теме:** [DevDocs: glEvalCoord1d](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord1d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L47440)

  **Форма вызова [`glEvalCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L47440):**

  ```lm2
  image\gpu\sdl\glEvalCoord1dv(input_u)
  ```

  Источник: [SDL_opengl.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1427) · [Адаптер LMX: image.lm2:47434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47434) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3c4fc845653dd07).

  **По теме:** [DevDocs: glEvalCoord1dv](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord1dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1f`](../../docs/core_catalog/bindings/image.lm2#L6559)

  **Форма вызова [`glEvalCoord1f`](../../docs/core_catalog/bindings/image.lm2#L6559):**

  ```lm2
  image\gpu\sdl\glEvalCoord1f(input_u)
  ```

  Источник: [SDL_opengl.h:1425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1425) · [Адаптер LMX: image.lm2:6553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6553) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ccb486a08f72e1d9).

  **По теме:** [DevDocs: glEvalCoord1f](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord1f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L47893)

  **Форма вызова [`glEvalCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L47893):**

  ```lm2
  image\gpu\sdl\glEvalCoord1fv(input_u)
  ```

  Источник: [SDL_opengl.h:1428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1428) · [Адаптер LMX: image.lm2:47887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47887) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b8cf0521d5d4cda6).

  **По теме:** [DevDocs: glEvalCoord1fv](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord1fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L5881)

  **Форма вызова [`glEvalCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L5881):**

  ```lm2
  image\gpu\sdl\glEvalCoord1xOES(input_u)
  ```

  Источник: [SDL_opengl_glext.h:5569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5569) · [Адаптер LMX: image.lm2:5876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5876) · [gl.xml:11952](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11952)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de821ce8e34c66d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L47636)

  **Форма вызова [`glEvalCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L47636):**

  ```lm2
  image\gpu\sdl\glEvalCoord1xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5570) · [Адаптер LMX: image.lm2:47631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47631) · [gl.xml:11956](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11956)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f1e13d368ee1a55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2d`](../../docs/core_catalog/bindings/image.lm2#L4545)

  **Форма вызова [`glEvalCoord2d`](../../docs/core_catalog/bindings/image.lm2#L4545):**

  ```lm2
  image\gpu\sdl\glEvalCoord2d(input_u input_v)
  ```

  Источник: [SDL_opengl.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1430) · [Адаптер LMX: image.lm2:4537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4537) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95aeb6079ae64946).

  **По теме:** [DevDocs: glEvalCoord2d](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord2d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L47446)

  **Форма вызова [`glEvalCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L47446):**

  ```lm2
  image\gpu\sdl\glEvalCoord2dv(input_u)
  ```

  Источник: [SDL_opengl.h:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1433) · [Адаптер LMX: image.lm2:47434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47434) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_68ed0921cbb5ca37).

  **По теме:** [DevDocs: glEvalCoord2dv](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord2dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2f`](../../docs/core_catalog/bindings/image.lm2#L6571)

  **Форма вызова [`glEvalCoord2f`](../../docs/core_catalog/bindings/image.lm2#L6571):**

  ```lm2
  image\gpu\sdl\glEvalCoord2f(input_u input_v)
  ```

  Источник: [SDL_opengl.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1431) · [Адаптер LMX: image.lm2:6563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6563) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39e511e01d3a8f1b).

  **По теме:** [DevDocs: glEvalCoord2f](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord2f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L47899)

  **Форма вызова [`glEvalCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L47899):**

  ```lm2
  image\gpu\sdl\glEvalCoord2fv(input_u)
  ```

  Источник: [SDL_opengl.h:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1434) · [Адаптер LMX: image.lm2:47887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47887) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_afc0df96cf6af7b1).

  **По теме:** [DevDocs: glEvalCoord2fv](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord2fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L5891)

  **Форма вызова [`glEvalCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L5891):**

  ```lm2
  image\gpu\sdl\glEvalCoord2xOES(input_u input_v)
  ```

  Источник: [SDL_opengl_glext.h:5571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5571) · [Адаптер LMX: image.lm2:5885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5885) · [gl.xml:11982](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11982)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_921d1ce6127790d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47641)

  **Форма вызова [`glEvalCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47641):**

  ```lm2
  image\gpu\sdl\glEvalCoord2xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5572) · [Адаптер LMX: image.lm2:47631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47631) · [gl.xml:11987](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11987)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3389d434f8c5978).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalMapsNV`](../../docs/core_catalog/bindings/image.lm2#L5422)

  **Форма вызова [`glEvalMapsNV`](../../docs/core_catalog/bindings/image.lm2#L5422):**

  ```lm2
  image\gpu\sdl\glEvalMapsNV(input_target input_mode)
  ```

  Источник: [SDL_opengl_glext.h:10233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10233) · [Адаптер LMX: image.lm2:5416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5416) · [gl.xml:11991](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11991)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6ea2dda121efc4d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalMesh1`](../../docs/core_catalog/bindings/image.lm2#L19404)

  **Форма вызова [`glEvalMesh1`](../../docs/core_catalog/bindings/image.lm2#L19404):**

  ```lm2
  image\gpu\sdl\glEvalMesh1(input_mode input_i1 input_i2)
  ```

  Источник: [SDL_opengl.h:1448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1448) · [Адаптер LMX: image.lm2:19395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19395) · [glEvalMesh.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalMesh.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb00eb7ca95eff01).

  **По теме:** [DevDocs: glEvalMesh1](https://devdocs.io/opengl~2.1/glevalmesh1.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalMesh2`](../../docs/core_catalog/bindings/image.lm2#L19517)

  **Форма вызова [`glEvalMesh2`](../../docs/core_catalog/bindings/image.lm2#L19517):**

  ```lm2
  image\gpu\sdl\glEvalMesh2(input_mode input_i1 input_i2 input_j1 input_j2)
  ```

  Источник: [SDL_opengl.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1450) · [Адаптер LMX: image.lm2:19506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19506) · [glEvalMesh.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalMesh.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1dd2024079a2d94).

  **По теме:** [DevDocs: glEvalMesh2](https://devdocs.io/opengl~2.1/glevalmesh.xml#glEvalMesh2) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalPoint1`](../../docs/core_catalog/bindings/image.lm2#L7091)

  **Форма вызова [`glEvalPoint1`](../../docs/core_catalog/bindings/image.lm2#L7091):**

  ```lm2
  image\gpu\sdl\glEvalPoint1(input_i)
  ```

  Источник: [SDL_opengl.h:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1444) · [Адаптер LMX: image.lm2:7081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7081) · [glEvalPoint.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalPoint.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a3df4d89ab5d012).

  **По теме:** [DevDocs: glEvalPoint1](https://devdocs.io/opengl~2.1/glevalpoint.xml#glEvalPoint1) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalPoint2`](../../docs/core_catalog/bindings/image.lm2#L7101)

  **Форма вызова [`glEvalPoint2`](../../docs/core_catalog/bindings/image.lm2#L7101):**

  ```lm2
  image\gpu\sdl\glEvalPoint2(input_i input_j)
  ```

  Источник: [SDL_opengl.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1446) · [Адаптер LMX: image.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7095) · [glEvalPoint.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalPoint.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8ef124f9ea7a474).

  **По теме:** [DevDocs: glEvalPoint2](https://devdocs.io/opengl~2.1/glevalpoint2.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvaluateDepthValuesARB`](../../docs/core_catalog/bindings/image.lm2#L46557)

  **Форма вызова [`glEvaluateDepthValuesARB`](../../docs/core_catalog/bindings/image.lm2#L46557):**

  ```lm2
  image\gpu\sdl\glEvaluateDepthValuesARB()
  ```

  <a id="worked-capi_36934106ae02bb12"></a>
  **Пример на LMX · `glEvaluateDepthValuesARB`**

  Посчитаем вызовы `glEvaluateDepthValuesARB` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glEvaluateDepthValuesARB()
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:4302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4302) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36934106ae02bb12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadIdentityDeformationMapSGIX`](../../docs/core_catalog/bindings/image.lm2#L3878)

  **Форма вызова [`glLoadIdentityDeformationMapSGIX`](../../docs/core_catalog/bindings/image.lm2#L3878):**

  ```lm2
  image\gpu\sdl\glLoadIdentityDeformationMapSGIX(input_mask)
  ```

  Источник: [SDL_opengl_glext.h:12831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12831) · [Адаптер LMX: image.lm2:3863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3863) · [gl.xml:17344](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17344)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7772f3cdd009442).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap1d`](../../docs/core_catalog/bindings/image.lm2#L13240)

  оценщики

  **Форма вызова [`glMap1d`](../../docs/core_catalog/bindings/image.lm2#L13240):**

  ```lm2
  image\gpu\sdl\glMap1d(input_target input_u1 input_u2 input_stride input_order input_points)
  ```

  Источник: [SDL_opengl.h:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1400) · [Адаптер LMX: image.lm2:13219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13219) · [SDL_opengl.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1404) · [Адаптер LMX: image.lm2:13219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13219)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fd658bc35d39cf6).

  **По теме:** [DevDocs: glMap1d](https://devdocs.io/opengl~2.1/glmap1.xml#glMap1d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap1f`](../../docs/core_catalog/bindings/image.lm2#L18517)

  **Форма вызова [`glMap1f`](../../docs/core_catalog/bindings/image.lm2#L18517):**

  ```lm2
  image\gpu\sdl\glMap1f(input_target input_u1 input_u2 input_stride input_order input_points)
  ```

  Источник: [SDL_opengl.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1407) · [Адаптер LMX: image.lm2:18497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18497) · [glMap1.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMap1.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3f66c8dfdfb521e).

  **По теме:** [DevDocs: glMap1f](https://devdocs.io/opengl~2.1/glmap1.xml#glMap1f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap1xOES`](../../docs/core_catalog/bindings/image.lm2#L18049)

  **Форма вызова [`glMap1xOES`](../../docs/core_catalog/bindings/image.lm2#L18049):**

  ```lm2
  image\gpu\sdl\glMap1xOES(input_target input_u1 input_u2 input_stride input_order input_points)
  ```

  Источник: [SDL_opengl_glext.h:5585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5585) · [Адаптер LMX: image.lm2:18036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18036) · [gl.xml:17487](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17487)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43acdef80ecfc02b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap2d`](../../docs/core_catalog/bindings/image.lm2#L13214)

  **Форма вызова [`glMap2d`](../../docs/core_catalog/bindings/image.lm2#L13214):**

  ```lm2
  image\gpu\sdl\glMap2d(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Источник: [SDL_opengl.h:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1411) · [Адаптер LMX: image.lm2:13181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13181) · [glMap2.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMap2.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1177683a7d49e711).

  **По теме:** [DevDocs: glMap2d](https://devdocs.io/opengl~2.1/glmap2.xml#glMap2d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap2f`](../../docs/core_catalog/bindings/image.lm2#L18492)

  **Форма вызова [`glMap2f`](../../docs/core_catalog/bindings/image.lm2#L18492):**

  ```lm2
  image\gpu\sdl\glMap2f(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Источник: [SDL_opengl.h:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1415) · [Адаптер LMX: image.lm2:18459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18459) · [glMap2.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMap2.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84ea7c16661f6cd1).

  **По теме:** [DevDocs: glMap2f](https://devdocs.io/opengl~2.1/glmap2.xml#glMap2f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap2xOES`](../../docs/core_catalog/bindings/image.lm2#L18073)

  **Форма вызова [`glMap2xOES`](../../docs/core_catalog/bindings/image.lm2#L18073):**

  ```lm2
  image\gpu\sdl\glMap2xOES(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Источник: [SDL_opengl_glext.h:5586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5586) · [Адаптер LMX: image.lm2:18054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18054) · [gl.xml:17524](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17524)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48d593ee93588f17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid1d`](../../docs/core_catalog/bindings/image.lm2#L26800)

  **Форма вызова [`glMapGrid1d`](../../docs/core_catalog/bindings/image.lm2#L26800):**

  ```lm2
  image\gpu\sdl\glMapGrid1d(input_un input_u1 input_u2)
  ```

  Источник: [SDL_opengl.h:1436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1436) · [Адаптер LMX: image.lm2:26792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26792) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c52c6ea0b3023c5).

  **По теме:** [DevDocs: glMapGrid1d](https://devdocs.io/opengl~2.1/glmapgrid.xml#glMapGrid1d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid1f`](../../docs/core_catalog/bindings/image.lm2#L27168)

  **Форма вызова [`glMapGrid1f`](../../docs/core_catalog/bindings/image.lm2#L27168):**

  ```lm2
  image\gpu\sdl\glMapGrid1f(input_un input_u1 input_u2)
  ```

  Источник: [SDL_opengl.h:1437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1437) · [Адаптер LMX: image.lm2:27160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27160) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_370815cd738862fb).

  **По теме:** [DevDocs: glMapGrid1f](https://devdocs.io/opengl~2.1/glmapgrid.xml#glMapGrid1f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid1xOES`](../../docs/core_catalog/bindings/image.lm2#L27103)

  **Форма вызова [`glMapGrid1xOES`](../../docs/core_catalog/bindings/image.lm2#L27103):**

  ```lm2
  image\gpu\sdl\glMapGrid1xOES(input_n input_u1 input_u2)
  ```

  Источник: [SDL_opengl_glext.h:5587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5587) · [Адаптер LMX: image.lm2:27095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27095) · [gl.xml:17596](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17596)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c05a79ab1bd0d505).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid2d`](../../docs/core_catalog/bindings/image.lm2#L26847)

  **Форма вызова [`glMapGrid2d`](../../docs/core_catalog/bindings/image.lm2#L26847):**

  ```lm2
  image\gpu\sdl\glMapGrid2d(input_un input_u1 input_u2 input_vn input_v1 input_v2)
  ```

  Источник: [SDL_opengl.h:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1439) · [Адаптер LMX: image.lm2:26834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26834) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_806237beadb61246).

  **По теме:** [DevDocs: glMapGrid2d](https://devdocs.io/opengl~2.1/glmapgrid.xml#glMapGrid2d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid2f`](../../docs/core_catalog/bindings/image.lm2#L27232)

  **Форма вызова [`glMapGrid2f`](../../docs/core_catalog/bindings/image.lm2#L27232):**

  ```lm2
  image\gpu\sdl\glMapGrid2f(input_un input_u1 input_u2 input_vn input_v1 input_v2)
  ```

  Источник: [SDL_opengl.h:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1441) · [Адаптер LMX: image.lm2:27219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27219) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edaf50311ce7efb5).

  **По теме:** [DevDocs: glMapGrid2f](https://devdocs.io/opengl~2.1/glmapgrid.xml#glMapGrid2f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid2xOES`](../../docs/core_catalog/bindings/image.lm2#L27118)

  **Форма вызова [`glMapGrid2xOES`](../../docs/core_catalog/bindings/image.lm2#L27118):**

  ```lm2
  image\gpu\sdl\glMapGrid2xOES(input_n input_u1 input_u2 input_v1 input_v2)
  ```

  Источник: [SDL_opengl_glext.h:5588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5588) · [Адаптер LMX: image.lm2:27108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27108) · [gl.xml:17622](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b9d98255d71a9b4e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17516)

  **Форма вызова [`glMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17516):**

  ```lm2
  image\gpu\sdl\glMapParameterfvNV(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10227) · [Адаптер LMX: image.lm2:17479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17479)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0214383baa1986c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L17687)

  **Форма вызова [`glMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L17687):**

  ```lm2
  image\gpu\sdl\glMapParameterivNV(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10226) · [Адаптер LMX: image.lm2:17650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17650)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9263cf610b970f4a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPatchParameterfv`](../../docs/core_catalog/bindings/image.lm2#L25820)

  **Форма вызова [`glPatchParameterfv`](../../docs/core_catalog/bindings/image.lm2#L25820):**

  ```lm2
  image\gpu\sdl\glPatchParameterfv(input_pname input_values)
  ```

  Источник: [SDL_opengl_glext.h:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2089) · [Адаптер LMX: image.lm2:25811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25811) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_597336087d6d6c52).

  **По теме:** [DevDocs: glPatchParameterfv](https://devdocs.io/opengl~4/glpatchparameter.xhtml#glPatchParameterfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPatchParameteri`](../../docs/core_catalog/bindings/image.lm2#L18713)

  **Форма вызова [`glPatchParameteri`](../../docs/core_catalog/bindings/image.lm2#L18713):**

  ```lm2
  image\gpu\sdl\glPatchParameteri(input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:2088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2088) · [Адаптер LMX: image.lm2:18699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18699) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7c9e1cb7fbd5ef8).

  **По теме:** [DevDocs: glPatchParameteri](https://devdocs.io/opengl~4/glpatchparameter.xhtml#glPatchParameteri) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPatchParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L18725)

  **Форма вызова [`glPatchParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L18725):**

  ```lm2
  image\gpu\sdl\glPatchParameteriEXT(input_pname input_value)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2096) · [Адаптер LMX: image.lm2:18717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18717) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_309c7cae4d7f8ae6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPatchParameteriOES`](../../docs/core_catalog/bindings/image.lm2#L18732)

  **Форма вызова [`glPatchParameteriOES`](../../docs/core_catalog/bindings/image.lm2#L18732):**

  ```lm2
  image\gpu\sdl\glPatchParameteriOES(input_pname input_value)
  ```

  Источник: [SDL_opengles2_gl2ext.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-569) · [Адаптер LMX: image.lm2:18717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18717) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ed481da0a19364b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReferencePlaneSGIX`](../../docs/core_catalog/bindings/image.lm2#L47398)

  **Форма вызова [`glReferencePlaneSGIX`](../../docs/core_catalog/bindings/image.lm2#L47398):**

  ```lm2
  image\gpu\sdl\glReferencePlaneSGIX(input_equation)
  ```

  Источник: [SDL_opengl_glext.h:12841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12841) · [Адаптер LMX: image.lm2:47393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47393) · [gl.xml:22492](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22492)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e4855ab9fd2d412f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTessellationFactorAMD`](../../docs/core_catalog/bindings/image.lm2#L6090)

  **Форма вызова [`glTessellationFactorAMD`](../../docs/core_catalog/bindings/image.lm2#L6090):**

  ```lm2
  image\gpu\sdl\glTessellationFactorAMD(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:6104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6104) · [Адаптер LMX: image.lm2:6080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6080) · [gl.xml:23837](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23837)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f5969220804cdade).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTessellationModeAMD`](../../docs/core_catalog/bindings/image.lm2#L5052)

  **Форма вызова [`glTessellationModeAMD`](../../docs/core_catalog/bindings/image.lm2#L5052):**

  ```lm2
  image\gpu\sdl\glTessellationModeAMD(input_mode)
  ```

  Источник: [SDL_opengl_glext.h:6105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6105) · [Адаптер LMX: image.lm2:5001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5001) · [gl.xml:23841](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23841)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1985da7e11d5948).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L23238)

  **Форма вызова [`glMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L23238):**

  ```lm2
  image\gpu\sdl\glMapControlPointsNV(input_target input_index input_type input_ustride input_vstride input_uorder input_vorder input_packed input_points)
  ```

  Источник: [SDL_opengl_glext.h:10225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10225) · [Адаптер LMX: image.lm2:23218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23218) · [gl.xml:17570](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17570)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de052b7a76ee7a29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPNTrianglesfATI`](../../docs/core_catalog/bindings/image.lm2#L18110)

  **Форма вызова [`glPNTrianglesfATI`](../../docs/core_catalog/bindings/image.lm2#L18110):**

  ```lm2
  image\gpu\sdl\glPNTrianglesfATI(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:6559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6559) · [Адаптер LMX: image.lm2:18091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18091) · [gl.xml:19987](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19987)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ebe22bd0f8bdb6ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPNTrianglesiATI`](../../docs/core_catalog/bindings/image.lm2#L18618)

  **Форма вызова [`glPNTrianglesiATI`](../../docs/core_catalog/bindings/image.lm2#L18618):**

  ```lm2
  image\gpu\sdl\glPNTrianglesiATI(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:6558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6558) · [Адаптер LMX: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18587) · [gl.xml:19992](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19992)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d58bdb092a57b11e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-interop"></a>
## Совместное использование видеоресурсов

Совместное использование ресурсов связывает графический объект с памятью или изображением другой подсистемы. Владение, формат и синхронизация сохраняются на границе такого обмена.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `type`, `target0`, `target1`, `target2`, `target3`, `fill0`, `fill1`, `fill2`, `fill3`, `key0`, `key1` | type выбирает целый кадр либо пару полей. target0…target3 задаёт вид texture/renderbuffer; fill содержит цветовое изображение, key — изображение ключевого канала. |
| `minPresentTime`, `beginPresentTimeId`, `presentDurationId` | Самое раннее время показа в наносекундах и query для фактического начала показа/числа показов кадра. |
| `vdpDevice`, `device`, `getProcAddress` | Нативное видеоустройство и функция получения его точек входа. |
| `vdpSurface`, `surface`, `surfaces`, `numSurface`, `numSurfaces`, `access` | Видеоповерхности, их количество и разрешённый доступ при совместном использовании с GPU. |
| `target`, `texture`, `textureNames`, `numTextureNames` | Вид текстуры и идентификаторы текстур, соответствующих видеоповерхности. |
| `video_slot`, `video_capture_slot`, `stream` | Слот вывода/захвата и номер потока данных в этом слоте. |
| `capture_time`, `sequence_num` | Минимальное время показа, query для начала/длительности показа и выходные время/номер захваченного кадра. |
| `pname`, `params`, `values`, `count`, `length`, `offset`, `frame_region`, `isFrameStructure` | Выбранное свойство видеопотока, массив значений и его длина; offset задаёт положение данных, frame_region — область кадра, isFrameStructure — структуру видеокадра. |

- [`image\gpu\GDKResumeGPU`](../../docs/core_catalog/bindings/image.lm2#L46995)

  Вызовите этот метод, чтобы возобновить работу GPU на Xbox при получении события SDL_EVENT_WILL_ENTER_FOREGROUND.

  **Форма вызова [`SDL_GDKResumeGPU`](../../docs/core_catalog/bindings/image.lm2#L46995):**

  ```lm2
  image\gpu\sdl\GDKResumeGPU(input_device)
  ```

  <a id="worked-capi_f92ead9a2b6be6b9"></a>
  **Пример на LMX · `SDL_GDKResumeGPU`**

  Посчитаем вызовы `GDKResumeGPU` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\GDKResumeGPU(device)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При возобновлении эту function необходимо вызывать перед вызовом любых других function SDL_GPU.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddEventWatch

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-68) · [SDL_gpu_d3d12.c:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2Fd3d12%2FSDL_gpu_d3d12.c&lang=ru#line-9695)

  Источник: [SDL_gpu.h:4615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4615) · [Адаптер LMX: image.lm2:46984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46984) · [SDL_gpu.h:4628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4628) · [Адаптер LMX: image.lm2:46984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46984)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f92ead9a2b6be6b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GDKResumeGPU](https://wiki.libsdl.org/SDL3/SDL_GDKResumeGPU) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9371)

  **Форма вызова [`glBeginVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9371):**

  ```lm2
  image\gpu\sdl\glBeginVideoCaptureNV(input_video_capture_slot)
  ```

  Источник: [SDL_opengl_glext.h:12214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12214) · [Адаптер LMX: image.lm2:9366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9366) · [gl.xml:7509](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7509)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f630fc290c656502).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVideoCaptureStreamBufferNV`](../../docs/core_catalog/bindings/image.lm2#L41010)

  **Форма вызова [`glBindVideoCaptureStreamBufferNV`](../../docs/core_catalog/bindings/image.lm2#L41010):**

  ```lm2
  image\gpu\sdl\glBindVideoCaptureStreamBufferNV(input_video_capture_slot input_stream input_frame_region input_offset)
  ```

  Источник: [SDL_opengl_glext.h:12215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12215) · [Адаптер LMX: image.lm2:41000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41000) · [gl.xml:7842](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7842)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e2d0006b8f44a15c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVideoCaptureStreamTextureNV`](../../docs/core_catalog/bindings/image.lm2#L40927)

  **Форма вызова [`glBindVideoCaptureStreamTextureNV`](../../docs/core_catalog/bindings/image.lm2#L40927):**

  ```lm2
  image\gpu\sdl\glBindVideoCaptureStreamTextureNV(input_video_capture_slot input_stream input_frame_region input_target input_texture)
  ```

  Источник: [SDL_opengl_glext.h:12216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12216) · [Адаптер LMX: image.lm2:40916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40916) · [gl.xml:7849](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7849)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_08f6fccffaf40760).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9376)

  **Форма вызова [`glEndVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9376):**

  ```lm2
  image\gpu\sdl\glEndVideoCaptureNV(input_video_capture_slot)
  ```

  Источник: [SDL_opengl_glext.h:12217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12217) · [Адаптер LMX: image.lm2:9366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9366) · [gl.xml:11928](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11928)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d28b86564184737).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoCaptureStreamdvNV`](../../docs/core_catalog/bindings/image.lm2#L41075)

  **Форма вызова [`glGetVideoCaptureStreamdvNV`](../../docs/core_catalog/bindings/image.lm2#L41075):**

  ```lm2
  image\gpu\sdl\glGetVideoCaptureStreamdvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12221) · [Адаптер LMX: image.lm2:41065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41065) · [gl.xml:16167](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16167)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26a16c5c81dbe7da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoCaptureStreamfvNV`](../../docs/core_catalog/bindings/image.lm2#L41090)

  **Форма вызова [`glGetVideoCaptureStreamfvNV`](../../docs/core_catalog/bindings/image.lm2#L41090):**

  ```lm2
  image\gpu\sdl\glGetVideoCaptureStreamfvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12220) · [Адаптер LMX: image.lm2:41080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41080) · [gl.xml:16174](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16c47323120a714f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoCaptureStreamivNV`](../../docs/core_catalog/bindings/image.lm2#L41175)

  **Форма вызова [`glGetVideoCaptureStreamivNV`](../../docs/core_catalog/bindings/image.lm2#L41175):**

  ```lm2
  image\gpu\sdl\glGetVideoCaptureStreamivNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12219) · [Адаптер LMX: image.lm2:41165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41165) · [gl.xml:16181](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16181)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d103706ab2e3a7d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoCaptureivNV`](../../docs/core_catalog/bindings/image.lm2#L34666)

  **Форма вызова [`glGetVideoCaptureivNV`](../../docs/core_catalog/bindings/image.lm2#L34666):**

  ```lm2
  image\gpu\sdl\glGetVideoCaptureivNV(input_video_capture_slot input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12218) · [Адаптер LMX: image.lm2:34657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34657) · [gl.xml:16188](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16188)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_596952fed3b4c88c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLGPUInterlockNVX`](../../docs/core_catalog/bindings/image.lm2#L46587)

  **Форма вызова [`glLGPUInterlockNVX`](../../docs/core_catalog/bindings/image.lm2#L46587):**

  ```lm2
  image\gpu\sdl\glLGPUInterlockNVX()
  ```

  Источник: [SDL_opengl_glext.h:9832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9832) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f31bac6a537eefe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPresentFrameDualFillNV`](../../docs/core_catalog/bindings/image.lm2#L40728)

  **Форма вызова [`glPresentFrameDualFillNV`](../../docs/core_catalog/bindings/image.lm2#L40728):**

  ```lm2
  image\gpu\sdl\glPresentFrameDualFillNV(input_video_slot input_minPresentTime input_beginPresentTimeId input_presentDurationId input_type input_target0 input_fill0 input_target1 input_fill1 input_target2 input_fill2 input_target3 input_fill3)
  ```

  Источник: [SDL_opengl_glext.h:11163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11163) · [Адаптер LMX: image.lm2:40701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40701) · [gl.xml:20549](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20549)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1bf3eade1cbe7d42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPresentFrameKeyedNV`](../../docs/core_catalog/bindings/image.lm2#L40754)

  **Форма вызова [`glPresentFrameKeyedNV`](../../docs/core_catalog/bindings/image.lm2#L40754):**

  ```lm2
  image\gpu\sdl\glPresentFrameKeyedNV(input_video_slot input_minPresentTime input_beginPresentTimeId input_presentDurationId input_type input_target0 input_fill0 input_key0 input_target1 input_fill1 input_key1)
  ```

  Источник: [SDL_opengl_glext.h:11162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11162) · [Адаптер LMX: image.lm2:40733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40733) · [gl.xml:20565](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20565)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_adbbbea1a8f31ee1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUFiniNV`](../../docs/core_catalog/bindings/image.lm2#L46672)

  **Форма вызова [`glVDPAUFiniNV`](../../docs/core_catalog/bindings/image.lm2#L46672):**

  ```lm2
  image\gpu\sdl\glVDPAUFiniNV()
  ```

  Источник: [SDL_opengl_glext.h:11793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11793) · [Адаптер LMX: image.lm2:46482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de8c53f7ce456197).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUGetSurfaceivNV`](../../docs/core_catalog/bindings/image.lm2#L43558)

  **Форма вызова [`glVDPAUGetSurfaceivNV`](../../docs/core_catalog/bindings/image.lm2#L43558):**

  ```lm2
  image\gpu\sdl\glVDPAUGetSurfaceivNV(input_surface input_pname input_count input_length input_values)
  ```

  Источник: [SDL_opengl_glext.h:11798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11798) · [Адаптер LMX: image.lm2:43545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43545) · [gl.xml:26690](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26690)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f224222a19f86a19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUInitNV`](../../docs/core_catalog/bindings/image.lm2#L10630)

  **Форма вызова [`glVDPAUInitNV`](../../docs/core_catalog/bindings/image.lm2#L10630):**

  ```lm2
  image\gpu\sdl\glVDPAUInitNV(input_vdpDevice input_getProcAddress)
  ```

  Источник: [SDL_opengl_glext.h:11792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11792) · [Адаптер LMX: image.lm2:10624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10624) · [gl.xml:26698](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26698)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a618296e64415b1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUIsSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9492)

  **Форма вызова [`glVDPAUIsSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9492):**

  ```lm2
  image\gpu\sdl\glVDPAUIsSurfaceNV(input_surface)
  ```

  Источник: [SDL_opengl_glext.h:11796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11796) · [Адаптер LMX: image.lm2:9487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9487) · [gl.xml:26703](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26703)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a77e07970cf4a2de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUMapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L30237)

  **Форма вызова [`glVDPAUMapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L30237):**

  ```lm2
  image\gpu\sdl\glVDPAUMapSurfacesNV(input_numSurfaces input_surfaces)
  ```

  Источник: [SDL_opengl_glext.h:11800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11800) · [Адаптер LMX: image.lm2:30230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30230) · [gl.xml:26707](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26707)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23f0a3f9162d6b80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAURegisterOutputSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L43697)

  **Форма вызова [`glVDPAURegisterOutputSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L43697):**

  ```lm2
  image\gpu\sdl\glVDPAURegisterOutputSurfaceNV(input_vdpSurface input_target input_numTextureNames input_textureNames)
  ```

  Источник: [SDL_opengl_glext.h:11795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11795) · [Адаптер LMX: image.lm2:43686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43686) · [gl.xml:26712](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26712)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_921974159bcf9c02).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAURegisterVideoSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L43705)

  **Форма вызова [`glVDPAURegisterVideoSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L43705):**

  ```lm2
  image\gpu\sdl\glVDPAURegisterVideoSurfaceNV(input_vdpSurface input_target input_numTextureNames input_textureNames)
  ```

  Источник: [SDL_opengl_glext.h:11794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11794) · [Адаптер LMX: image.lm2:43686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43686) · [gl.xml:26719](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26719)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ed1b24081ef312b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAURegisterVideoSurfaceWithPictureStructureNV`](../../docs/core_catalog/bindings/image.lm2#L43724)

  **Форма вызова [`glVDPAURegisterVideoSurfaceWithPictureStructureNV`](../../docs/core_catalog/bindings/image.lm2#L43724):**

  ```lm2
  image\gpu\sdl\glVDPAURegisterVideoSurfaceWithPictureStructureNV(input_vdpSurface input_target input_numTextureNames input_textureNames input_isFrameStructure)
  ```

  Источник: [SDL_opengl_glext.h:11809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11809) · [Адаптер LMX: image.lm2:43710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43710) · [gl.xml:26726](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26726)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5756ee2dc0440ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUSurfaceAccessNV`](../../docs/core_catalog/bindings/image.lm2#L43540)

  **Форма вызова [`glVDPAUSurfaceAccessNV`](../../docs/core_catalog/bindings/image.lm2#L43540):**

  ```lm2
  image\gpu\sdl\glVDPAUSurfaceAccessNV(input_surface input_access)
  ```

  Источник: [SDL_opengl_glext.h:11799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11799) · [Адаптер LMX: image.lm2:43533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43533) · [gl.xml:26734](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26734)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_10297b55f3d7489d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUUnmapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L30226)

  **Форма вызова [`glVDPAUUnmapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L30226):**

  ```lm2
  image\gpu\sdl\glVDPAUUnmapSurfacesNV(input_numSurface input_surfaces)
  ```

  Источник: [SDL_opengl_glext.h:11801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11801) · [Адаптер LMX: image.lm2:30219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30219) · [gl.xml:26739](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26739)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1658335ed553f7b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUUnregisterSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9501)

  **Форма вызова [`glVDPAUUnregisterSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9501):**

  ```lm2
  image\gpu\sdl\glVDPAUUnregisterSurfaceNV(input_surface)
  ```

  Источник: [SDL_opengl_glext.h:11797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11797) · [Адаптер LMX: image.lm2:9496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9496) · [gl.xml:26744](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26744)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd942aff28090087).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L42472)

  **Форма вызова [`glVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L42472):**

  ```lm2
  image\gpu\sdl\glVideoCaptureNV(input_video_capture_slot input_sequence_num input_capture_time)
  ```

  Источник: [SDL_opengl_glext.h:12222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12222) · [Адаптер LMX: image.lm2:42463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42463) · [gl.xml:29123](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29123)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_62a8993278f72345).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVideoCaptureStreamParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L41255)

  **Форма вызова [`glVideoCaptureStreamParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L41255):**

  ```lm2
  image\gpu\sdl\glVideoCaptureStreamParameterdvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12225) · [Адаптер LMX: image.lm2:41245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41245) · [gl.xml:29129](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29129)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c47d1d30736bad3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVideoCaptureStreamParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L41284)

  **Форма вызова [`glVideoCaptureStreamParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L41284):**

  ```lm2
  image\gpu\sdl\glVideoCaptureStreamParameterfvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12224) · [Адаптер LMX: image.lm2:41274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41274) · [gl.xml:29136](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29136)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1aee80803b91f7cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVideoCaptureStreamParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L41299)

  **Форма вызова [`glVideoCaptureStreamParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L41299):**

  ```lm2
  image\gpu\sdl\glVideoCaptureStreamParameterivNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12223) · [Адаптер LMX: image.lm2:41289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41289) · [gl.xml:29143](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29143)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab6b9f0e29dfacba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-selection"></a>
## Выбор объектов и идентификаторы

Операции выбора связывают нарисованные объекты с числовыми именами. Имена и результат выбора позволяют определить, какие объекты попали в интересующую область.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buffer`, `size` | Выходной selection-буфер и его ёмкость в элементах. |
| `name`, `names`, `identifier`, `num`, `range` | Имя выбираемого объекта или диапазон создаваемых имён. |
| `mode`, `token`, `datatype`, `storagetype`, `components` | Режим selection/render либо описание генерируемого символа: тип данных, вид хранения и число компонентов. |

- [`image\gpu\glDeleteNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L24828)

  **Форма вызова [`glDeleteNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L24828):**

  ```lm2
  image\gpu\sdl\glDeleteNamesAMD(input_identifier input_num input_names)
  ```

  Источник: [SDL_opengl_glext.h:5934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5934) · [Адаптер LMX: image.lm2:24819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24819) · [gl.xml:10780](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10780)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dfe57c8e8cdacd75).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L24620)

  **Форма вызова [`glGenNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L24620):**

  ```lm2
  image\gpu\sdl\glGenNamesAMD(input_identifier input_num input_names)
  ```

  Источник: [SDL_opengl_glext.h:5933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5933) · [Адаптер LMX: image.lm2:24611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24611) · [gl.xml:12870](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12870)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8314ba36fd3884be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenSymbolsEXT`](../../docs/core_catalog/bindings/image.lm2#L13658)

  **Форма вызова [`glGenSymbolsEXT`](../../docs/core_catalog/bindings/image.lm2#L13658):**

  ```lm2
  image\gpu\sdl\glGenSymbolsEXT(input_datatype input_storagetype input_range input_components)
  ```

  Источник: [SDL_opengl_glext.h:9297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9297) · [Адаптер LMX: image.lm2:13649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13649) · [gl.xml:12963](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12963)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_259285efcd54df8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInitNames`](../../docs/core_catalog/bindings/image.lm2#L46700)

  **Форма вызова [`glInitNames`](../../docs/core_catalog/bindings/image.lm2#L46700):**

  ```lm2
  image\gpu\sdl\glInitNames()
  ```

  Источник: [SDL_opengl.h:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1476) · [Адаптер LMX: image.lm2:46675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46675)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a36e2730e8c747b1).

  **По теме:** [DevDocs: glInitNames](https://devdocs.io/opengl~2.1/glinitnames.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadName`](../../docs/core_catalog/bindings/image.lm2#L8760)

  **Форма вызова [`glLoadName`](../../docs/core_catalog/bindings/image.lm2#L8760):**

  ```lm2
  image\gpu\sdl\glLoadName(input_name)
  ```

  Источник: [SDL_opengl.h:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1478) · [Адаптер LMX: image.lm2:8755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8755) · [glLoadName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadName.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0386971c6f83ca3e).

  **По теме:** [DevDocs: glLoadName](https://devdocs.io/opengl~2.1/glloadname.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPassThrough`](../../docs/core_catalog/bindings/image.lm2#L6538)

  **Форма вызова [`glPassThrough`](../../docs/core_catalog/bindings/image.lm2#L6538):**

  ```lm2
  image\gpu\sdl\glPassThrough(input_token)
  ```

  Источник: [SDL_opengl.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1472) · [Адаптер LMX: image.lm2:6532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6532) · [glPassThrough.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPassThrough.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53cf5e0798c18dcf).

  **По теме:** [DevDocs: glPassThrough](https://devdocs.io/opengl~2.1/glpassthrough.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPassThroughxOES`](../../docs/core_catalog/bindings/image.lm2#L5872)

  **Форма вызова [`glPassThroughxOES`](../../docs/core_catalog/bindings/image.lm2#L5872):**

  ```lm2
  image\gpu\sdl\glPassThroughxOES(input_token)
  ```

  Источник: [SDL_opengl_glext.h:5598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5598) · [Адаптер LMX: image.lm2:5867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5867) · [gl.xml:20008](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20008)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87fc61a731f458a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPopName`](../../docs/core_catalog/bindings/image.lm2#L46726)

  **Форма вызова [`glPopName`](../../docs/core_catalog/bindings/image.lm2#L46726):**

  ```lm2
  image\gpu\sdl\glPopName()
  ```

  Источник: [SDL_opengl.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1482) · [Адаптер LMX: image.lm2:46675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46675)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_85f990fdf8dfbbf7).

  **По теме:** [DevDocs: glPopName](https://devdocs.io/opengl~2.1/glpopname.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPushName`](../../docs/core_catalog/bindings/image.lm2#L8765)

  **Форма вызова [`glPushName`](../../docs/core_catalog/bindings/image.lm2#L8765):**

  ```lm2
  image\gpu\sdl\glPushName(input_name)
  ```

  Источник: [SDL_opengl.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1480) · [Адаптер LMX: image.lm2:8755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8755) · [glPushName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPushName.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_885dea56f973d072).

  **По теме:** [DevDocs: glPushName](https://devdocs.io/opengl~2.1/glpushname.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderMode`](../../docs/core_catalog/bindings/image.lm2#L4997)

  **Форма вызова [`glRenderMode`](../../docs/core_catalog/bindings/image.lm2#L4997):**

  ```lm2
  image\gpu\sdl\glRenderMode(input_mode)
  ```

  <a id="worked-capi_ff9de020440cf6a6"></a>
  **Пример на LMX · `glRenderMode`**

  Соберём входные данные для `glRenderMode` в одном описании метода.

  ```lm2
  ReadGlRenderMode:
      image\gpu\sdl\GLenum: mode
      return: image\gpu\sdl\GLAPI_GLint_GLAPIENTRY
      run:
          return: image\gpu\sdl\glRenderMode(mode)
  ```

  При вызове `run` получим значение типа `GLAPI_GLint_GLAPIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-866) · [Адаптер LMX: image.lm2:4991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4991) · [glRenderMode.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRenderMode.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff9de020440cf6a6).

  **По теме:** [DevDocs: glRenderMode](https://devdocs.io/opengl~2.1/glrendermode.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSelectBuffer`](../../docs/core_catalog/bindings/image.lm2#L29622)

  **Форма вызова [`glSelectBuffer`](../../docs/core_catalog/bindings/image.lm2#L29622):**

  ```lm2
  image\gpu\sdl\glSelectBuffer(input_size input_buffer)
  ```

  Источник: [SDL_opengl.h:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1474) · [Адаптер LMX: image.lm2:29615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29615) · [glSelectBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSelectBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1fa51d37b8bdc57).

  **По теме:** [DevDocs: glSelectBuffer](https://devdocs.io/opengl~2.1/glselectbuffer.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-debug-text"></a>
## Отладочный текст

Отладочный текст строится из символов выбранного шрифта и отправляется на рисование вместе с остальными командами. Можно отдельно задать цвет, положение курсора и размер текстового холста.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `desc`, `font_index`, `layer_id` | Контекст рисования текста, его настройки, номер шрифта и слой вывода. |
| `str`, `len`, `fmt`, `args`, `varargs`, `c` | Строка и её длина, формат с аргументами либо отдельный символ. |
| `x`, `y`, `dx`, `dy`, `w`, `h` | Положение текста, смещение курсора и размеры текстового холста. |
| `r`, `g`, `b`, `a`, `rgba` | Цвет текста отдельными компонентами или упакованным RGBA. |

- [`image\gpu\sdtx_canvas`](../../docs/core_catalog/bindings/image.lm2#L55290)

  установить новый размер виртуального холста в пикселях экрана

  **Форма вызова [`sdtx_canvas`](../../docs/core_catalog/bindings/image.lm2#L55290):**

  ```lm2
  image\gpu\sokol\sdtx_canvas(input_w input_h)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4522) · [Адаптер LMX: image.lm2:55284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55284)

  Источник: [sokol_debugtext.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-727) · [Адаптер LMX: image.lm2:55284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55284) · [sokol_debugtext.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-728) · [Адаптер LMX: image.lm2:55284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55284)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1b243b73f44475aa).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color1i`](../../docs/core_catalog/bindings/image.lm2#L60110)

  **Форма вызова [`sdtx_color1i`](../../docs/core_catalog/bindings/image.lm2#L60110):**

  ```lm2
  image\gpu\sokol\sdtx_color1i(input_rgba)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4649) · [Адаптер LMX: image.lm2:60106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60106)

  Источник: [sokol_debugtext.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-748) · [Адаптер LMX: image.lm2:60106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60106)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5ad1044ab21486a2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color3b`](../../docs/core_catalog/bindings/image.lm2#L60191)

  установить текущий цвет текста

  **Форма вызова [`sdtx_color3b`](../../docs/core_catalog/bindings/image.lm2#L60191):**

  ```lm2
  image\gpu\sokol\sdtx_color3b(input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4617) · [Адаптер LMX: image.lm2:60184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60184)

  Источник: [sokol_debugtext.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-743) · [Адаптер LMX: image.lm2:60184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60184) · [sokol_debugtext.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-744) · [Адаптер LMX: image.lm2:60184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60184)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6bec9442227d3dbe).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color3f`](../../docs/core_catalog/bindings/image.lm2#L55222)

  **Форма вызова [`sdtx_color3f`](../../docs/core_catalog/bindings/image.lm2#L55222):**

  ```lm2
  image\gpu\sokol\sdtx_color3f(input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4625) · [Адаптер LMX: image.lm2:55216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55216)

  Источник: [sokol_debugtext.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-745) · [Адаптер LMX: image.lm2:55216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55216)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0a9c2a9e3046e7b7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color4b`](../../docs/core_catalog/bindings/image.lm2#L60241)

  **Форма вызова [`sdtx_color4b`](../../docs/core_catalog/bindings/image.lm2#L60241):**

  ```lm2
  image\gpu\sokol\sdtx_color4b(input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4633) · [Адаптер LMX: image.lm2:60234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60234)

  Источник: [sokol_debugtext.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-746) · [Адаптер LMX: image.lm2:60234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60234)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5f0110e15f8740ae).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color4f`](../../docs/core_catalog/bindings/image.lm2#L55253)

  **Форма вызова [`sdtx_color4f`](../../docs/core_catalog/bindings/image.lm2#L55253):**

  ```lm2
  image\gpu\sokol\sdtx_color4f(input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4641) · [Адаптер LMX: image.lm2:55246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55246)

  Источник: [sokol_debugtext.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-747) · [Адаптер LMX: image.lm2:55246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55246)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1f90e5c76e116490).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_context_draw`](../../docs/core_catalog/bindings/image.lm2#L58056)

  **Форма вызова [`sdtx_context_draw`](../../docs/core_catalog/bindings/image.lm2#L58056):**

  ```lm2
  image\gpu\sokol\sdtx_context_draw(input_ctx)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4731) · [Адаптер LMX: image.lm2:58052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58052)

  Источник: [sokol_debugtext.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-717) · [Адаптер LMX: image.lm2:58052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58052)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9d159c9f4d3865db).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L56217)

  **Форма вызова [`sdtx_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L56217):**

  ```lm2
  image\gpu\sokol\sdtx_context_draw_layer(input_ctx input_layer_id)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4747) · [Адаптер LMX: image.lm2:56211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56211)

  Источник: [sokol_debugtext.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-719) · [Адаптер LMX: image.lm2:56211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56211) · [sokol_debugtext.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-719) · [Адаптер LMX: image.lm2:56211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56211)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_978a90d1e255b643).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_crlf`](../../docs/core_catalog/bindings/image.lm2#L57157)

  **Форма вызова [`sdtx_crlf`](../../docs/core_catalog/bindings/image.lm2#L57157):**

  ```lm2
  image\gpu\sokol\sdtx_crlf()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4608) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_debugtext.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-741) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_dc4c2b0a6d97fb84).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_default_context`](../../docs/core_catalog/bindings/image.lm2#L56887)

  **Форма вызова [`sdtx_default_context`](../../docs/core_catalog/bindings/image.lm2#L56887):**

  ```lm2
  image\gpu\sokol\sdtx_default_context()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4501) · [Адаптер LMX: image.lm2:56882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56882)

  Источник: [sokol_debugtext.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-713) · [Адаптер LMX: image.lm2:56882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56882)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_589bfb39595d12d6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L58061)

  **Форма вызова [`sdtx_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L58061):**

  ```lm2
  image\gpu\sokol\sdtx_destroy_context(input_ctx)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4473) · [Адаптер LMX: image.lm2:58052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58052)

  Источник: [sokol_debugtext.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-710) · [Адаптер LMX: image.lm2:58052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58052)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d1b7aaddb5dce3ca).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_draw`](../../docs/core_catalog/bindings/image.lm2#L57163)

  function рисования (вызов внутри прохода рендеринга sokol-gfx)

  **Форма вызова [`sdtx_draw`](../../docs/core_catalog/bindings/image.lm2#L57163):**

  ```lm2
  image\gpu\sokol\sdtx_draw()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4723) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_debugtext.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-715) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111) · [sokol_debugtext.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-716) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c338f542c7e21e39).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L55559)

  **Форма вызова [`sdtx_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L55559):**

  ```lm2
  image\gpu\sokol\sdtx_draw_layer(input_layer_id)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4739) · [Адаптер LMX: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55555)

  Источник: [sokol_debugtext.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-718) · [Адаптер LMX: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55555) · [sokol_debugtext.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-718) · [Адаптер LMX: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55555)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_15b06f2fd6ab3c66).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font`](../../docs/core_catalog/bindings/image.lm2#L55519)

  переключиться на другой шрифт

  **Форма вызова [`sdtx_font`](../../docs/core_catalog/bindings/image.lm2#L55519):**

  ```lm2
  image\gpu\sokol\sdtx_font(input_font_index)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4513) · [Адаптер LMX: image.lm2:55514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55514)

  Источник: [sokol_debugtext.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-724) · [Адаптер LMX: image.lm2:55514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55514) · [sokol_debugtext.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-725) · [Адаптер LMX: image.lm2:55514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55514)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ef0e67f19d58f34e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_c64`](../../docs/core_catalog/bindings/image.lm2#L56900)

  **Форма вызова [`sdtx_font_c64`](../../docs/core_catalog/bindings/image.lm2#L56900):**

  ```lm2
  image\gpu\sokol\sdtx_font_c64()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4451) · [Адаптер LMX: image.lm2:56895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56895)

  Источник: [sokol_debugtext.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-705) · [Адаптер LMX: image.lm2:56895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56895)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9750597071322422).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_cpc`](../../docs/core_catalog/bindings/image.lm2#L56905)

  **Форма вызова [`sdtx_font_cpc`](../../docs/core_catalog/bindings/image.lm2#L56905):**

  ```lm2
  image\gpu\sokol\sdtx_font_cpc()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4446) · [Адаптер LMX: image.lm2:56895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56895)

  Источник: [sokol_debugtext.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-704) · [Адаптер LMX: image.lm2:56895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56895)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ad2b724a0d363f6e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_kc853`](../../docs/core_catalog/bindings/image.lm2#L56911)

  встроенные данные шрифта (используйте для заполнения sdtx_desc.font[])

  **Форма вызова [`sdtx_font_kc853`](../../docs/core_catalog/bindings/image.lm2#L56911):**

  ```lm2
  image\gpu\sokol\sdtx_font_kc853()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4431) · [Адаптер LMX: image.lm2:56895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56895)

  Источник: [sokol_debugtext.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-700) · [Адаптер LMX: image.lm2:56895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56895) · [sokol_debugtext.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-701) · [Адаптер LMX: image.lm2:56895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56895)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1c124ff15efc715e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_kc854`](../../docs/core_catalog/bindings/image.lm2#L56916)

  **Форма вызова [`sdtx_font_kc854`](../../docs/core_catalog/bindings/image.lm2#L56916):**

  ```lm2
  image\gpu\sokol\sdtx_font_kc854()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4436) · [Адаптер LMX: image.lm2:56895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56895)

  Источник: [sokol_debugtext.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-702) · [Адаптер LMX: image.lm2:56895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56895)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a95e7f4998967af1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_oric`](../../docs/core_catalog/bindings/image.lm2#L56921)

  **Форма вызова [`sdtx_font_oric`](../../docs/core_catalog/bindings/image.lm2#L56921):**

  ```lm2
  image\gpu\sokol\sdtx_font_oric()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4456) · [Адаптер LMX: image.lm2:56895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56895)

  Источник: [sokol_debugtext.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-706) · [Адаптер LMX: image.lm2:56895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56895)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2310b78e995a933e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_z1013`](../../docs/core_catalog/bindings/image.lm2#L56926)

  **Форма вызова [`sdtx_font_z1013`](../../docs/core_catalog/bindings/image.lm2#L56926):**

  ```lm2
  image\gpu\sokol\sdtx_font_z1013()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4441) · [Адаптер LMX: image.lm2:56895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56895)

  Источник: [sokol_debugtext.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-703) · [Адаптер LMX: image.lm2:56895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56895)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_18148aed3c977434).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_get_cleared_fmt_buffer`](../../docs/core_catalog/bindings/image.lm2#L56935)

  Помощник по binding языка: получить внутренний buffer format printf

  **Форма вызова [`sdtx_get_cleared_fmt_buffer`](../../docs/core_catalog/bindings/image.lm2#L56935):**

  ```lm2
  image\gpu\sokol\sdtx_get_cleared_fmt_buffer()
  ```

  <a id="worked-capi_f5daf4dc9ed8cedf"></a>
  **Пример на LMX · `sdtx_get_cleared_fmt_buffer`**

  Соберём входные данные для `sdtx_get_cleared_fmt_buffer` в одном описании метода.

  ```lm2
  ReadSdtxGetClearedFmtBuffer:
      return: image\gpu\sokol\sdtx_range
      run:
          return: image\gpu\sokol\sdtx_get_cleared_fmt_buffer()
  ```

  При вызове `run` получим значение типа `sdtx_range`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [sokol_debugtext.h:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4713) · [Адаптер LMX: image.lm2:56929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56929)

  Источник: [sokol_debugtext.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-757) · [Адаптер LMX: image.lm2:56929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56929) · [sokol_debugtext.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-758) · [Адаптер LMX: image.lm2:56929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56929)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f5daf4dc9ed8cedf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_get_context`](../../docs/core_catalog/bindings/image.lm2#L56892)

  **Форма вызова [`sdtx_get_context`](../../docs/core_catalog/bindings/image.lm2#L56892):**

  ```lm2
  image\gpu\sokol\sdtx_get_context()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4496) · [Адаптер LMX: image.lm2:56882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56882)

  Источник: [sokol_debugtext.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-712) · [Адаптер LMX: image.lm2:56882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56882)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_eed6e1cce0f2ccae).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_home`](../../docs/core_catalog/bindings/image.lm2#L57169)

  function перемещения курсора (относительно начала координат в символьной сетке)

  **Форма вызова [`sdtx_home`](../../docs/core_catalog/bindings/image.lm2#L57169):**

  ```lm2
  image\gpu\sokol\sdtx_home()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4549) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_debugtext.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-733) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111) · [sokol_debugtext.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-734) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_093d3a6c6fa8a54a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_layer`](../../docs/core_catalog/bindings/image.lm2#L55565)

  переключить слой рендеринга

  **Форма вызова [`sdtx_layer`](../../docs/core_catalog/bindings/image.lm2#L55565):**

  ```lm2
  image\gpu\sokol\sdtx_layer(input_layer_id)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4505) · [Адаптер LMX: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55555)

  Источник: [sokol_debugtext.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-721) · [Адаптер LMX: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55555) · [sokol_debugtext.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-722) · [Адаптер LMX: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55555)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a201bc2aea883220).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_make_context`](../../docs/core_catalog/bindings/image.lm2#L57427)

  контекстные function

  **Форма вызова [`sdtx_make_context`](../../docs/core_catalog/bindings/image.lm2#L57427):**

  ```lm2
  image\gpu\sokol\sdtx_make_context(input_desc)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4461) · [Адаптер LMX: image.lm2:57420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57420)

  Источник: [sokol_debugtext.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-708) · [Адаптер LMX: image.lm2:57420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57420) · [sokol_debugtext.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-709) · [Адаптер LMX: image.lm2:57420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57420)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_61786012798584d1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_move`](../../docs/core_catalog/bindings/image.lm2#L55126)

  **Форма вызова [`sdtx_move`](../../docs/core_catalog/bindings/image.lm2#L55126):**

  ```lm2
  image\gpu\sokol\sdtx_move(input_dx input_dy)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4583) · [Адаптер LMX: image.lm2:55121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55121)

  Источник: [sokol_debugtext.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-738) · [Адаптер LMX: image.lm2:55121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55121) · [sokol_debugtext.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-738) · [Адаптер LMX: image.lm2:55121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55121)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5772101e93494b4b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_move_x`](../../docs/core_catalog/bindings/image.lm2#L55134)

  **Форма вызова [`sdtx_move_x`](../../docs/core_catalog/bindings/image.lm2#L55134):**

  ```lm2
  image\gpu\sokol\sdtx_move_x(input_dx)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4592) · [Адаптер LMX: image.lm2:55130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55130)

  Источник: [sokol_debugtext.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-739) · [Адаптер LMX: image.lm2:55130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55130) · [sokol_debugtext.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-739) · [Адаптер LMX: image.lm2:55130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55130)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_201be948beb789c9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_move_y`](../../docs/core_catalog/bindings/image.lm2#L55142)

  **Форма вызова [`sdtx_move_y`](../../docs/core_catalog/bindings/image.lm2#L55142):**

  ```lm2
  image\gpu\sokol\sdtx_move_y(input_dy)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4600) · [Адаптер LMX: image.lm2:55138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55138)

  Источник: [sokol_debugtext.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-740) · [Адаптер LMX: image.lm2:55138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55138) · [sokol_debugtext.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-740) · [Адаптер LMX: image.lm2:55138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55138)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8ab59d57a4895e3a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_origin`](../../docs/core_catalog/bindings/image.lm2#L55308)

  установить новое начало координат в сетке символов

  **Форма вызова [`sdtx_origin`](../../docs/core_catalog/bindings/image.lm2#L55308):**

  ```lm2
  image\gpu\sokol\sdtx_origin(input_x input_y)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4540) · [Адаптер LMX: image.lm2:55302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55302)

  Источник: [sokol_debugtext.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-730) · [Адаптер LMX: image.lm2:55302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55302) · [sokol_debugtext.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-731) · [Адаптер LMX: image.lm2:55302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55302)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_203dc6b697e9ade7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_pos`](../../docs/core_catalog/bindings/image.lm2#L55314)

  **Форма вызова [`sdtx_pos`](../../docs/core_catalog/bindings/image.lm2#L55314):**

  ```lm2
  image\gpu\sokol\sdtx_pos(input_x input_y)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4558) · [Адаптер LMX: image.lm2:55302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55302)

  Источник: [sokol_debugtext.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-735) · [Адаптер LMX: image.lm2:55302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55302)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_644b59e63d606722).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_pos_x`](../../docs/core_catalog/bindings/image.lm2#L55298)

  **Форма вызова [`sdtx_pos_x`](../../docs/core_catalog/bindings/image.lm2#L55298):**

  ```lm2
  image\gpu\sokol\sdtx_pos_x(input_x)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4567) · [Адаптер LMX: image.lm2:55294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55294)

  Источник: [sokol_debugtext.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-736) · [Адаптер LMX: image.lm2:55294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55294)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1908f83534139a83).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_pos_y`](../../docs/core_catalog/bindings/image.lm2#L55487)

  **Форма вызова [`sdtx_pos_y`](../../docs/core_catalog/bindings/image.lm2#L55487):**

  ```lm2
  image\gpu\sokol\sdtx_pos_y(input_y)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4575) · [Адаптер LMX: image.lm2:55483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55483)

  Источник: [sokol_debugtext.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-737) · [Адаптер LMX: image.lm2:55483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55483)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7eb3a91df056ef72).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_printf`](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3f19a11d23165678)

  **Форма вызова `sdtx_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [sokol_debugtext.h:4700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4700) · [Описание LMX: graphics_sokol.lmx:2183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_sokol.lmx&lang=ru#line-2183)

  Источник: [sokol_debugtext.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-754) · [Описание LMX: graphics_sokol.lmx:2183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_sokol.lmx&lang=ru#line-2183)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3f19a11d23165678).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_putc`](../../docs/core_catalog/bindings/image.lm2#L54970)

  рендеринг текста

  **Форма вызова [`sdtx_putc`](../../docs/core_catalog/bindings/image.lm2#L54970):**

  ```lm2
  image\gpu\sokol\sdtx_putc(input_c)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4657) · [Адаптер LMX: image.lm2:54965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54965)

  Источник: [sokol_debugtext.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-750) · [Адаптер LMX: image.lm2:54965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54965) · [sokol_debugtext.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-751) · [Адаптер LMX: image.lm2:54965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54965)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0636c408909c897a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_putr`](../../docs/core_catalog/bindings/image.lm2#L55596)

  **Форма вызова [`sdtx_putr`](../../docs/core_catalog/bindings/image.lm2#L55596):**

  ```lm2
  image\gpu\sokol\sdtx_putr(input_str input_len)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4676) · [Адаптер LMX: image.lm2:55590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55590)

  Источник: [sokol_debugtext.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-753) · [Адаптер LMX: image.lm2:55590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55590) · [sokol_debugtext.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-753) · [Адаптер LMX: image.lm2:55590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55590)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_96a532c193633905).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_puts`](../../docs/core_catalog/bindings/image.lm2#L55057)

  **Форма вызова [`sdtx_puts`](../../docs/core_catalog/bindings/image.lm2#L55057):**

  ```lm2
  image\gpu\sokol\sdtx_puts(input_str)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4665) · [Адаптер LMX: image.lm2:55041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55041)

  Источник: [sokol_debugtext.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-752) · [Адаптер LMX: image.lm2:55041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55041)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0649b9dc2dca3ce5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_set_context`](../../docs/core_catalog/bindings/image.lm2#L58066)

  **Форма вызова [`sdtx_set_context`](../../docs/core_catalog/bindings/image.lm2#L58066):**

  ```lm2
  image\gpu\sokol\sdtx_set_context(input_ctx)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4485) · [Адаптер LMX: image.lm2:58052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58052)

  Источник: [sokol_debugtext.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-711) · [Адаптер LMX: image.lm2:58052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58052)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bf10a822c4e5deec).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_setup`](../../docs/core_catalog/bindings/image.lm2#L57437)

  инициализация/выключение

  **Форма вызова [`sdtx_setup`](../../docs/core_catalog/bindings/image.lm2#L57437):**

  ```lm2
  image\gpu\sokol\sdtx_setup(input_desc)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4408) · [Адаптер LMX: image.lm2:57432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57432)

  Источник: [sokol_debugtext.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-696) · [Адаптер LMX: image.lm2:57432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57432) · [sokol_debugtext.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-697) · [Адаптер LMX: image.lm2:57432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57432)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3a78e512e288d930).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_shutdown`](../../docs/core_catalog/bindings/image.lm2#L57174)

  **Форма вызова [`sdtx_shutdown`](../../docs/core_catalog/bindings/image.lm2#L57174):**

  ```lm2
  image\gpu\sokol\sdtx_shutdown()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4420) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_debugtext.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-698) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7dd2b9d55b20b83a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_vprintf`](../../docs/core_catalog/bindings/image.lm2#L55630)

  **Форма вызова [`sdtx_vprintf`](../../docs/core_catalog/bindings/image.lm2#L55630):**

  ```lm2
  image\gpu\sokol\sdtx_vprintf(input_fmt input_args)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4690) · [Адаптер LMX: image.lm2:55623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55623)

  Источник: [sokol_debugtext.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-755) · [Адаптер LMX: image.lm2:55623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55623)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fe3196d5d07f52ad).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

<a id="purpose-timing"></a>
## Время и счётчики кадров

Счётчики времени измеряют интервалы, а сведения о кадрах помогают связать их с циклом приложения. Сохраните два отсчёта одной шкалы и преобразуйте их разность в нужную единицу времени.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ticks`, `start_ticks`, `old_ticks`, `new_ticks`, `frame_ticks`, `last_time` | Значения таймера: начало/конец интервала, длительность кадра или сохранённый предыдущий момент. Разность ticks переводится в выбранные единицы соответствующим методом. |

- [`image\gpu\stm_diff`](../../docs/core_catalog/bindings/image.lm2#L60135)

  **Форма вызова [`stm_diff`](../../docs/core_catalog/bindings/image.lm2#L60135):**

  ```lm2
  image\gpu\sokol\stm_diff(input_new_ticks input_old_ticks)
  ```

  **Реализация в заголовке:** [sokol_time.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-250) · [Адаптер LMX: image.lm2:60129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60129)

  Источник: [sokol_time.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-130) · [Адаптер LMX: image.lm2:60129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60129) · [sokol_time.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-130) · [Адаптер LMX: image.lm2:60129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60129)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_92a4a1aa930f5163).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_laptime`](../../docs/core_catalog/bindings/image.lm2#L57809)

  **Форма вызова [`stm_laptime`](../../docs/core_catalog/bindings/image.lm2#L57809):**

  ```lm2
  image\gpu\sokol\stm_laptime(input_last_time)
  ```

  **Реализация в заголовке:** [sokol_time.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-263) · [Адаптер LMX: image.lm2:57804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57804)

  Источник: [sokol_time.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-132) · [Адаптер LMX: image.lm2:57804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57804) · [sokol_time.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-132) · [Адаптер LMX: image.lm2:57804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57804)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_766ba63b960c2ded).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_ms`](../../docs/core_catalog/bindings/image.lm2#L60153)

  **Форма вызова [`stm_ms`](../../docs/core_catalog/bindings/image.lm2#L60153):**

  ```lm2
  image\gpu\sokol\stm_ms(input_ticks)
  ```

  **Реализация в заголовке:** [sokol_time.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-307) · [Адаптер LMX: image.lm2:60148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60148)

  Источник: [sokol_time.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-135) · [Адаптер LMX: image.lm2:60148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60148) · [sokol_time.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-135) · [Адаптер LMX: image.lm2:60148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60148)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_eccd8e7cba61f777).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_now`](../../docs/core_catalog/bindings/image.lm2#L57108)

  **Форма вызова [`stm_now`](../../docs/core_catalog/bindings/image.lm2#L57108):**

  ```lm2
  image\gpu\sokol\stm_now()
  ```

  **Реализация в заголовке:** [sokol_time.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-229) · [Адаптер LMX: image.lm2:57097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57097)

  Источник: [sokol_time.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-129) · [Адаптер LMX: image.lm2:57097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57097)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c8173e9ca0ee1262).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_ns`](../../docs/core_catalog/bindings/image.lm2#L60158)

  **Форма вызова [`stm_ns`](../../docs/core_catalog/bindings/image.lm2#L60158):**

  ```lm2
  image\gpu\sokol\stm_ns(input_ticks)
  ```

  **Реализация в заголовке:** [sokol_time.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-315) · [Адаптер LMX: image.lm2:60148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60148)

  Источник: [sokol_time.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-137) · [Адаптер LMX: image.lm2:60148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60148) · [sokol_time.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-137) · [Адаптер LMX: image.lm2:60148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60148)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9a4884222a1a3e19).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_round_to_common_refresh_rate`](../../docs/core_catalog/bindings/image.lm2#L60125)

  **Форма вызова [`stm_round_to_common_refresh_rate`](../../docs/core_catalog/bindings/image.lm2#L60125):**

  ```lm2
  image\gpu\sokol\stm_round_to_common_refresh_rate(input_frame_ticks)
  ```

  <a id="worked-capi_9f09852af8c33a50"></a>
  **Пример на LMX · `stm_round_to_common_refresh_rate`**

  Сравним результат `stm_round_to_common_refresh_rate` с порогом 16, включая саму границу.

  ```lm2
  uint64_t: measured := image\gpu\sokol\stm_round_to_common_refresh_rate(frame_ticks)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [sokol_time.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-289) · [Адаптер LMX: image.lm2:60120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60120)

  Источник: [sokol_time.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-133) · [Адаптер LMX: image.lm2:60120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60120) · [sokol_time.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-133) · [Адаптер LMX: image.lm2:60120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60120)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9f09852af8c33a50).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_sec`](../../docs/core_catalog/bindings/image.lm2#L60163)

  **Форма вызова [`stm_sec`](../../docs/core_catalog/bindings/image.lm2#L60163):**

  ```lm2
  image\gpu\sokol\stm_sec(input_ticks)
  ```

  **Реализация в заголовке:** [sokol_time.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-303) · [Адаптер LMX: image.lm2:60148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60148)

  Источник: [sokol_time.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-134) · [Адаптер LMX: image.lm2:60148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60148) · [sokol_time.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-134) · [Адаптер LMX: image.lm2:60148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60148)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_73339a629a394836).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_setup`](../../docs/core_catalog/bindings/image.lm2#L57343)

  **Форма вызова [`stm_setup`](../../docs/core_catalog/bindings/image.lm2#L57343):**

  ```lm2
  image\gpu\sokol\stm_setup()
  ```

  **Реализация в заголовке:** [sokol_time.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-211) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_time.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-128) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b78c514d2e08d6aa).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_since`](../../docs/core_catalog/bindings/image.lm2#L60144)

  **Форма вызова [`stm_since`](../../docs/core_catalog/bindings/image.lm2#L60144):**

  ```lm2
  image\gpu\sokol\stm_since(input_start_ticks)
  ```

  **Реализация в заголовке:** [sokol_time.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-259) · [Адаптер LMX: image.lm2:60139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60139)

  Источник: [sokol_time.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-131) · [Адаптер LMX: image.lm2:60139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60139) · [sokol_time.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-131) · [Адаптер LMX: image.lm2:60139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60139)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_aa3bf4e26801c1a4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_us`](../../docs/core_catalog/bindings/image.lm2#L60168)

  **Форма вызова [`stm_us`](../../docs/core_catalog/bindings/image.lm2#L60168):**

  ```lm2
  image\gpu\sokol\stm_us(input_ticks)
  ```

  **Реализация в заголовке:** [sokol_time.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-311) · [Адаптер LMX: image.lm2:60148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60148)

  Источник: [sokol_time.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-136) · [Адаптер LMX: image.lm2:60148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60148) · [sokol_time.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-136) · [Адаптер LMX: image.lm2:60148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-60148)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e89aa00c0473c88d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

<a id="purpose-arguments"></a>
## Параметры приложения

Аргументы приложения доступны как пары ключ–значение. После настройки разбора можно перечислять пары, проверять наличие ключа и получать его значение.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `desc` | Описание параметров запуска приложения. |
| `key`, `val`, `def`, `index` | Ключ параметра, искомое значение, значение по умолчанию и номер записи при перечислении. |

- [`image\gpu\sargs_boolean`](../../docs/core_catalog/bindings/image.lm2#L55012)

  вернуть true, если значение ключа равно "true", "yes", "on"  или существующий ключ не имеет значения

  **Форма вызова [`sargs_boolean`](../../docs/core_catalog/bindings/image.lm2#L55012):**

  ```lm2
  image\gpu\sokol\sargs_boolean(input_key)
  ```

  **Реализация в заголовке:** [sokol_args.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-842) · [Адаптер LMX: image.lm2:55006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55006)

  Источник: [sokol_args.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-350) · [Адаптер LMX: image.lm2:55006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55006) · [sokol_args.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-351) · [Адаптер LMX: image.lm2:55006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55006)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fe8abf2eb106b130).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_equals`](../../docs/core_catalog/bindings/image.lm2#L55029)

  вернуть true, если val arg соответствует значению, связанному с ключом

  **Форма вызова [`sargs_equals`](../../docs/core_catalog/bindings/image.lm2#L55029):**

  ```lm2
  image\gpu\sokol\sargs_equals(input_key input_val)
  ```

  **Реализация в заголовке:** [sokol_args.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-837) · [Адаптер LMX: image.lm2:55022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55022)

  Источник: [sokol_args.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-348) · [Адаптер LMX: image.lm2:55022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55022) · [sokol_args.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-349) · [Адаптер LMX: image.lm2:55022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55022)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_dee5fc551c304078).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_exists`](../../docs/core_catalog/bindings/image.lm2#L55018)

  проверить, существует ли argument по имени ключа

  **Форма вызова [`sargs_exists`](../../docs/core_catalog/bindings/image.lm2#L55018):**

  ```lm2
  image\gpu\sokol\sargs_exists(input_key)
  ```

  **Реализация в заголовке:** [sokol_args.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-811) · [Адаптер LMX: image.lm2:55006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55006)

  Источник: [sokol_args.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-342) · [Адаптер LMX: image.lm2:55006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55006) · [sokol_args.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-343) · [Адаптер LMX: image.lm2:55006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55006)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_994190245292b1f9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_find`](../../docs/core_catalog/bindings/image.lm2#L55002)

  получить index аргумента по имени ключа, вернуть -1, если он не существует

  **Форма вызова [`sargs_find`](../../docs/core_catalog/bindings/image.lm2#L55002):**

  ```lm2
  image\gpu\sokol\sargs_find(input_key)
  ```

  **Реализация в заголовке:** [sokol_args.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-776) · [Адаптер LMX: image.lm2:54996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54996)

  Источник: [sokol_args.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-352) · [Адаптер LMX: image.lm2:54996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54996) · [sokol_args.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-353) · [Адаптер LMX: image.lm2:54996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54996)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d63dee681f910296).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_isvalid`](../../docs/core_catalog/bindings/image.lm2#L56803)

  true между sargs_setup() и sargs_shutdown()

  **Форма вызова [`sargs_isvalid`](../../docs/core_catalog/bindings/image.lm2#L56803):**

  ```lm2
  image\gpu\sokol\sargs_isvalid()
  ```

  <a id="worked-capi_222b6bf6e6ff7fc2"></a>
  **Пример на LMX · `sargs_isvalid`**

  Сохраним ответ `sargs_isvalid` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sokol\sargs_isvalid()
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [sokol_args.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-772) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  Источник: [sokol_args.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-340) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755) · [sokol_args.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-341) · [Адаптер LMX: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_222b6bf6e6ff7fc2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_key_at`](../../docs/core_catalog/bindings/image.lm2#L55535)

  получить ключевое имя argument по index или пустую string

  **Форма вызова [`sargs_key_at`](../../docs/core_catalog/bindings/image.lm2#L55535):**

  ```lm2
  image\gpu\sokol\sargs_key_at(input_index)
  ```

  **Реализация в заголовке:** [sokol_args.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-791) · [Адаптер LMX: image.lm2:55523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55523)

  Источник: [sokol_args.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-356) · [Адаптер LMX: image.lm2:55523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55523) · [sokol_args.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-357) · [Адаптер LMX: image.lm2:55523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55523)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7230a82a34f47566).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_num_args`](../../docs/core_catalog/bindings/image.lm2#L56729)

  получить количество проанализированных argument

  **Форма вызова [`sargs_num_args`](../../docs/core_catalog/bindings/image.lm2#L56729):**

  ```lm2
  image\gpu\sokol\sargs_num_args()
  ```

  **Реализация в заголовке:** [sokol_args.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-786) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  Источник: [sokol_args.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-354) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687) · [sokol_args.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-355) · [Адаптер LMX: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56687)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e48bd3f1f2923583).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_setup`](../../docs/core_catalog/bindings/image.lm2#L57394)

  настройка сокол-args

  **Форма вызова [`sargs_setup`](../../docs/core_catalog/bindings/image.lm2#L57394):**

  ```lm2
  image\gpu\sokol\sargs_setup(input_desc)
  ```

  **Реализация в заголовке:** [sokol_args.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-737) · [Адаптер LMX: image.lm2:57389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57389)

  Источник: [sokol_args.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-336) · [Адаптер LMX: image.lm2:57389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57389) · [sokol_args.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-337) · [Адаптер LMX: image.lm2:57389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57389)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2571d1b93ea694fe).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

  <a id="scenario-more_systems_sokol_arguments"></a>
  **Разобрать параметры запуска без графического окна**

  Передадим sokol_args параметры width=640 и vsync=true. Этот модуль Sokol разбирает пары ключ=значение независимо от рендерера.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/graphics_sokol.lm2"

  MoreSystemsSokolArguments:
      return: int
      run:
          []char:
              program := "viewer"
              width := "width=640"
              sync := "vsync=true"
          []@char: args := [@program[0] @width[0] @sync[0]]
          SokolNative\Arguments: config
          Standard\memset(@config 0 sizeof(config))
          config\argc := 3
          config\argv := @args[0]
          image\gpu\sokol\sargs_setup(@config)
          Standard\assert(image\gpu\sokol\sargs_isvalid())
          Standard\assert(Standard\strcmp(image\gpu\sokol\sargs_value("width") "640") = 0)
          Standard\assert(image\gpu\sokol\sargs_boolean("vsync"))
          Standard\assert(Standard\strcmp(image\gpu\sokol\sargs_value_def("title" "Preview") "Preview") = 0)
          Standard\assert(image\gpu\sokol\sargs_exists("title") = 0)
          image\gpu\sokol\sargs_shutdown()
          Standard\puts("Sokol args: width=640; vsync=true; title=Preview")
          return: 0
  ```

  Ширина прочитана как строка «640», вертикальная синхронизация включена, а отсутствующий title получает заданное значение по умолчанию.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sokol_arguments.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sokol_arguments.lm3&lang=ru&ref=main#line-1)

- [`image\gpu\sargs_shutdown`](../../docs/core_catalog/bindings/image.lm2#L57146)

  завершение работы sokol-args

  **Форма вызова [`sargs_shutdown`](../../docs/core_catalog/bindings/image.lm2#L57146):**

  ```lm2
  image\gpu\sokol\sargs_shutdown()
  ```

  **Реализация в заголовке:** [sokol_args.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-759) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  Источник: [sokol_args.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-338) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111) · [sokol_args.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-339) · [Адаптер LMX: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bbb9f8b48e5a2bb7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_value`](../../docs/core_catalog/bindings/image.lm2#L54981)

  получить значение по имени ключа, вернуть пустую string, если ключ не существует или существующий ключ не имеет значения

  **Форма вызова [`sargs_value`](../../docs/core_catalog/bindings/image.lm2#L54981):**

  ```lm2
  image\gpu\sokol\sargs_value(input_key)
  ```

  **Реализация в заголовке:** [sokol_args.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-816) · [Адаптер LMX: image.lm2:54975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54975)

  Источник: [sokol_args.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-344) · [Адаптер LMX: image.lm2:54975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54975) · [sokol_args.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-345) · [Адаптер LMX: image.lm2:54975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54975)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b586ff9c91aedc3c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_value_at`](../../docs/core_catalog/bindings/image.lm2#L55541)

  получить string значения argument по index или пустую string

  **Форма вызова [`sargs_value_at`](../../docs/core_catalog/bindings/image.lm2#L55541):**

  ```lm2
  image\gpu\sokol\sargs_value_at(input_index)
  ```

  **Реализация в заголовке:** [sokol_args.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-801) · [Адаптер LMX: image.lm2:55523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55523)

  Источник: [sokol_args.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-358) · [Адаптер LMX: image.lm2:55523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55523) · [sokol_args.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-359) · [Адаптер LMX: image.lm2:55523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55523)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bd98e08bf3880ac4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_value_def`](../../docs/core_catalog/bindings/image.lm2#L54992)

  получить значение по имени ключа, вернуть значение по умолчанию, если ключ не существует или не имеет значения

  **Форма вызова [`sargs_value_def`](../../docs/core_catalog/bindings/image.lm2#L54992):**

  ```lm2
  image\gpu\sokol\sargs_value_def(input_key input_def)
  ```

  **Реализация в заголовке:** [sokol_args.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-821) · [Адаптер LMX: image.lm2:54985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54985)

  Источник: [sokol_args.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-346) · [Адаптер LMX: image.lm2:54985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54985) · [sokol_args.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-347) · [Адаптер LMX: image.lm2:54985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54985)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f89beab4a60f10ac).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

<a id="example-capi_e48bd3f1f2923583"></a>
### Пример на LMX · `sargs_num_args`

Настроим разбор командной строки Sokol для программы с двумя параметрами `alpha=1` и `beta=2`.

```lm2
OptionCount:
    return: int
    run:
        return: image\gpu\sokol\sargs_num_args()
```

Получим 2. Имя самой программы в число параметров не входит.

[`sargs_num_args`](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e48bd3f1f2923583) · [Исходные данные](../../docs/core_catalog/bindings/graphics_sokol.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_sokol.help.lm2#L61)

**Практические примеры**

- [Разобрать параметры запуска без графического окна](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#scenario-more_systems_sokol_arguments)
