# Графика и GPU

Графика и GPU — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L56595) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2707) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\sfetch_bind_buffer`](../../docs/core_catalog/bindings/image.lm2#L58503)

  привязать buffer данных к запросу (запрос в настоящее время не должен иметь привязки к buffer, должен вызываться из callback ответа

  **Форма вызова [`sfetch_bind_buffer`](../../docs/core_catalog/bindings/image.lm2#L58503):**

  ```lm2
  image\gpu\sokol\sfetch_bind_buffer(input_h input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_fetch.h:2748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2748)

  Источник: [sokol_fetch.h:1105](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1105) · [sokol_fetch.h:1106](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1106)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_29e32547e7c87923).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_cancel`](../../docs/core_catalog/bindings/image.lm2#L60363)

  отменить запрос, который находится в стадии выполнения (вызовет callback ответа с помощью .cancelled + .finished)

  **Форма вызова [`sfetch_cancel`](../../docs/core_catalog/bindings/image.lm2#L60363):**

  ```lm2
  image\gpu\sokol\sfetch_cancel(input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_fetch.h:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2795)

  Источник: [sokol_fetch.h:1109](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1109) · [sokol_fetch.h:1110](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1110)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1d1d0999cd245bf5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_continue`](../../docs/core_catalog/bindings/image.lm2#L60369)

  продолжить приостановленный запрос

  **Форма вызова [`sfetch_continue`](../../docs/core_catalog/bindings/image.lm2#L60369):**

  ```lm2
  image\gpu\sokol\sfetch_continue(input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_fetch.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2785)

  Источник: [sokol_fetch.h:1113](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1113) · [sokol_fetch.h:1114](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1114)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d57e6fa33b499ea4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_desc`](../../docs/core_catalog/bindings/image.lm2#L59184)

  получить структуру desc, переданную в sfetch_setup()

  **Форма вызова [`sfetch_desc`](../../docs/core_catalog/bindings/image.lm2#L59184):**

  ```lm2
  image\gpu\sokol\sfetch_desc()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_fetch.h:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2679)

  Источник: [sokol_fetch.h:1091](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1091) · [sokol_fetch.h:1092](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1092)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e030d28b9a93e786).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_dowork`](../../docs/core_catalog/bindings/image.lm2#L59426)

  выполняет покадровую работу, перемещает запросы в thread IO и из них, а также вызывает callback ответов

  **Форма вызова [`sfetch_dowork`](../../docs/core_catalog/bindings/image.lm2#L59426):**

  ```lm2
  image\gpu\sokol\sfetch_dowork()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_fetch.h:2729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2729)

  Источник: [sokol_fetch.h:1102](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1102) · [sokol_fetch.h:1103](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1103)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c816a048b9fc50a1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_handle_valid`](../../docs/core_catalog/bindings/image.lm2#L60343)

  вернуть true, если handle действителен *и* запрос активен

  **Форма вызова [`sfetch_handle_valid`](../../docs/core_catalog/bindings/image.lm2#L60343):**

  ```lm2
  image\gpu\sokol\sfetch_handle_valid(input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_fetch.h:2693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2693)

  Источник: [sokol_fetch.h:1100](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1100) · [sokol_fetch.h:1101](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1101)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a423a31cacd78c04).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_max_path`](../../docs/core_catalog/bindings/image.lm2#L58975)

  вернуть значение значения конфигурации реализации SFETCH_MAX_PATH

  **Форма вызова [`sfetch_max_path`](../../docs/core_catalog/bindings/image.lm2#L58975):**

  ```lm2
  image\gpu\sokol\sfetch_max_path()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_fetch.h:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2689)

  Источник: [sokol_fetch.h:1095](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1095) · [sokol_fetch.h:1096](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1096)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_cd4725b56a252026).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_max_userdata_bytes`](../../docs/core_catalog/bindings/image.lm2#L58981)

  вернуть максимальный размер пользовательских данных в byte (SFETCH_MAX_USERDATA_UINT64 * sizeof(uint64_t))

  **Форма вызова [`sfetch_max_userdata_bytes`](../../docs/core_catalog/bindings/image.lm2#L58981):**

  ```lm2
  image\gpu\sokol\sfetch_max_userdata_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_fetch.h:2685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2685)

  Источник: [sokol_fetch.h:1093](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1093) · [sokol_fetch.h:1094](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1094)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_335889a590959b85).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_pause`](../../docs/core_catalog/bindings/image.lm2#L60375)

  приостановить запрос (будет вызывать callback ответа каждый frame с .paused)

  **Форма вызова [`sfetch_pause`](../../docs/core_catalog/bindings/image.lm2#L60375):**

  ```lm2
  image\gpu\sokol\sfetch_pause(input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_fetch.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2775)

  Источник: [sokol_fetch.h:1111](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1111) · [sokol_fetch.h:1112](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1112)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_33535e37564a56ae).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_send`](../../docs/core_catalog/bindings/image.lm2#L59718)

  отправить запрос на выборку, получить handle для обратного запроса

  **Форма вызова [`sfetch_send`](../../docs/core_catalog/bindings/image.lm2#L59718):**

  ```lm2
  image\gpu\sokol\sfetch_send(input_request)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_fetch.h:2703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2703)

  Источник: [sokol_fetch.h:1098](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1098) · [sokol_fetch.h:1099](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_284b03b8528bb0ac).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_setup`](../../docs/core_catalog/bindings/image.lm2#L59707)

  настройка sokol-fetch (может вызываться в нескольких thread)

  **Форма вызова [`sfetch_setup`](../../docs/core_catalog/bindings/image.lm2#L59707):**

  ```lm2
  image\gpu\sokol\sfetch_setup(input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_fetch.h:2630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2630)

  Источник: [sokol_fetch.h:1085](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1085) · [sokol_fetch.h:1086](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1086)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4d0aa44ade260cb3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_shutdown`](../../docs/core_catalog/bindings/image.lm2#L59432)

  отказаться от context sokol-fetch

  **Форма вызова [`sfetch_shutdown`](../../docs/core_catalog/bindings/image.lm2#L59432):**

  ```lm2
  image\gpu\sokol\sfetch_shutdown()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_fetch.h:2658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2658)

  Источник: [sokol_fetch.h:1087](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1087) · [sokol_fetch.h:1088](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1088)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6ac27dcbe143a197).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_unbind_buffer`](../../docs/core_catalog/bindings/image.lm2#L60354)

  очищает «binding buffer» запроса, возвращает pointer предыдущего buffer (может быть 0), должен вызываться из callback ответа

  **Форма вызова [`sfetch_unbind_buffer`](../../docs/core_catalog/bindings/image.lm2#L60354):**

  ```lm2
  image\gpu\sokol\sfetch_unbind_buffer(input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_fetch.h:2760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2760)

  Источник: [sokol_fetch.h:1107](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1107) · [sokol_fetch.h:1108](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1108)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a7de266250cd401c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfetch_valid`](../../docs/core_catalog/bindings/image.lm2#L59049)

  вернуть true, если sokol-fetch настроен

  **Форма вызова [`sfetch_valid`](../../docs/core_catalog/bindings/image.lm2#L59049):**

  ```lm2
  image\gpu\sokol\sfetch_valid()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_fetch.h:2674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2674)

  Источник: [sokol_fetch.h:1089](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1089) · [sokol_fetch.h:1090](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_fetch.h#L1090)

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

- [`image\gpu\sshape_box_sizes`](../../docs/core_catalog/bindings/image.lm2#L58674)

  **Форма вызова [`sshape_box_sizes`](../../docs/core_catalog/bindings/image.lm2#L58674):**

  ```lm2
  image\gpu\sokol\sshape_box_sizes(input_tiles input_vertex_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-961)

  Источник: [sokol_shape.h:541](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L541) · [sokol_shape.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L541)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b90bcb20ce8f55e8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_box`](../../docs/core_catalog/bindings/image.lm2#L58211)

  **Форма вызова [`sshape_build_box`](../../docs/core_catalog/bindings/image.lm2#L58211):**

  ```lm2
  image\gpu\sokol\sshape_build_box(input_state input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1068)

  Источник: [sokol_shape.h:531](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L531) · [sokol_shape.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L531)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bb138bfb06eac307).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_cylinder`](../../docs/core_catalog/bindings/image.lm2#L58222)

  **Форма вызова [`sshape_build_cylinder`](../../docs/core_catalog/bindings/image.lm2#L58222):**

  ```lm2
  image\gpu\sokol\sshape_build_cylinder(input_state input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1297)

  Источник: [sokol_shape.h:533](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L533) · [sokol_shape.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L533)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2f3dfa252e28cfa1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_plane`](../../docs/core_catalog/bindings/image.lm2#L58234)

  function построения фигур

  **Форма вызова [`sshape_build_plane`](../../docs/core_catalog/bindings/image.lm2#L58234):**

  ```lm2
  image\gpu\sokol\sshape_build_plane(input_state input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1021)

  Источник: [sokol_shape.h:529](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L529) · [sokol_shape.h:530](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L530)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_88f769846cb783ff).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_sphere`](../../docs/core_catalog/bindings/image.lm2#L58245)

  **Форма вызова [`sshape_build_sphere`](../../docs/core_catalog/bindings/image.lm2#L58245):**

  ```lm2
  image\gpu\sokol\sshape_build_sphere(input_state input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1182)

  Источник: [sokol_shape.h:532](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L532) · [sokol_shape.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d7ef51bc1e0c4333).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_build_torus`](../../docs/core_catalog/bindings/image.lm2#L58256)

  **Форма вызова [`sshape_build_torus`](../../docs/core_catalog/bindings/image.lm2#L58256):**

  ```lm2
  image\gpu\sokol\sshape_build_torus(input_state input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1388)

  Источник: [sokol_shape.h:534](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L534) · [sokol_shape.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b5ece30fe812487b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_3b`](../../docs/core_catalog/bindings/image.lm2#L61879)

  **Форма вызова [`sshape_color_3b`](../../docs/core_catalog/bindings/image.lm2#L61879):**

  ```lm2
  image\gpu\sokol\sshape_color_3b(input_r input_g input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-925)

  Источник: [sokol_shape.h:560](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L560)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b86514e8d10be983).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_3f`](../../docs/core_catalog/bindings/image.lm2#L57299)

  **Форма вызова [`sshape_color_3f`](../../docs/core_catalog/bindings/image.lm2#L57299):**

  ```lm2
  image\gpu\sokol\sshape_color_3f(input_r input_g input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-917)

  Источник: [sokol_shape.h:558](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L558)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2ae104dc3333aff7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_4b`](../../docs/core_catalog/bindings/image.lm2#L61937)

  **Форма вызова [`sshape_color_4b`](../../docs/core_catalog/bindings/image.lm2#L61937):**

  ```lm2
  image\gpu\sokol\sshape_color_4b(input_r input_g input_b input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-921)

  Источник: [sokol_shape.h:559](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_cc5b69f5e5efd334).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_4f`](../../docs/core_catalog/bindings/image.lm2#L57334)

  вспомогательные function для создания упакованного значения цвета из чисел с плавающей запятой или byte

  **Форма вызова [`sshape_color_4f`](../../docs/core_catalog/bindings/image.lm2#L57334):**

  ```lm2
  image\gpu\sokol\sshape_color_4f(input_r input_g input_b input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-913)

  Источник: [sokol_shape.h:556](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L556) · [sokol_shape.h:557](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L557)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e44a5a10b236f44b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_color_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L59995)

  **Форма вызова [`sshape_color_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L59995):**

  ```lm2
  image\gpu\sokol\sshape_color_vertex_attr_state(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1520)

  Источник: [sokol_shape.h:554](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_20d4510bb5648212).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_cylinder_sizes`](../../docs/core_catalog/bindings/image.lm2#L58708)

  **Форма вызова [`sshape_cylinder_sizes`](../../docs/core_catalog/bindings/image.lm2#L58708):**

  ```lm2
  image\gpu\sokol\sshape_cylinder_sizes(input_slices input_stacks input_vertex_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-983)

  Источник: [sokol_shape.h:543](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L543) · [sokol_shape.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L543)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_57840825797312bf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_element_range`](../../docs/core_catalog/bindings/image.lm2#L60029)

  извлечь структуры desc sokol-gfx и диапазоны примитивов из состояния сборки

  **Форма вызова [`sshape_element_range`](../../docs/core_catalog/bindings/image.lm2#L60029):**

  ```lm2
  image\gpu\sokol\sshape_element_range(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1472)

  Источник: [sokol_shape.h:546](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L546) · [sokol_shape.h:547](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e8fe70b4048cad60).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_index_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L59981)

  **Форма вызова [`sshape_index_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L59981):**

  ```lm2
  image\gpu\sokol\sshape_index_buffer_desc(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1461)

  Источник: [sokol_shape.h:549](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_10ddf5641d41d16f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_mat4`](../../docs/core_catalog/bindings/image.lm2#L56703)

  function адаптера для заполнения матричной структуры из универсального float[16] array

  **Форма вызова [`sshape_mat4`](../../docs/core_catalog/bindings/image.lm2#L56703):**

  ```lm2
  image\gpu\sokol\sshape_mat4(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-929)

  Источник: [sokol_shape.h:562](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L562) · [sokol_shape.h:563](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_33b57831e88b8c83).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_mat4_transpose`](../../docs/core_catalog/bindings/image.lm2#L56708)

  **Форма вызова [`sshape_mat4_transpose`](../../docs/core_catalog/bindings/image.lm2#L56708):**

  ```lm2
  image\gpu\sokol\sshape_mat4_transpose(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-935)

  Источник: [sokol_shape.h:564](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L564) · [sokol_shape.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L564)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_06a982e736453aa7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_normal_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L60000)

  **Форма вызова [`sshape_normal_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L60000):**

  ```lm2
  image\gpu\sokol\sshape_normal_vertex_attr_state(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:1500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1500)

  Источник: [sokol_shape.h:552](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_407b8db760dc964e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_plane_sizes`](../../docs/core_catalog/bindings/image.lm2#L58681)

  запросить требуемые размеры buffer vertex и index в byte

  **Форма вызова [`sshape_plane_sizes`](../../docs/core_catalog/bindings/image.lm2#L58681):**

  ```lm2
  image\gpu\sokol\sshape_plane_sizes(input_tiles input_vertex_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-950)

  Источник: [sokol_shape.h:539](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L539) · [sokol_shape.h:540](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_54817bff2d3a6f29).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_position_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L60005)

  **Форма вызова [`sshape_position_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L60005):**

  ```lm2
  image\gpu\sokol\sshape_position_vertex_attr_state(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1492)

  Источник: [sokol_shape.h:551](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L551)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_861820bd17512a5b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_sphere_sizes`](../../docs/core_catalog/bindings/image.lm2#L58715)

  **Форма вызова [`sshape_sphere_sizes`](../../docs/core_catalog/bindings/image.lm2#L58715):**

  ```lm2
  image\gpu\sokol\sshape_sphere_sizes(input_slices input_stacks input_vertex_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-972)

  Источник: [sokol_shape.h:542](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L542) · [sokol_shape.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L542)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e2a9c9a18b8afa52).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_texcoord_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L60010)

  **Форма вызова [`sshape_texcoord_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L60010):**

  ```lm2
  image\gpu\sokol\sshape_texcoord_vertex_attr_state(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1510)

  Источник: [sokol_shape.h:553](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L553)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_02bef11f0222fa28).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_torus_sizes`](../../docs/core_catalog/bindings/image.lm2#L58695)

  **Форма вызова [`sshape_torus_sizes`](../../docs/core_catalog/bindings/image.lm2#L58695):**

  ```lm2
  image\gpu\sokol\sshape_torus_sizes(input_sides input_rings input_vertex_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-994)

  Источник: [sokol_shape.h:544](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L544) · [sokol_shape.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L544)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5499efa6c64e373b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_vertex_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L59986)

  **Форма вызова [`sshape_vertex_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L59986):**

  ```lm2
  image\gpu\sokol\sshape_vertex_buffer_desc(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1450)

  Источник: [sokol_shape.h:548](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L548)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a106733f86649417).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_vertex_buffer_layout_state`](../../docs/core_catalog/bindings/image.lm2#L60019)

  **Форма вызова [`sshape_vertex_buffer_layout_state`](../../docs/core_catalog/bindings/image.lm2#L60019):**

  ```lm2
  image\gpu\sokol\sshape_vertex_buffer_layout_state(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1485)

  Источник: [sokol_shape.h:550](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L550)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_021e4618d078fe8c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sshape_vertex_size`](../../docs/core_catalog/bindings/image.lm2#L59971)

  вычислить размер vertex с учетом необязательных компонентов

  **Форма вызова [`sshape_vertex_size`](../../docs/core_catalog/bindings/image.lm2#L59971):**

  ```lm2
  image\gpu\sokol\sshape_vertex_size(input_components)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_shape.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-945)

  Источник: [sokol_shape.h:536](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L536) · [sokol_shape.h:537](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_shape.h#L537)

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

- [`image\gpu\glFeedbackBuffer`](../../docs/core_catalog/bindings/image.lm2#L30392)

  Выбор и обратная связь

  **Форма вызова [`glFeedbackBuffer`](../../docs/core_catalog/bindings/image.lm2#L30392):**

  ```lm2
  image\gpu\sdl\glFeedbackBuffer(input_size input_type input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1466) · [SDL_opengl.h:1470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1470)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69a1dc77e914d539).

  **По теме:** [DevDocs: glFeedbackBuffer](https://devdocs.io/opengl~2.1/glfeedbackbuffer.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFeedbackBufferxOES`](../../docs/core_catalog/bindings/image.lm2#L30406)

  **Форма вызова [`glFeedbackBufferxOES`](../../docs/core_catalog/bindings/image.lm2#L30406):**

  ```lm2
  image\gpu\sdl\glFeedbackBufferxOES(input_n input_type input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5573) · [gl.xml:12126](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d71dd14c166926d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-feedback-capture"></a>
### Управление записью результатов вершин

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `primitiveMode` | Вид записываемых примитивов при BeginTransformFeedback: точки, линии или треугольники. End/Pause/Resume работают с текущей записью без аргументов. |

- [`image\gpu\glBeginTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L5176)

  **Форма вызова [`glBeginTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L5176):**

  ```lm2
  image\gpu\sdl\glBeginTransformFeedback(input_primitiveMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1508) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_794737f03d20cd01).

  **По теме:** [DevDocs: glBeginTransformFeedback](https://devdocs.io/opengl~4/glbegintransformfeedback.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L5181)

  **Форма вызова [`glBeginTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L5181):**

  ```lm2
  image\gpu\sdl\glBeginTransformFeedbackEXT(input_primitiveMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9022) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d728824b544aa206).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L5186)

  **Форма вызова [`glBeginTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L5186):**

  ```lm2
  image\gpu\sdl\glBeginTransformFeedbackNV(input_primitiveMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11728) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bf24e74ec6b96ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48634)

  **Форма вызова [`glEndTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48634):**

  ```lm2
  image\gpu\sdl\glEndTransformFeedback()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:1509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1509)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de1bc631691c9218).

  **По теме:** [DevDocs: glEndTransformFeedback](https://devdocs.io/opengl~4/glbegintransformfeedback.xhtml#glEndTransformFeedback) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L48639)

  **Форма вызова [`glEndTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L48639):**

  ```lm2
  image\gpu\sdl\glEndTransformFeedbackEXT()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:9023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9023)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b125896be102a816).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48644)

  **Форма вызова [`glEndTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48644):**

  ```lm2
  image\gpu\sdl\glEndTransformFeedbackNV()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:11729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11729)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78540e94b7710381).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPauseTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48694)

  **Форма вызова [`glPauseTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48694):**

  ```lm2
  image\gpu\sdl\glPauseTransformFeedback()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:2094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2094)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab0c6bf432195381).

  **По теме:** [DevDocs: glPauseTransformFeedback](https://devdocs.io/opengl~4/glpausetransformfeedback.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPauseTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48699)

  **Форма вызова [`glPauseTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48699):**

  ```lm2
  image\gpu\sdl\glPauseTransformFeedbackNV()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:11761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11761)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc78e098182d06ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResumeTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48734)

  **Форма вызова [`glResumeTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L48734):**

  ```lm2
  image\gpu\sdl\glResumeTransformFeedback()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:2095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2095)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9158146a2012d095).

  **По теме:** [DevDocs: glResumeTransformFeedback](https://devdocs.io/opengl~4/glresumetransformfeedback.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResumeTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48739)

  **Форма вызова [`glResumeTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L48739):**

  ```lm2
  image\gpu\sdl\glResumeTransformFeedbackNV()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:11762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11762)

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

- [`image\gpu\glActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L44602)

  **Форма вызова [`glActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L44602):**

  ```lm2
  image\gpu\sdl\glActiveVaryingNV(input_program input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11735) · [gl.xml:7252](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7252)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ded9bbce6353872).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L43782)

  **Форма вызова [`glGetActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L43782):**

  ```lm2
  image\gpu\sdl\glGetActiveVaryingNV(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11737) · [gl.xml:13154](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4409ef4827000905).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbackVarying`](../../docs/core_catalog/bindings/image.lm2#L43793)

  **Форма вызова [`glGetTransformFeedbackVarying`](../../docs/core_catalog/bindings/image.lm2#L43793):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbackVarying(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1513) · [gl.xml:15745](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15745)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f61c1f2010ee61e).

  **По теме:** [DevDocs: glGetTransformFeedbackVarying](https://devdocs.io/opengl~4/glgettransformfeedbackvarying.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbackVaryingEXT`](../../docs/core_catalog/bindings/image.lm2#L43804)

  **Форма вызова [`glGetTransformFeedbackVaryingEXT`](../../docs/core_catalog/bindings/image.lm2#L43804):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbackVaryingEXT(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9028) · [gl.xml:15756](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15756)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2ae1cd954221c000).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbackVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L44324)

  **Форма вызова [`glGetTransformFeedbackVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L44324):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbackVaryingNV(input_program input_index input_location)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11738) · [gl.xml:15767](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15767)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_60a39b3dddf81d85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVaryingLocationNV`](../../docs/core_catalog/bindings/image.lm2#L44591)

  **Форма вызова [`glGetVaryingLocationNV`](../../docs/core_catalog/bindings/image.lm2#L44591):**

  ```lm2
  image\gpu\sdl\glGetVaryingLocationNV(input_program input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11736) · [gl.xml:15957](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15957)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c892fc37d2a92d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L31112)

  **Форма вызова [`glTransformFeedbackAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L31112):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackAttribsNV(input_count input_attribs input_bufferMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11730) · [gl.xml:25688](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25688)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28a94f5e48085a6e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackBufferBase`](../../docs/core_catalog/bindings/image.lm2#L9673)

  **Форма вызова [`glTransformFeedbackBufferBase`](../../docs/core_catalog/bindings/image.lm2#L9673):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackBufferBase(input_xfb input_index input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3019) · [glTransformFeedbackBufferBase.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTransformFeedbackBufferBase.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8bd04977e7a4846).

  **По теме:** [DevDocs: glTransformFeedbackBufferBase](https://devdocs.io/opengl~4/gltransformfeedbackbufferbase.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackBufferRange`](../../docs/core_catalog/bindings/image.lm2#L44121)

  **Форма вызова [`glTransformFeedbackBufferRange`](../../docs/core_catalog/bindings/image.lm2#L44121):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackBufferRange(input_xfb input_index input_buffer input_offset input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3020) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_72a27dc53e1d78dd).

  **По теме:** [DevDocs: glTransformFeedbackBufferRange](https://devdocs.io/opengl~4/gltransformfeedbackbufferrange.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackStreamAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L31130)

  **Форма вызова [`glTransformFeedbackStreamAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L31130):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackStreamAttribsNV(input_count input_attribs input_nbuffers input_bufstreams input_bufferMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11739) · [gl.xml:25708](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25708)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2fc9d0c135bf840c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackVaryings`](../../docs/core_catalog/bindings/image.lm2#L41684)

  **Форма вызова [`glTransformFeedbackVaryings`](../../docs/core_catalog/bindings/image.lm2#L41684):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackVaryings(input_program input_count input_varyings input_bufferMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1512) · [gl.xml:25716](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25716)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6df4732aa48fdfc4).

  **По теме:** [DevDocs: glTransformFeedbackVaryings](https://devdocs.io/opengl~4/gltransformfeedbackvaryings.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackVaryingsEXT`](../../docs/core_catalog/bindings/image.lm2#L41692)

  **Форма вызова [`glTransformFeedbackVaryingsEXT`](../../docs/core_catalog/bindings/image.lm2#L41692):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackVaryingsEXT(input_program input_count input_varyings input_bufferMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9027) · [gl.xml:25724](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25724)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ebbf81d0149b5dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformFeedbackVaryingsNV`](../../docs/core_catalog/bindings/image.lm2#L42042)

  **Форма вызова [`glTransformFeedbackVaryingsNV`](../../docs/core_catalog/bindings/image.lm2#L42042):**

  ```lm2
  image\gpu\sdl\glTransformFeedbackVaryingsNV(input_program input_count input_locations input_bufferMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11734) · [gl.xml:25732](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25732)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73666372c3842a65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-feedback-reuse"></a>
### Рисование записанных результатов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id` | Объект transform feedback с ранее записанными вершинами. |
| `mode`, `stream`, `instancecount` | Вид примитива, выбранный поток и число экземпляров рисования. |

- [`image\gpu\glDrawTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L23894)

  **Форма вызова [`glDrawTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L23894):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedback(input_mode input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2096) · [glDrawTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1040d0cb0e0793c5).

  **По теме:** [DevDocs: glDrawTransformFeedback](https://devdocs.io/opengl~4/gldrawtransformfeedback.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L23915)

  **Форма вызова [`glDrawTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L23915):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackEXT(input_mode input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1402) · [glDrawTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8db91860aed816ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackInstanced`](../../docs/core_catalog/bindings/image.lm2#L24628)

  **Форма вызова [`glDrawTransformFeedbackInstanced`](../../docs/core_catalog/bindings/image.lm2#L24628):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackInstanced(input_mode input_id input_instancecount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2458) · [glDrawTransformFeedbackInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48e218ba4f593c3e).

  **По теме:** [DevDocs: glDrawTransformFeedbackInstanced](https://devdocs.io/opengl~4/gldrawtransformfeedbackinstanced.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L24643)

  **Форма вызова [`glDrawTransformFeedbackInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L24643):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackInstancedEXT(input_mode input_id input_instancecount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1403) · [glDrawTransformFeedbackInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f9fb5efd40009dbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L23902)

  **Форма вызова [`glDrawTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L23902):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackNV(input_mode input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11763) · [glDrawTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78b84074e5a3917c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackStream`](../../docs/core_catalog/bindings/image.lm2#L24967)

  **Форма вызова [`glDrawTransformFeedbackStream`](../../docs/core_catalog/bindings/image.lm2#L24967):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackStream(input_mode input_id input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2097) · [glDrawTransformFeedbackStream.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackStream.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_496f55aea08673c0).

  **По теме:** [DevDocs: glDrawTransformFeedbackStream](https://devdocs.io/opengl~4/gldrawtransformfeedbackstream.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTransformFeedbackStreamInstanced`](../../docs/core_catalog/bindings/image.lm2#L25163)

  **Форма вызова [`glDrawTransformFeedbackStreamInstanced`](../../docs/core_catalog/bindings/image.lm2#L25163):**

  ```lm2
  image\gpu\sdl\glDrawTransformFeedbackStreamInstanced(input_mode input_id input_stream input_instancecount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2459) · [glDrawTransformFeedbackStreamInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackStreamInstanced.xml)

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

- [`image\gpu\glBindTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L24006)

  **Форма вызова [`glBindTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L24006):**

  ```lm2
  image\gpu\sdl\glBindTransformFeedback(input_target input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2090) · [glBindTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7dbe54fa29b426b).

  **По теме:** [DevDocs: glBindTransformFeedback](https://devdocs.io/opengl~4/glbindtransformfeedback.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L24012)

  **Форма вызова [`glBindTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L24012):**

  ```lm2
  image\gpu\sdl\glBindTransformFeedbackNV(input_target input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11757) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c69a9d6d12a5c4f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L30779)

  **Форма вызова [`glCreateTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L30779):**

  ```lm2
  image\gpu\sdl\glCreateTransformFeedbacks(input_n input_ids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3018) · [glCreateTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateTransformFeedbacks.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_276c5977203af395).

  **По теме:** [DevDocs: glCreateTransformFeedbacks](https://devdocs.io/opengl~4/glcreatetransformfeedbacks.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L31253)

  **Форма вызова [`glDeleteTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L31253):**

  ```lm2
  image\gpu\sdl\glDeleteTransformFeedbacks(input_n input_ids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2091) · [glDeleteTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteTransformFeedbacks.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_658ce86beb49197d).

  **По теме:** [DevDocs: glDeleteTransformFeedbacks](https://devdocs.io/opengl~4/gldeletetransformfeedbacks.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L31259)

  **Форма вызова [`glDeleteTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L31259):**

  ```lm2
  image\gpu\sdl\glDeleteTransformFeedbacksNV(input_n input_ids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11758) · [glDeleteTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteTransformFeedbacks.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3e6a929f9c00245).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L30803)

  **Форма вызова [`glGenTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L30803):**

  ```lm2
  image\gpu\sdl\glGenTransformFeedbacks(input_n input_ids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2092) · [glGenTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenTransformFeedbacks.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91b1b1531e7d923f).

  **По теме:** [DevDocs: glGenTransformFeedbacks](https://devdocs.io/opengl~4/glgentransformfeedbacks.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L30809)

  **Форма вызова [`glGenTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L30809):**

  ```lm2
  image\gpu\sdl\glGenTransformFeedbacksNV(input_n input_ids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11759) · [glGenTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenTransformFeedbacks.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cedb857cb3dce773).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbacki64_v`](../../docs/core_catalog/bindings/image.lm2#L35255)

  **Форма вызова [`glGetTransformFeedbacki64_v`](../../docs/core_catalog/bindings/image.lm2#L35255):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbacki64_v(input_xfb input_pname input_index input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3023) · [glGetTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_530dccaa29b4296a).

  **По теме:** [DevDocs: glGetTransformFeedbacki64_v](https://devdocs.io/opengl~4/glgettransformfeedback.xhtml#glGetTransformFeedbacki64_v) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbacki_v`](../../docs/core_catalog/bindings/image.lm2#L35236)

  **Форма вызова [`glGetTransformFeedbacki_v`](../../docs/core_catalog/bindings/image.lm2#L35236):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbacki_v(input_xfb input_pname input_index input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3022) · [glGetTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ececf2be88d287cd).

  **По теме:** [DevDocs: glGetTransformFeedbacki_v](https://devdocs.io/opengl~4/glgettransformfeedback.xhtml#glGetTransformFeedbacki_v) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTransformFeedbackiv`](../../docs/core_catalog/bindings/image.lm2#L36280)

  **Форма вызова [`glGetTransformFeedbackiv`](../../docs/core_catalog/bindings/image.lm2#L36280):**

  ```lm2
  image\gpu\sdl\glGetTransformFeedbackiv(input_xfb input_pname input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3021) · [glGetTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c98c7b2e70a026ad).

  **По теме:** [DevDocs: glGetTransformFeedbackiv](https://devdocs.io/opengl~4/glgettransformfeedback.xhtml#glGetTransformFeedbackiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L8638)

  **Форма вызова [`glIsTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L8638):**

  ```lm2
  image\gpu\sdl\glIsTransformFeedback(input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2093) · [glIsTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_804a145b1a094811).

  **По теме:** [DevDocs: glIsTransformFeedback](https://devdocs.io/opengl~4/glistransformfeedback.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L8643)

  **Форма вызова [`glIsTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L8643):**

  ```lm2
  image\gpu\sdl\glIsTransformFeedbackNV(input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11760) · [glIsTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsTransformFeedback.xml)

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

- [`image\gpu\glDeformSGIX`](../../docs/core_catalog/bindings/image.lm2#L3744)

  **Форма вызова [`glDeformSGIX`](../../docs/core_catalog/bindings/image.lm2#L3744):**

  ```lm2
  image\gpu\sdl\glDeformSGIX(input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12830) · [gl.xml:10669](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10669)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e03489b20be1a62f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeformationMap3dSGIX`](../../docs/core_catalog/bindings/image.lm2#L13712)

  **Форма вызова [`glDeformationMap3dSGIX`](../../docs/core_catalog/bindings/image.lm2#L13712):**

  ```lm2
  image\gpu\sdl\glDeformationMap3dSGIX(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_w1 input_w2 input_wstride input_worder input_points)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12828) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a116dde71c8b8b43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeformationMap3fSGIX`](../../docs/core_catalog/bindings/image.lm2#L19402)

  **Форма вызова [`glDeformationMap3fSGIX`](../../docs/core_catalog/bindings/image.lm2#L19402):**

  ```lm2
  image\gpu\sdl\glDeformationMap3fSGIX(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_w1 input_w2 input_wstride input_worder input_points)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12829) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_74e0b11ade6363e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1d`](../../docs/core_catalog/bindings/image.lm2#L4454)

  **Форма вызова [`glEvalCoord1d`](../../docs/core_catalog/bindings/image.lm2#L4454):**

  ```lm2
  image\gpu\sdl\glEvalCoord1d(input_u)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1424) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a64f8ac7be1306ed).

  **По теме:** [DevDocs: glEvalCoord1d](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord1d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L49534)

  **Форма вызова [`glEvalCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L49534):**

  ```lm2
  image\gpu\sdl\glEvalCoord1dv(input_u)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1427) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3c4fc845653dd07).

  **По теме:** [DevDocs: glEvalCoord1dv](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord1dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1f`](../../docs/core_catalog/bindings/image.lm2#L6677)

  **Форма вызова [`glEvalCoord1f`](../../docs/core_catalog/bindings/image.lm2#L6677):**

  ```lm2
  image\gpu\sdl\glEvalCoord1f(input_u)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1425) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ccb486a08f72e1d9).

  **По теме:** [DevDocs: glEvalCoord1f](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord1f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L49994)

  **Форма вызова [`glEvalCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L49994):**

  ```lm2
  image\gpu\sdl\glEvalCoord1fv(input_u)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1428) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b8cf0521d5d4cda6).

  **По теме:** [DevDocs: glEvalCoord1fv](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord1fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L5871)

  **Форма вызова [`glEvalCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L5871):**

  ```lm2
  image\gpu\sdl\glEvalCoord1xOES(input_u)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5569) · [gl.xml:11952](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11952)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de821ce8e34c66d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L49731)

  **Форма вызова [`glEvalCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L49731):**

  ```lm2
  image\gpu\sdl\glEvalCoord1xvOES(input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5570) · [gl.xml:11956](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11956)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f1e13d368ee1a55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2d`](../../docs/core_catalog/bindings/image.lm2#L4467)

  **Форма вызова [`glEvalCoord2d`](../../docs/core_catalog/bindings/image.lm2#L4467):**

  ```lm2
  image\gpu\sdl\glEvalCoord2d(input_u input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1430) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95aeb6079ae64946).

  **По теме:** [DevDocs: glEvalCoord2d](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord2d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L49540)

  **Форма вызова [`glEvalCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L49540):**

  ```lm2
  image\gpu\sdl\glEvalCoord2dv(input_u)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1433) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_68ed0921cbb5ca37).

  **По теме:** [DevDocs: glEvalCoord2dv](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord2dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2f`](../../docs/core_catalog/bindings/image.lm2#L6690)

  **Форма вызова [`glEvalCoord2f`](../../docs/core_catalog/bindings/image.lm2#L6690):**

  ```lm2
  image\gpu\sdl\glEvalCoord2f(input_u input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1431) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39e511e01d3a8f1b).

  **По теме:** [DevDocs: glEvalCoord2f](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord2f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L50000)

  **Форма вызова [`glEvalCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L50000):**

  ```lm2
  image\gpu\sdl\glEvalCoord2fv(input_u)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1434) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_afc0df96cf6af7b1).

  **По теме:** [DevDocs: glEvalCoord2fv](https://devdocs.io/opengl~2.1/glevalcoord.xml#glEvalCoord2fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L5882)

  **Форма вызова [`glEvalCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L5882):**

  ```lm2
  image\gpu\sdl\glEvalCoord2xOES(input_u input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5571) · [gl.xml:11982](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11982)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_921d1ce6127790d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L49736)

  **Форма вызова [`glEvalCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L49736):**

  ```lm2
  image\gpu\sdl\glEvalCoord2xvOES(input_coords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5572) · [gl.xml:11987](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11987)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3389d434f8c5978).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalMapsNV`](../../docs/core_catalog/bindings/image.lm2#L5383)

  **Форма вызова [`glEvalMapsNV`](../../docs/core_catalog/bindings/image.lm2#L5383):**

  ```lm2
  image\gpu\sdl\glEvalMapsNV(input_target input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10233) · [gl.xml:11991](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11991)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6ea2dda121efc4d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalMesh1`](../../docs/core_catalog/bindings/image.lm2#L20393)

  **Форма вызова [`glEvalMesh1`](../../docs/core_catalog/bindings/image.lm2#L20393):**

  ```lm2
  image\gpu\sdl\glEvalMesh1(input_mode input_i1 input_i2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1448) · [glEvalMesh.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalMesh.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb00eb7ca95eff01).

  **По теме:** [DevDocs: glEvalMesh1](https://devdocs.io/opengl~2.1/glevalmesh1.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalMesh2`](../../docs/core_catalog/bindings/image.lm2#L20517)

  **Форма вызова [`glEvalMesh2`](../../docs/core_catalog/bindings/image.lm2#L20517):**

  ```lm2
  image\gpu\sdl\glEvalMesh2(input_mode input_i1 input_i2 input_j1 input_j2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1450) · [glEvalMesh.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalMesh.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1dd2024079a2d94).

  **По теме:** [DevDocs: glEvalMesh2](https://devdocs.io/opengl~2.1/glevalmesh.xml#glEvalMesh2) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalPoint1`](../../docs/core_catalog/bindings/image.lm2#L7239)

  **Форма вызова [`glEvalPoint1`](../../docs/core_catalog/bindings/image.lm2#L7239):**

  ```lm2
  image\gpu\sdl\glEvalPoint1(input_i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1444) · [glEvalPoint.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalPoint.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a3df4d89ab5d012).

  **По теме:** [DevDocs: glEvalPoint1](https://devdocs.io/opengl~2.1/glevalpoint.xml#glEvalPoint1) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvalPoint2`](../../docs/core_catalog/bindings/image.lm2#L7250)

  **Форма вызова [`glEvalPoint2`](../../docs/core_catalog/bindings/image.lm2#L7250):**

  ```lm2
  image\gpu\sdl\glEvalPoint2(input_i input_j)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1446) · [glEvalPoint.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalPoint.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8ef124f9ea7a474).

  **По теме:** [DevDocs: glEvalPoint2](https://devdocs.io/opengl~2.1/glevalpoint2.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEvaluateDepthValuesARB`](../../docs/core_catalog/bindings/image.lm2#L48654)

  **Форма вызова [`glEvaluateDepthValuesARB`](../../docs/core_catalog/bindings/image.lm2#L48654):**

  ```lm2
  image\gpu\sdl\glEvaluateDepthValuesARB()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:4302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4302)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36934106ae02bb12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadIdentityDeformationMapSGIX`](../../docs/core_catalog/bindings/image.lm2#L3749)

  **Форма вызова [`glLoadIdentityDeformationMapSGIX`](../../docs/core_catalog/bindings/image.lm2#L3749):**

  ```lm2
  image\gpu\sdl\glLoadIdentityDeformationMapSGIX(input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12831) · [gl.xml:17344](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17344)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7772f3cdd009442).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap1d`](../../docs/core_catalog/bindings/image.lm2#L13782)

  оценщики

  **Форма вызова [`glMap1d`](../../docs/core_catalog/bindings/image.lm2#L13782):**

  ```lm2
  image\gpu\sdl\glMap1d(input_target input_u1 input_u2 input_stride input_order input_points)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1400) · [SDL_opengl.h:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1404)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fd658bc35d39cf6).

  **По теме:** [DevDocs: glMap1d](https://devdocs.io/opengl~2.1/glmap1.xml#glMap1d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap1f`](../../docs/core_catalog/bindings/image.lm2#L19471)

  **Форма вызова [`glMap1f`](../../docs/core_catalog/bindings/image.lm2#L19471):**

  ```lm2
  image\gpu\sdl\glMap1f(input_target input_u1 input_u2 input_stride input_order input_points)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1407) · [glMap1.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMap1.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3f66c8dfdfb521e).

  **По теме:** [DevDocs: glMap1f](https://devdocs.io/opengl~2.1/glmap1.xml#glMap1f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap1xOES`](../../docs/core_catalog/bindings/image.lm2#L18968)

  **Форма вызова [`glMap1xOES`](../../docs/core_catalog/bindings/image.lm2#L18968):**

  ```lm2
  image\gpu\sdl\glMap1xOES(input_target input_u1 input_u2 input_stride input_order input_points)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5585) · [gl.xml:17487](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17487)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43acdef80ecfc02b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap2d`](../../docs/core_catalog/bindings/image.lm2#L13754)

  **Форма вызова [`glMap2d`](../../docs/core_catalog/bindings/image.lm2#L13754):**

  ```lm2
  image\gpu\sdl\glMap2d(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1411) · [glMap2.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMap2.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1177683a7d49e711).

  **По теме:** [DevDocs: glMap2d](https://devdocs.io/opengl~2.1/glmap2.xml#glMap2d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap2f`](../../docs/core_catalog/bindings/image.lm2#L19444)

  **Форма вызова [`glMap2f`](../../docs/core_catalog/bindings/image.lm2#L19444):**

  ```lm2
  image\gpu\sdl\glMap2f(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1415) · [glMap2.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMap2.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84ea7c16661f6cd1).

  **По теме:** [DevDocs: glMap2f](https://devdocs.io/opengl~2.1/glmap2.xml#glMap2f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMap2xOES`](../../docs/core_catalog/bindings/image.lm2#L18996)

  **Форма вызова [`glMap2xOES`](../../docs/core_catalog/bindings/image.lm2#L18996):**

  ```lm2
  image\gpu\sdl\glMap2xOES(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5586) · [gl.xml:17524](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17524)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48d593ee93588f17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid1d`](../../docs/core_catalog/bindings/image.lm2#L28080)

  **Форма вызова [`glMapGrid1d`](../../docs/core_catalog/bindings/image.lm2#L28080):**

  ```lm2
  image\gpu\sdl\glMapGrid1d(input_un input_u1 input_u2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1436) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c52c6ea0b3023c5).

  **По теме:** [DevDocs: glMapGrid1d](https://devdocs.io/opengl~2.1/glmapgrid.xml#glMapGrid1d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid1f`](../../docs/core_catalog/bindings/image.lm2#L28462)

  **Форма вызова [`glMapGrid1f`](../../docs/core_catalog/bindings/image.lm2#L28462):**

  ```lm2
  image\gpu\sdl\glMapGrid1f(input_un input_u1 input_u2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1437) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_370815cd738862fb).

  **По теме:** [DevDocs: glMapGrid1f](https://devdocs.io/opengl~2.1/glmapgrid.xml#glMapGrid1f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid1xOES`](../../docs/core_catalog/bindings/image.lm2#L28392)

  **Форма вызова [`glMapGrid1xOES`](../../docs/core_catalog/bindings/image.lm2#L28392):**

  ```lm2
  image\gpu\sdl\glMapGrid1xOES(input_n input_u1 input_u2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5587) · [gl.xml:17596](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17596)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c05a79ab1bd0d505).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid2d`](../../docs/core_catalog/bindings/image.lm2#L28134)

  **Форма вызова [`glMapGrid2d`](../../docs/core_catalog/bindings/image.lm2#L28134):**

  ```lm2
  image\gpu\sdl\glMapGrid2d(input_un input_u1 input_u2 input_vn input_v1 input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1439) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_806237beadb61246).

  **По теме:** [DevDocs: glMapGrid2d](https://devdocs.io/opengl~2.1/glmapgrid.xml#glMapGrid2d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid2f`](../../docs/core_catalog/bindings/image.lm2#L28533)

  **Форма вызова [`glMapGrid2f`](../../docs/core_catalog/bindings/image.lm2#L28533):**

  ```lm2
  image\gpu\sdl\glMapGrid2f(input_un input_u1 input_u2 input_vn input_v1 input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1441) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edaf50311ce7efb5).

  **По теме:** [DevDocs: glMapGrid2f](https://devdocs.io/opengl~2.1/glmapgrid.xml#glMapGrid2f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapGrid2xOES`](../../docs/core_catalog/bindings/image.lm2#L28410)

  **Форма вызова [`glMapGrid2xOES`](../../docs/core_catalog/bindings/image.lm2#L28410):**

  ```lm2
  image\gpu\sdl\glMapGrid2xOES(input_n input_u1 input_u2 input_v1 input_v2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5588) · [gl.xml:17622](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b9d98255d71a9b4e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L18413)

  **Форма вызова [`glMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L18413):**

  ```lm2
  image\gpu\sdl\glMapParameterfvNV(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10227)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0214383baa1986c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L18591)

  **Форма вызова [`glMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L18591):**

  ```lm2
  image\gpu\sdl\glMapParameterivNV(input_target input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9263cf610b970f4a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPatchParameterfv`](../../docs/core_catalog/bindings/image.lm2#L27093)

  **Форма вызова [`glPatchParameterfv`](../../docs/core_catalog/bindings/image.lm2#L27093):**

  ```lm2
  image\gpu\sdl\glPatchParameterfv(input_pname input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2089) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_597336087d6d6c52).

  **По теме:** [DevDocs: glPatchParameterfv](https://devdocs.io/opengl~4/glpatchparameter.xhtml#glPatchParameterfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPatchParameteri`](../../docs/core_catalog/bindings/image.lm2#L19673)

  **Форма вызова [`glPatchParameteri`](../../docs/core_catalog/bindings/image.lm2#L19673):**

  ```lm2
  image\gpu\sdl\glPatchParameteri(input_pname input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2088) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7c9e1cb7fbd5ef8).

  **По теме:** [DevDocs: glPatchParameteri](https://devdocs.io/opengl~4/glpatchparameter.xhtml#glPatchParameteri) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPatchParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L19685)

  **Форма вызова [`glPatchParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L19685):**

  ```lm2
  image\gpu\sdl\glPatchParameteriEXT(input_pname input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:2096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2096) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_309c7cae4d7f8ae6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPatchParameteriOES`](../../docs/core_catalog/bindings/image.lm2#L19692)

  **Форма вызова [`glPatchParameteriOES`](../../docs/core_catalog/bindings/image.lm2#L19692):**

  ```lm2
  image\gpu\sdl\glPatchParameteriOES(input_pname input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L569) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ed481da0a19364b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReferencePlaneSGIX`](../../docs/core_catalog/bindings/image.lm2#L49492)

  **Форма вызова [`glReferencePlaneSGIX`](../../docs/core_catalog/bindings/image.lm2#L49492):**

  ```lm2
  image\gpu\sdl\glReferencePlaneSGIX(input_equation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12841) · [gl.xml:22492](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22492)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e4855ab9fd2d412f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTessellationFactorAMD`](../../docs/core_catalog/bindings/image.lm2#L6095)

  **Форма вызова [`glTessellationFactorAMD`](../../docs/core_catalog/bindings/image.lm2#L6095):**

  ```lm2
  image\gpu\sdl\glTessellationFactorAMD(input_factor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6104) · [gl.xml:23837](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23837)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f5969220804cdade).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTessellationModeAMD`](../../docs/core_catalog/bindings/image.lm2#L4997)

  **Форма вызова [`glTessellationModeAMD`](../../docs/core_catalog/bindings/image.lm2#L4997):**

  ```lm2
  image\gpu\sdl\glTessellationModeAMD(input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6105) · [gl.xml:23841](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23841)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1985da7e11d5948).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L24429)

  **Форма вызова [`glMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L24429):**

  ```lm2
  image\gpu\sdl\glMapControlPointsNV(input_target input_index input_type input_ustride input_vstride input_uorder input_vorder input_packed input_points)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10225) · [gl.xml:17570](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17570)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de052b7a76ee7a29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPNTrianglesfATI`](../../docs/core_catalog/bindings/image.lm2#L19033)

  **Форма вызова [`glPNTrianglesfATI`](../../docs/core_catalog/bindings/image.lm2#L19033):**

  ```lm2
  image\gpu\sdl\glPNTrianglesfATI(input_pname input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6559) · [gl.xml:19987](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19987)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ebe22bd0f8bdb6ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPNTrianglesiATI`](../../docs/core_catalog/bindings/image.lm2#L19578)

  **Форма вызова [`glPNTrianglesiATI`](../../docs/core_catalog/bindings/image.lm2#L19578):**

  ```lm2
  image\gpu\sdl\glPNTrianglesiATI(input_pname input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6558) · [gl.xml:19992](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19992)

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

- [`image\gpu\GDKResumeGPU`](../../docs/core_catalog/bindings/image.lm2#L49092)

  Вызовите этот метод, чтобы возобновить работу GPU на Xbox при получении события SDL_EVENT_WILL_ENTER_FOREGROUND.

  **Форма вызова [`SDL_GDKResumeGPU`](../../docs/core_catalog/bindings/image.lm2#L49092):**

  ```lm2
  image\gpu\sdl\GDKResumeGPU(input_device)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-68) · [SDL_gpu_d3d12.c:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2Fd3d12%2FSDL_gpu_d3d12.c&lang=ru#line-9695)

  Источник: [SDL_gpu.h:4615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4615) · [SDL_gpu.h:4628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4628)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f92ead9a2b6be6b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GDKResumeGPU](https://wiki.libsdl.org/SDL3/SDL_GDKResumeGPU) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBeginVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9644)

  **Форма вызова [`glBeginVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9644):**

  ```lm2
  image\gpu\sdl\glBeginVideoCaptureNV(input_video_capture_slot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12214) · [gl.xml:7509](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7509)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f630fc290c656502).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVideoCaptureStreamBufferNV`](../../docs/core_catalog/bindings/image.lm2#L42890)

  **Форма вызова [`glBindVideoCaptureStreamBufferNV`](../../docs/core_catalog/bindings/image.lm2#L42890):**

  ```lm2
  image\gpu\sdl\glBindVideoCaptureStreamBufferNV(input_video_capture_slot input_stream input_frame_region input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12215) · [gl.xml:7842](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7842)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e2d0006b8f44a15c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindVideoCaptureStreamTextureNV`](../../docs/core_catalog/bindings/image.lm2#L42804)

  **Форма вызова [`glBindVideoCaptureStreamTextureNV`](../../docs/core_catalog/bindings/image.lm2#L42804):**

  ```lm2
  image\gpu\sdl\glBindVideoCaptureStreamTextureNV(input_video_capture_slot input_stream input_frame_region input_target input_texture)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12216) · [gl.xml:7849](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7849)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_08f6fccffaf40760).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9649)

  **Форма вызова [`glEndVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9649):**

  ```lm2
  image\gpu\sdl\glEndVideoCaptureNV(input_video_capture_slot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12217) · [gl.xml:11928](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11928)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d28b86564184737).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoCaptureStreamdvNV`](../../docs/core_catalog/bindings/image.lm2#L42958)

  **Форма вызова [`glGetVideoCaptureStreamdvNV`](../../docs/core_catalog/bindings/image.lm2#L42958):**

  ```lm2
  image\gpu\sdl\glGetVideoCaptureStreamdvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12221) · [gl.xml:16167](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16167)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26a16c5c81dbe7da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoCaptureStreamfvNV`](../../docs/core_catalog/bindings/image.lm2#L42974)

  **Форма вызова [`glGetVideoCaptureStreamfvNV`](../../docs/core_catalog/bindings/image.lm2#L42974):**

  ```lm2
  image\gpu\sdl\glGetVideoCaptureStreamfvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12220) · [gl.xml:16174](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16c47323120a714f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoCaptureStreamivNV`](../../docs/core_catalog/bindings/image.lm2#L43064)

  **Форма вызова [`glGetVideoCaptureStreamivNV`](../../docs/core_catalog/bindings/image.lm2#L43064):**

  ```lm2
  image\gpu\sdl\glGetVideoCaptureStreamivNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12219) · [gl.xml:16181](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16181)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d103706ab2e3a7d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetVideoCaptureivNV`](../../docs/core_catalog/bindings/image.lm2#L36251)

  **Форма вызова [`glGetVideoCaptureivNV`](../../docs/core_catalog/bindings/image.lm2#L36251):**

  ```lm2
  image\gpu\sdl\glGetVideoCaptureivNV(input_video_capture_slot input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12218) · [gl.xml:16188](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16188)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_596952fed3b4c88c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLGPUInterlockNVX`](../../docs/core_catalog/bindings/image.lm2#L48684)

  **Форма вызова [`glLGPUInterlockNVX`](../../docs/core_catalog/bindings/image.lm2#L48684):**

  ```lm2
  image\gpu\sdl\glLGPUInterlockNVX()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:9832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9832)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f31bac6a537eefe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPresentFrameDualFillNV`](../../docs/core_catalog/bindings/image.lm2#L42585)

  **Форма вызова [`glPresentFrameDualFillNV`](../../docs/core_catalog/bindings/image.lm2#L42585):**

  ```lm2
  image\gpu\sdl\glPresentFrameDualFillNV(input_video_slot input_minPresentTime input_beginPresentTimeId input_presentDurationId input_type input_target0 input_fill0 input_target1 input_fill1 input_target2 input_fill2 input_target3 input_fill3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11163) · [gl.xml:20549](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20549)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1bf3eade1cbe7d42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPresentFrameKeyedNV`](../../docs/core_catalog/bindings/image.lm2#L42615)

  **Форма вызова [`glPresentFrameKeyedNV`](../../docs/core_catalog/bindings/image.lm2#L42615):**

  ```lm2
  image\gpu\sdl\glPresentFrameKeyedNV(input_video_slot input_minPresentTime input_beginPresentTimeId input_presentDurationId input_type input_target0 input_fill0 input_key0 input_target1 input_fill1 input_key1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11162) · [gl.xml:20565](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20565)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_adbbbea1a8f31ee1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUFiniNV`](../../docs/core_catalog/bindings/image.lm2#L48769)

  **Форма вызова [`glVDPAUFiniNV`](../../docs/core_catalog/bindings/image.lm2#L48769):**

  ```lm2
  image\gpu\sdl\glVDPAUFiniNV()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:11793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11793)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de8c53f7ce456197).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUGetSurfaceivNV`](../../docs/core_catalog/bindings/image.lm2#L45575)

  **Форма вызова [`glVDPAUGetSurfaceivNV`](../../docs/core_catalog/bindings/image.lm2#L45575):**

  ```lm2
  image\gpu\sdl\glVDPAUGetSurfaceivNV(input_surface input_pname input_count input_length input_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11798) · [gl.xml:26690](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26690)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f224222a19f86a19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUInitNV`](../../docs/core_catalog/bindings/image.lm2#L11108)

  **Форма вызова [`glVDPAUInitNV`](../../docs/core_catalog/bindings/image.lm2#L11108):**

  ```lm2
  image\gpu\sdl\glVDPAUInitNV(input_vdpDevice input_getProcAddress)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11792) · [gl.xml:26698](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26698)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a618296e64415b1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUIsSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9771)

  **Форма вызова [`glVDPAUIsSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9771):**

  ```lm2
  image\gpu\sdl\glVDPAUIsSurfaceNV(input_surface)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11796) · [gl.xml:26703](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26703)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a77e07970cf4a2de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUMapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L31626)

  **Форма вызова [`glVDPAUMapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L31626):**

  ```lm2
  image\gpu\sdl\glVDPAUMapSurfacesNV(input_numSurfaces input_surfaces)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11800) · [gl.xml:26707](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26707)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23f0a3f9162d6b80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAURegisterOutputSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L45719)

  **Форма вызова [`glVDPAURegisterOutputSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L45719):**

  ```lm2
  image\gpu\sdl\glVDPAURegisterOutputSurfaceNV(input_vdpSurface input_target input_numTextureNames input_textureNames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11795) · [gl.xml:26712](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26712)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_921974159bcf9c02).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAURegisterVideoSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L45727)

  **Форма вызова [`glVDPAURegisterVideoSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L45727):**

  ```lm2
  image\gpu\sdl\glVDPAURegisterVideoSurfaceNV(input_vdpSurface input_target input_numTextureNames input_textureNames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11794) · [gl.xml:26719](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26719)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ed1b24081ef312b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAURegisterVideoSurfaceWithPictureStructureNV`](../../docs/core_catalog/bindings/image.lm2#L45745)

  **Форма вызова [`glVDPAURegisterVideoSurfaceWithPictureStructureNV`](../../docs/core_catalog/bindings/image.lm2#L45745):**

  ```lm2
  image\gpu\sdl\glVDPAURegisterVideoSurfaceWithPictureStructureNV(input_vdpSurface input_target input_numTextureNames input_textureNames input_isFrameStructure)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11809) · [gl.xml:26726](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26726)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5756ee2dc0440ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUSurfaceAccessNV`](../../docs/core_catalog/bindings/image.lm2#L45557)

  **Форма вызова [`glVDPAUSurfaceAccessNV`](../../docs/core_catalog/bindings/image.lm2#L45557):**

  ```lm2
  image\gpu\sdl\glVDPAUSurfaceAccessNV(input_surface input_access)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11799) · [gl.xml:26734](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26734)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_10297b55f3d7489d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUUnmapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L31615)

  **Форма вызова [`glVDPAUUnmapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L31615):**

  ```lm2
  image\gpu\sdl\glVDPAUUnmapSurfacesNV(input_numSurface input_surfaces)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11801) · [gl.xml:26739](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26739)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1658335ed553f7b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVDPAUUnregisterSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9780)

  **Форма вызова [`glVDPAUUnregisterSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9780):**

  ```lm2
  image\gpu\sdl\glVDPAUUnregisterSurfaceNV(input_surface)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11797) · [gl.xml:26744](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26744)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd942aff28090087).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L44488)

  **Форма вызова [`glVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L44488):**

  ```lm2
  image\gpu\sdl\glVideoCaptureNV(input_video_capture_slot input_sequence_num input_capture_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12222) · [gl.xml:29123](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29123)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_62a8993278f72345).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVideoCaptureStreamParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L43149)

  **Форма вызова [`glVideoCaptureStreamParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L43149):**

  ```lm2
  image\gpu\sdl\glVideoCaptureStreamParameterdvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12225) · [gl.xml:29129](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29129)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c47d1d30736bad3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVideoCaptureStreamParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L43180)

  **Форма вызова [`glVideoCaptureStreamParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L43180):**

  ```lm2
  image\gpu\sdl\glVideoCaptureStreamParameterfvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12224) · [gl.xml:29136](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29136)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1aee80803b91f7cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVideoCaptureStreamParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L43196)

  **Форма вызова [`glVideoCaptureStreamParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L43196):**

  ```lm2
  image\gpu\sdl\glVideoCaptureStreamParameterivNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12223) · [gl.xml:29143](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29143)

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

- [`image\gpu\glDeleteNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L26097)

  **Форма вызова [`glDeleteNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L26097):**

  ```lm2
  image\gpu\sdl\glDeleteNamesAMD(input_identifier input_num input_names)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5934) · [gl.xml:10780](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10780)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dfe57c8e8cdacd75).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L25890)

  **Форма вызова [`glGenNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L25890):**

  ```lm2
  image\gpu\sdl\glGenNamesAMD(input_identifier input_num input_names)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5933) · [gl.xml:12870](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12870)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8314ba36fd3884be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenSymbolsEXT`](../../docs/core_catalog/bindings/image.lm2#L14247)

  **Форма вызова [`glGenSymbolsEXT`](../../docs/core_catalog/bindings/image.lm2#L14247):**

  ```lm2
  image\gpu\sdl\glGenSymbolsEXT(input_datatype input_storagetype input_range input_components)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9297) · [gl.xml:12963](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12963)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_259285efcd54df8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInitNames`](../../docs/core_catalog/bindings/image.lm2#L48797)

  **Форма вызова [`glInitNames`](../../docs/core_catalog/bindings/image.lm2#L48797):**

  ```lm2
  image\gpu\sdl\glInitNames()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl.h:1476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1476)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a36e2730e8c747b1).

  **По теме:** [DevDocs: glInitNames](https://devdocs.io/opengl~2.1/glinitnames.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLoadName`](../../docs/core_catalog/bindings/image.lm2#L8989)

  **Форма вызова [`glLoadName`](../../docs/core_catalog/bindings/image.lm2#L8989):**

  ```lm2
  image\gpu\sdl\glLoadName(input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1478) · [glLoadName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadName.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0386971c6f83ca3e).

  **По теме:** [DevDocs: glLoadName](https://devdocs.io/opengl~2.1/glloadname.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPassThrough`](../../docs/core_catalog/bindings/image.lm2#L6654)

  **Форма вызова [`glPassThrough`](../../docs/core_catalog/bindings/image.lm2#L6654):**

  ```lm2
  image\gpu\sdl\glPassThrough(input_token)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1472) · [glPassThrough.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPassThrough.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53cf5e0798c18dcf).

  **По теме:** [DevDocs: glPassThrough](https://devdocs.io/opengl~2.1/glpassthrough.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPassThroughxOES`](../../docs/core_catalog/bindings/image.lm2#L5862)

  **Форма вызова [`glPassThroughxOES`](../../docs/core_catalog/bindings/image.lm2#L5862):**

  ```lm2
  image\gpu\sdl\glPassThroughxOES(input_token)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5598) · [gl.xml:20008](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20008)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87fc61a731f458a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPopName`](../../docs/core_catalog/bindings/image.lm2#L48823)

  **Форма вызова [`glPopName`](../../docs/core_catalog/bindings/image.lm2#L48823):**

  ```lm2
  image\gpu\sdl\glPopName()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl.h:1482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1482)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_85f990fdf8dfbbf7).

  **По теме:** [DevDocs: glPopName](https://devdocs.io/opengl~2.1/glpopname.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPushName`](../../docs/core_catalog/bindings/image.lm2#L8994)

  **Форма вызова [`glPushName`](../../docs/core_catalog/bindings/image.lm2#L8994):**

  ```lm2
  image\gpu\sdl\glPushName(input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1480) · [glPushName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPushName.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_885dea56f973d072).

  **По теме:** [DevDocs: glPushName](https://devdocs.io/opengl~2.1/glpushname.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderMode`](../../docs/core_catalog/bindings/image.lm2#L4942)

  **Форма вызова [`glRenderMode`](../../docs/core_catalog/bindings/image.lm2#L4942):**

  ```lm2
  image\gpu\sdl\glRenderMode(input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L866) · [glRenderMode.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRenderMode.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff9de020440cf6a6).

  **По теме:** [DevDocs: glRenderMode](https://devdocs.io/opengl~2.1/glrendermode.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSelectBuffer`](../../docs/core_catalog/bindings/image.lm2#L31000)

  **Форма вызова [`glSelectBuffer`](../../docs/core_catalog/bindings/image.lm2#L31000):**

  ```lm2
  image\gpu\sdl\glSelectBuffer(input_size input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl.h:1474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1474) · [glSelectBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSelectBuffer.xml)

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

- [`image\gpu\sdtx_canvas`](../../docs/core_catalog/bindings/image.lm2#L57387)

  установить новый размер виртуального холста в пикселях экрана

  **Форма вызова [`sdtx_canvas`](../../docs/core_catalog/bindings/image.lm2#L57387):**

  ```lm2
  image\gpu\sokol\sdtx_canvas(input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4522)

  Источник: [sokol_debugtext.h:727](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L727) · [sokol_debugtext.h:728](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L728)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1b243b73f44475aa).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color1i`](../../docs/core_catalog/bindings/image.lm2#L61806)

  **Форма вызова [`sdtx_color1i`](../../docs/core_catalog/bindings/image.lm2#L61806):**

  ```lm2
  image\gpu\sokol\sdtx_color1i(input_rgba)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4649)

  Источник: [sokol_debugtext.h:748](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L748)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5ad1044ab21486a2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color3b`](../../docs/core_catalog/bindings/image.lm2#L61892)

  установить текущий цвет текста

  **Форма вызова [`sdtx_color3b`](../../docs/core_catalog/bindings/image.lm2#L61892):**

  ```lm2
  image\gpu\sokol\sdtx_color3b(input_r input_g input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4617)

  Источник: [sokol_debugtext.h:743](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L743) · [sokol_debugtext.h:744](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L744)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6bec9442227d3dbe).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color3f`](../../docs/core_catalog/bindings/image.lm2#L57311)

  **Форма вызова [`sdtx_color3f`](../../docs/core_catalog/bindings/image.lm2#L57311):**

  ```lm2
  image\gpu\sokol\sdtx_color3f(input_r input_g input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4625)

  Источник: [sokol_debugtext.h:745](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L745)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0a9c2a9e3046e7b7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color4b`](../../docs/core_catalog/bindings/image.lm2#L61951)

  **Форма вызова [`sdtx_color4b`](../../docs/core_catalog/bindings/image.lm2#L61951):**

  ```lm2
  image\gpu\sokol\sdtx_color4b(input_r input_g input_b input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4633)

  Источник: [sokol_debugtext.h:746](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L746)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5f0110e15f8740ae).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_color4f`](../../docs/core_catalog/bindings/image.lm2#L57348)

  **Форма вызова [`sdtx_color4f`](../../docs/core_catalog/bindings/image.lm2#L57348):**

  ```lm2
  image\gpu\sokol\sdtx_color4f(input_r input_g input_b input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4641)

  Источник: [sokol_debugtext.h:747](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L747)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1f90e5c76e116490).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_context_draw`](../../docs/core_catalog/bindings/image.lm2#L60196)

  **Форма вызова [`sdtx_context_draw`](../../docs/core_catalog/bindings/image.lm2#L60196):**

  ```lm2
  image\gpu\sokol\sdtx_context_draw(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4731)

  Источник: [sokol_debugtext.h:717](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L717)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9d159c9f4d3865db).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L58453)

  **Форма вызова [`sdtx_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L58453):**

  ```lm2
  image\gpu\sokol\sdtx_context_draw_layer(input_ctx input_layer_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4747)

  Источник: [sokol_debugtext.h:719](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L719) · [sokol_debugtext.h:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L719)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_978a90d1e255b643).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_crlf`](../../docs/core_catalog/bindings/image.lm2#L59397)

  **Форма вызова [`sdtx_crlf`](../../docs/core_catalog/bindings/image.lm2#L59397):**

  ```lm2
  image\gpu\sokol\sdtx_crlf()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_debugtext.h:4608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4608)

  Источник: [sokol_debugtext.h:741](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L741)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_dc4c2b0a6d97fb84).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_default_context`](../../docs/core_catalog/bindings/image.lm2#L59127)

  **Форма вызова [`sdtx_default_context`](../../docs/core_catalog/bindings/image.lm2#L59127):**

  ```lm2
  image\gpu\sokol\sdtx_default_context()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_debugtext.h:4501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4501)

  Источник: [sokol_debugtext.h:713](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L713)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_589bfb39595d12d6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L60201)

  **Форма вызова [`sdtx_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L60201):**

  ```lm2
  image\gpu\sokol\sdtx_destroy_context(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4473)

  Источник: [sokol_debugtext.h:710](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L710)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d1b7aaddb5dce3ca).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_draw`](../../docs/core_catalog/bindings/image.lm2#L59403)

  function рисования (вызов внутри прохода рендеринга sokol-gfx)

  **Форма вызова [`sdtx_draw`](../../docs/core_catalog/bindings/image.lm2#L59403):**

  ```lm2
  image\gpu\sokol\sdtx_draw()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_debugtext.h:4723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4723)

  Источник: [sokol_debugtext.h:715](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L715) · [sokol_debugtext.h:716](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L716)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c338f542c7e21e39).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L57720)

  **Форма вызова [`sdtx_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L57720):**

  ```lm2
  image\gpu\sokol\sdtx_draw_layer(input_layer_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4739)

  Источник: [sokol_debugtext.h:718](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L718) · [sokol_debugtext.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L718)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_15b06f2fd6ab3c66).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font`](../../docs/core_catalog/bindings/image.lm2#L57680)

  переключиться на другой шрифт

  **Форма вызова [`sdtx_font`](../../docs/core_catalog/bindings/image.lm2#L57680):**

  ```lm2
  image\gpu\sokol\sdtx_font(input_font_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4513)

  Источник: [sokol_debugtext.h:724](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L724) · [sokol_debugtext.h:725](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L725)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ef0e67f19d58f34e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_c64`](../../docs/core_catalog/bindings/image.lm2#L59140)

  **Форма вызова [`sdtx_font_c64`](../../docs/core_catalog/bindings/image.lm2#L59140):**

  ```lm2
  image\gpu\sokol\sdtx_font_c64()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_debugtext.h:4451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4451)

  Источник: [sokol_debugtext.h:705](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L705)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9750597071322422).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_cpc`](../../docs/core_catalog/bindings/image.lm2#L59145)

  **Форма вызова [`sdtx_font_cpc`](../../docs/core_catalog/bindings/image.lm2#L59145):**

  ```lm2
  image\gpu\sokol\sdtx_font_cpc()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_debugtext.h:4446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4446)

  Источник: [sokol_debugtext.h:704](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L704)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ad2b724a0d363f6e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_kc853`](../../docs/core_catalog/bindings/image.lm2#L59151)

  встроенные данные шрифта (используйте для заполнения sdtx_desc.font[])

  **Форма вызова [`sdtx_font_kc853`](../../docs/core_catalog/bindings/image.lm2#L59151):**

  ```lm2
  image\gpu\sokol\sdtx_font_kc853()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_debugtext.h:4431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4431)

  Источник: [sokol_debugtext.h:700](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L700) · [sokol_debugtext.h:701](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L701)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1c124ff15efc715e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_kc854`](../../docs/core_catalog/bindings/image.lm2#L59156)

  **Форма вызова [`sdtx_font_kc854`](../../docs/core_catalog/bindings/image.lm2#L59156):**

  ```lm2
  image\gpu\sokol\sdtx_font_kc854()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_debugtext.h:4436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4436)

  Источник: [sokol_debugtext.h:702](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L702)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a95e7f4998967af1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_oric`](../../docs/core_catalog/bindings/image.lm2#L59161)

  **Форма вызова [`sdtx_font_oric`](../../docs/core_catalog/bindings/image.lm2#L59161):**

  ```lm2
  image\gpu\sokol\sdtx_font_oric()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_debugtext.h:4456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4456)

  Источник: [sokol_debugtext.h:706](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L706)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2310b78e995a933e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_font_z1013`](../../docs/core_catalog/bindings/image.lm2#L59166)

  **Форма вызова [`sdtx_font_z1013`](../../docs/core_catalog/bindings/image.lm2#L59166):**

  ```lm2
  image\gpu\sokol\sdtx_font_z1013()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_debugtext.h:4441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4441)

  Источник: [sokol_debugtext.h:703](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L703)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_18148aed3c977434).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_get_cleared_fmt_buffer`](../../docs/core_catalog/bindings/image.lm2#L59175)

  Помощник по binding языка: получить внутренний buffer format printf

  **Форма вызова [`sdtx_get_cleared_fmt_buffer`](../../docs/core_catalog/bindings/image.lm2#L59175):**

  ```lm2
  image\gpu\sokol\sdtx_get_cleared_fmt_buffer()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_debugtext.h:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4713)

  Источник: [sokol_debugtext.h:757](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L757) · [sokol_debugtext.h:758](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L758)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f5daf4dc9ed8cedf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_get_context`](../../docs/core_catalog/bindings/image.lm2#L59132)

  **Форма вызова [`sdtx_get_context`](../../docs/core_catalog/bindings/image.lm2#L59132):**

  ```lm2
  image\gpu\sokol\sdtx_get_context()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_debugtext.h:4496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4496)

  Источник: [sokol_debugtext.h:712](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L712)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_eed6e1cce0f2ccae).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_home`](../../docs/core_catalog/bindings/image.lm2#L59409)

  function перемещения курсора (относительно начала координат в символьной сетке)

  **Форма вызова [`sdtx_home`](../../docs/core_catalog/bindings/image.lm2#L59409):**

  ```lm2
  image\gpu\sokol\sdtx_home()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_debugtext.h:4549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4549)

  Источник: [sokol_debugtext.h:733](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L733) · [sokol_debugtext.h:734](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L734)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_093d3a6c6fa8a54a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_layer`](../../docs/core_catalog/bindings/image.lm2#L57726)

  переключить слой рендеринга

  **Форма вызова [`sdtx_layer`](../../docs/core_catalog/bindings/image.lm2#L57726):**

  ```lm2
  image\gpu\sokol\sdtx_layer(input_layer_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4505)

  Источник: [sokol_debugtext.h:721](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L721) · [sokol_debugtext.h:722](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L722)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a201bc2aea883220).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_make_context`](../../docs/core_catalog/bindings/image.lm2#L59666)

  контекстные function

  **Форма вызова [`sdtx_make_context`](../../docs/core_catalog/bindings/image.lm2#L59666):**

  ```lm2
  image\gpu\sokol\sdtx_make_context(input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4461)

  Источник: [sokol_debugtext.h:708](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L708) · [sokol_debugtext.h:709](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L709)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_61786012798584d1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_move`](../../docs/core_catalog/bindings/image.lm2#L57195)

  **Форма вызова [`sdtx_move`](../../docs/core_catalog/bindings/image.lm2#L57195):**

  ```lm2
  image\gpu\sokol\sdtx_move(input_dx input_dy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4583)

  Источник: [sokol_debugtext.h:738](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L738) · [sokol_debugtext.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L738)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5772101e93494b4b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_move_x`](../../docs/core_catalog/bindings/image.lm2#L57203)

  **Форма вызова [`sdtx_move_x`](../../docs/core_catalog/bindings/image.lm2#L57203):**

  ```lm2
  image\gpu\sokol\sdtx_move_x(input_dx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4592)

  Источник: [sokol_debugtext.h:739](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L739) · [sokol_debugtext.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_201be948beb789c9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_move_y`](../../docs/core_catalog/bindings/image.lm2#L57211)

  **Форма вызова [`sdtx_move_y`](../../docs/core_catalog/bindings/image.lm2#L57211):**

  ```lm2
  image\gpu\sokol\sdtx_move_y(input_dy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4600)

  Источник: [sokol_debugtext.h:740](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L740) · [sokol_debugtext.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L740)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8ab59d57a4895e3a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_origin`](../../docs/core_catalog/bindings/image.lm2#L57406)

  установить новое начало координат в сетке символов

  **Форма вызова [`sdtx_origin`](../../docs/core_catalog/bindings/image.lm2#L57406):**

  ```lm2
  image\gpu\sokol\sdtx_origin(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4540)

  Источник: [sokol_debugtext.h:730](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L730) · [sokol_debugtext.h:731](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L731)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_203dc6b697e9ade7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_pos`](../../docs/core_catalog/bindings/image.lm2#L57412)

  **Форма вызова [`sdtx_pos`](../../docs/core_catalog/bindings/image.lm2#L57412):**

  ```lm2
  image\gpu\sokol\sdtx_pos(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4558)

  Источник: [sokol_debugtext.h:735](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L735)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_644b59e63d606722).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_pos_x`](../../docs/core_catalog/bindings/image.lm2#L57395)

  **Форма вызова [`sdtx_pos_x`](../../docs/core_catalog/bindings/image.lm2#L57395):**

  ```lm2
  image\gpu\sokol\sdtx_pos_x(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4567)

  Источник: [sokol_debugtext.h:736](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L736)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1908f83534139a83).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_pos_y`](../../docs/core_catalog/bindings/image.lm2#L57642)

  **Форма вызова [`sdtx_pos_y`](../../docs/core_catalog/bindings/image.lm2#L57642):**

  ```lm2
  image\gpu\sokol\sdtx_pos_y(input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4575)

  Источник: [sokol_debugtext.h:737](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L737)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7eb3a91df056ef72).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_printf`](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3f19a11d23165678)

  **Форма вызова `sdtx_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [sokol_debugtext.h:4700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4700)

  Источник: [sokol_debugtext.h:754](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L754)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3f19a11d23165678).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_putc`](../../docs/core_catalog/bindings/image.lm2#L56603)

  рендеринг текста

  **Форма вызова [`sdtx_putc`](../../docs/core_catalog/bindings/image.lm2#L56603):**

  ```lm2
  image\gpu\sokol\sdtx_putc(input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4657)

  Источник: [sokol_debugtext.h:750](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L750) · [sokol_debugtext.h:751](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L751)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0636c408909c897a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_putr`](../../docs/core_catalog/bindings/image.lm2#L57759)

  **Форма вызова [`sdtx_putr`](../../docs/core_catalog/bindings/image.lm2#L57759):**

  ```lm2
  image\gpu\sokol\sdtx_putr(input_str input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4676)

  Источник: [sokol_debugtext.h:753](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L753) · [sokol_debugtext.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L753)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_96a532c193633905).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_puts`](../../docs/core_catalog/bindings/image.lm2#L56692)

  **Форма вызова [`sdtx_puts`](../../docs/core_catalog/bindings/image.lm2#L56692):**

  ```lm2
  image\gpu\sokol\sdtx_puts(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4665)

  Источник: [sokol_debugtext.h:752](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L752)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0649b9dc2dca3ce5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_set_context`](../../docs/core_catalog/bindings/image.lm2#L60206)

  **Форма вызова [`sdtx_set_context`](../../docs/core_catalog/bindings/image.lm2#L60206):**

  ```lm2
  image\gpu\sokol\sdtx_set_context(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4485)

  Источник: [sokol_debugtext.h:711](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L711)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bf10a822c4e5deec).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_setup`](../../docs/core_catalog/bindings/image.lm2#L59676)

  инициализация/выключение

  **Форма вызова [`sdtx_setup`](../../docs/core_catalog/bindings/image.lm2#L59676):**

  ```lm2
  image\gpu\sokol\sdtx_setup(input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4408)

  Источник: [sokol_debugtext.h:696](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L696) · [sokol_debugtext.h:697](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L697)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3a78e512e288d930).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_shutdown`](../../docs/core_catalog/bindings/image.lm2#L59414)

  **Форма вызова [`sdtx_shutdown`](../../docs/core_catalog/bindings/image.lm2#L59414):**

  ```lm2
  image\gpu\sokol\sdtx_shutdown()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_debugtext.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4420)

  Источник: [sokol_debugtext.h:698](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L698)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7dd2b9d55b20b83a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sdtx_vprintf`](../../docs/core_catalog/bindings/image.lm2#L57794)

  **Форма вызова [`sdtx_vprintf`](../../docs/core_catalog/bindings/image.lm2#L57794):**

  ```lm2
  image\gpu\sokol\sdtx_vprintf(input_fmt input_args)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_debugtext.h:4690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4690)

  Источник: [sokol_debugtext.h:755](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_debugtext.h#L755)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fe3196d5d07f52ad).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

<a id="purpose-timing"></a>
## Время и счётчики кадров

Счётчики времени измеряют интервалы, а сведения о кадрах помогают связать их с циклом приложения. Сохраните два отсчёта одной шкалы и преобразуйте их разность в нужную единицу времени.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ticks`, `start_ticks`, `old_ticks`, `new_ticks`, `frame_ticks`, `last_time` | Значения таймера: начало/конец интервала, длительность кадра или сохранённый предыдущий момент. Разность ticks переводится в выбранные единицы соответствующим методом. |

- [`image\gpu\stm_diff`](../../docs/core_catalog/bindings/image.lm2#L61832)

  **Форма вызова [`stm_diff`](../../docs/core_catalog/bindings/image.lm2#L61832):**

  ```lm2
  image\gpu\sokol\stm_diff(input_new_ticks input_old_ticks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_time.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-250)

  Источник: [sokol_time.h:130](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L130) · [sokol_time.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_92a4a1aa930f5163).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_laptime`](../../docs/core_catalog/bindings/image.lm2#L60039)

  **Форма вызова [`stm_laptime`](../../docs/core_catalog/bindings/image.lm2#L60039):**

  ```lm2
  image\gpu\sokol\stm_laptime(input_last_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_time.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-263)

  Источник: [sokol_time.h:132](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L132) · [sokol_time.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_766ba63b960c2ded).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_ms`](../../docs/core_catalog/bindings/image.lm2#L61850)

  **Форма вызова [`stm_ms`](../../docs/core_catalog/bindings/image.lm2#L61850):**

  ```lm2
  image\gpu\sokol\stm_ms(input_ticks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_time.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-307)

  Источник: [sokol_time.h:135](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L135) · [sokol_time.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_eccd8e7cba61f777).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_now`](../../docs/core_catalog/bindings/image.lm2#L59348)

  **Форма вызова [`stm_now`](../../docs/core_catalog/bindings/image.lm2#L59348):**

  ```lm2
  image\gpu\sokol\stm_now()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_time.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-229)

  Источник: [sokol_time.h:129](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c8173e9ca0ee1262).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_ns`](../../docs/core_catalog/bindings/image.lm2#L61855)

  **Форма вызова [`stm_ns`](../../docs/core_catalog/bindings/image.lm2#L61855):**

  ```lm2
  image\gpu\sokol\stm_ns(input_ticks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_time.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-315)

  Источник: [sokol_time.h:137](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L137) · [sokol_time.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9a4884222a1a3e19).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_round_to_common_refresh_rate`](../../docs/core_catalog/bindings/image.lm2#L61821)

  **Форма вызова [`stm_round_to_common_refresh_rate`](../../docs/core_catalog/bindings/image.lm2#L61821):**

  ```lm2
  image\gpu\sokol\stm_round_to_common_refresh_rate(input_frame_ticks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_time.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-289)

  Источник: [sokol_time.h:133](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L133) · [sokol_time.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9f09852af8c33a50).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_sec`](../../docs/core_catalog/bindings/image.lm2#L61860)

  **Форма вызова [`stm_sec`](../../docs/core_catalog/bindings/image.lm2#L61860):**

  ```lm2
  image\gpu\sokol\stm_sec(input_ticks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_time.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-303)

  Источник: [sokol_time.h:134](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L134) · [sokol_time.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_73339a629a394836).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_setup`](../../docs/core_catalog/bindings/image.lm2#L59583)

  **Форма вызова [`stm_setup`](../../docs/core_catalog/bindings/image.lm2#L59583):**

  ```lm2
  image\gpu\sokol\stm_setup()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_time.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-211)

  Источник: [sokol_time.h:128](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b78c514d2e08d6aa).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_since`](../../docs/core_catalog/bindings/image.lm2#L61841)

  **Форма вызова [`stm_since`](../../docs/core_catalog/bindings/image.lm2#L61841):**

  ```lm2
  image\gpu\sokol\stm_since(input_start_ticks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_time.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-259)

  Источник: [sokol_time.h:131](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L131) · [sokol_time.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_aa3bf4e26801c1a4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\stm_us`](../../docs/core_catalog/bindings/image.lm2#L61865)

  **Форма вызова [`stm_us`](../../docs/core_catalog/bindings/image.lm2#L61865):**

  ```lm2
  image\gpu\sokol\stm_us(input_ticks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_time.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-311)

  Источник: [sokol_time.h:136](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_time.h#L136) · [sokol_time.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L136)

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

- [`image\gpu\sargs_boolean`](../../docs/core_catalog/bindings/image.lm2#L56646)

  вернуть true, если значение ключа равно "true", "yes", "on"  или существующий ключ не имеет значения

  **Форма вызова [`sargs_boolean`](../../docs/core_catalog/bindings/image.lm2#L56646):**

  ```lm2
  image\gpu\sokol\sargs_boolean(input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_args.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-842)

  Источник: [sokol_args.h:350](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L350) · [sokol_args.h:351](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fe8abf2eb106b130).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_equals`](../../docs/core_catalog/bindings/image.lm2#L56664)

  вернуть true, если val arg соответствует значению, связанному с ключом

  **Форма вызова [`sargs_equals`](../../docs/core_catalog/bindings/image.lm2#L56664):**

  ```lm2
  image\gpu\sokol\sargs_equals(input_key input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_args.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-837)

  Источник: [sokol_args.h:348](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L348) · [sokol_args.h:349](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_dee5fc551c304078).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_exists`](../../docs/core_catalog/bindings/image.lm2#L56652)

  проверить, существует ли argument по имени ключа

  **Форма вызова [`sargs_exists`](../../docs/core_catalog/bindings/image.lm2#L56652):**

  ```lm2
  image\gpu\sokol\sargs_exists(input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_args.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-811)

  Источник: [sokol_args.h:342](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L342) · [sokol_args.h:343](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_994190245292b1f9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_find`](../../docs/core_catalog/bindings/image.lm2#L56636)

  получить index аргумента по имени ключа, вернуть -1, если он не существует

  **Форма вызова [`sargs_find`](../../docs/core_catalog/bindings/image.lm2#L56636):**

  ```lm2
  image\gpu\sokol\sargs_find(input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_args.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-776)

  Источник: [sokol_args.h:352](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L352) · [sokol_args.h:353](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L353)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d63dee681f910296).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_isvalid`](../../docs/core_catalog/bindings/image.lm2#L59043)

  true между sargs_setup() и sargs_shutdown()

  **Форма вызова [`sargs_isvalid`](../../docs/core_catalog/bindings/image.lm2#L59043):**

  ```lm2
  image\gpu\sokol\sargs_isvalid()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_args.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-772)

  Источник: [sokol_args.h:340](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L340) · [sokol_args.h:341](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_222b6bf6e6ff7fc2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_key_at`](../../docs/core_catalog/bindings/image.lm2#L57696)

  получить ключевое имя argument по index или пустую string

  **Форма вызова [`sargs_key_at`](../../docs/core_catalog/bindings/image.lm2#L57696):**

  ```lm2
  image\gpu\sokol\sargs_key_at(input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_args.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-791)

  Источник: [sokol_args.h:356](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L356) · [sokol_args.h:357](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7230a82a34f47566).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_num_args`](../../docs/core_catalog/bindings/image.lm2#L58969)

  получить количество проанализированных argument

  **Форма вызова [`sargs_num_args`](../../docs/core_catalog/bindings/image.lm2#L58969):**

  ```lm2
  image\gpu\sokol\sargs_num_args()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_args.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-786)

  Источник: [sokol_args.h:354](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L354) · [sokol_args.h:355](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e48bd3f1f2923583).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_setup`](../../docs/core_catalog/bindings/image.lm2#L59634)

  настройка сокол-args

  **Форма вызова [`sargs_setup`](../../docs/core_catalog/bindings/image.lm2#L59634):**

  ```lm2
  image\gpu\sokol\sargs_setup(input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_args.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-737)

  Источник: [sokol_args.h:336](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L336) · [sokol_args.h:337](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2571d1b93ea694fe).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_shutdown`](../../docs/core_catalog/bindings/image.lm2#L59386)

  завершение работы sokol-args

  **Форма вызова [`sargs_shutdown`](../../docs/core_catalog/bindings/image.lm2#L59386):**

  ```lm2
  image\gpu\sokol\sargs_shutdown()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [sokol_args.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-759)

  Источник: [sokol_args.h:338](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L338) · [sokol_args.h:339](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L339)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bbb9f8b48e5a2bb7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_value`](../../docs/core_catalog/bindings/image.lm2#L56614)

  получить значение по имени ключа, вернуть пустую string, если ключ не существует или существующий ключ не имеет значения

  **Форма вызова [`sargs_value`](../../docs/core_catalog/bindings/image.lm2#L56614):**

  ```lm2
  image\gpu\sokol\sargs_value(input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_args.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-816)

  Источник: [sokol_args.h:344](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L344) · [sokol_args.h:345](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b586ff9c91aedc3c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_value_at`](../../docs/core_catalog/bindings/image.lm2#L57702)

  получить string значения argument по index или пустую string

  **Форма вызова [`sargs_value_at`](../../docs/core_catalog/bindings/image.lm2#L57702):**

  ```lm2
  image\gpu\sokol\sargs_value_at(input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_args.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-801)

  Источник: [sokol_args.h:358](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L358) · [sokol_args.h:359](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L359)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bd98e08bf3880ac4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sargs_value_def`](../../docs/core_catalog/bindings/image.lm2#L56626)

  получить значение по имени ключа, вернуть значение по умолчанию, если ключ не существует или не имеет значения

  **Форма вызова [`sargs_value_def`](../../docs/core_catalog/bindings/image.lm2#L56626):**

  ```lm2
  image\gpu\sokol\sargs_value_def(input_key input_def)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sokol_args.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-821)

  Источник: [sokol_args.h:346](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L346) · [sokol_args.h:347](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_args.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f89beab4a60f10ac).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

<a id="example-capi_e48bd3f1f2923583"></a>
### Пример: `image\gpu\sargs_num_args`

Подсчёт двух переданных пар ключ/значение: alpha=1 и beta=2.

```lm2
Examples:
    usage:
        return: int
        run:
            return: image\gpu\sargs_num_args()
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_graphics_sokol\Examples\usage\run()
```

Условия этого примера:

- Build and admit SOKOL_ARGS_IMPL, initialize one isolated sargs instance with argc=3 and argv=["lmx-test","alpha=1","beta=2"], then shut it down after the call.
- For this exact count use a native host, or a web fixture with an empty URL query; additional URL arguments change the result.

Проверка ожидает нативный результат: `2`.

[Пример LMX](../../docs/core_catalog/bindings/graphics_sokol.help.lm2#L43) · [Проверка LMX](../../docs/core_catalog/bindings/graphics_sokol.help.lm2#L55)

Статус исполнения проверок: `NOT_RUN`.
