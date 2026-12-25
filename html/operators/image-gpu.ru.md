# Графика и GPU

Графика и GPU — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image.gpu`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image.gpu\sfetch_bind_buffer`](../../docs/core_catalog/bindings/image.lm2#L55342)

  привязать buffer данных к запросу (запрос в настоящее время не должен иметь привязки к buffer, должен вызываться из callback ответа

  **Форма вызова [`sfetch_bind_buffer`](../../docs/core_catalog/bindings/image.lm2#L55342):**

  ```lm2
  image.gpu\sokol\sfetch_bind_buffer(input_h input_buffer)
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2748) · [LMX adapter: image.lm2:55334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55334)

  Источник: [sokol_fetch.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1105) · [LMX adapter: image.lm2:55334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55334) · [sokol_fetch.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1106) · [LMX adapter: image.lm2:55334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55334)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_29e32547e7c87923).

  <a id="reading-method-capi_29e32547e7c87923"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfetch_cancel`](../../docs/core_catalog/bindings/image.lm2#L57037)

  отменить запрос, который находится в стадии выполнения (вызовет callback ответа с помощью .cancelled + .finished)

  **Форма вызова [`sfetch_cancel`](../../docs/core_catalog/bindings/image.lm2#L57037):**

  ```lm2
  image.gpu\sokol\sfetch_cancel(input_h)
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2795) · [LMX adapter: image.lm2:57032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57032)

  Источник: [sokol_fetch.h:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1109) · [LMX adapter: image.lm2:57032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57032) · [sokol_fetch.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1110) · [LMX adapter: image.lm2:57032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57032)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1d1d0999cd245bf5).

  <a id="reading-method-capi_1d1d0999cd245bf5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfetch_continue`](../../docs/core_catalog/bindings/image.lm2#L57043)

  продолжить приостановленный запрос

  **Форма вызова [`sfetch_continue`](../../docs/core_catalog/bindings/image.lm2#L57043):**

  ```lm2
  image.gpu\sokol\sfetch_continue(input_h)
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2785) · [LMX adapter: image.lm2:57032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57032)

  Источник: [sokol_fetch.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1113) · [LMX adapter: image.lm2:57032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57032) · [sokol_fetch.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1114) · [LMX adapter: image.lm2:57032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57032)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d57e6fa33b499ea4).

  <a id="reading-method-capi_d57e6fa33b499ea4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfetch_desc`](../../docs/core_catalog/bindings/image.lm2#L56018)

  получить структуру desc, переданную в sfetch_setup()

  **Форма вызова [`sfetch_desc`](../../docs/core_catalog/bindings/image.lm2#L56018):**

  ```lm2
  image.gpu\sokol\sfetch_desc()
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2679) · [LMX adapter: image.lm2:56012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56012)

  Источник: [sokol_fetch.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1091) · [LMX adapter: image.lm2:56012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56012) · [sokol_fetch.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1092) · [LMX adapter: image.lm2:56012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56012)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e030d28b9a93e786).

  <a id="reading-method-capi_e030d28b9a93e786"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfetch_dowork`](../../docs/core_catalog/bindings/image.lm2#L56260)

  выполняет покадровую работу, перемещает запросы в thread IO и из них, а также вызывает callback ответов

  **Форма вызова [`sfetch_dowork`](../../docs/core_catalog/bindings/image.lm2#L56260):**

  ```lm2
  image.gpu\sokol\sfetch_dowork()
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2729) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  Источник: [sokol_fetch.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1102) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185) · [sokol_fetch.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1103) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c816a048b9fc50a1).

  <a id="reading-method-capi_c816a048b9fc50a1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfetch_handle_valid`](../../docs/core_catalog/bindings/image.lm2#L57017)

  вернуть true, если handle действителен *и* запрос активен

  **Форма вызова [`sfetch_handle_valid`](../../docs/core_catalog/bindings/image.lm2#L57017):**

  ```lm2
  image.gpu\sokol\sfetch_handle_valid(input_h)
  ```

  <a id="worked-capi_a423a31cacd78c04"></a>
  **Пример на LMX · `sfetch_handle_valid`**

  Сохраним ответ `sfetch_handle_valid` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sokol\sfetch_handle_valid(h)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [sokol_fetch.h:2693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2693) · [LMX adapter: image.lm2:57011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57011)

  Источник: [sokol_fetch.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1100) · [LMX adapter: image.lm2:57011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57011) · [sokol_fetch.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1101) · [LMX adapter: image.lm2:57011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57011)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a423a31cacd78c04).

  <a id="reading-method-capi_a423a31cacd78c04"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfetch_max_path`](../../docs/core_catalog/bindings/image.lm2#L55809)

  вернуть значение значения конфигурации реализации SFETCH_MAX_PATH

  **Форма вызова [`sfetch_max_path`](../../docs/core_catalog/bindings/image.lm2#L55809):**

  ```lm2
  image.gpu\sokol\sfetch_max_path()
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2689) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  Источник: [sokol_fetch.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1095) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761) · [sokol_fetch.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1096) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_cd4725b56a252026).

  <a id="reading-method-capi_cd4725b56a252026"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfetch_max_userdata_bytes`](../../docs/core_catalog/bindings/image.lm2#L55815)

  вернуть максимальный размер пользовательских данных в byte (SFETCH_MAX_USERDATA_UINT64 * sizeof(uint64_t))

  **Форма вызова [`sfetch_max_userdata_bytes`](../../docs/core_catalog/bindings/image.lm2#L55815):**

  ```lm2
  image.gpu\sokol\sfetch_max_userdata_bytes()
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2685) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  Источник: [sokol_fetch.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1093) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761) · [sokol_fetch.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1094) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_335889a590959b85).

  <a id="reading-method-capi_335889a590959b85"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfetch_pause`](../../docs/core_catalog/bindings/image.lm2#L57049)

  приостановить запрос (будет вызывать callback ответа каждый frame с .paused)

  **Форма вызова [`sfetch_pause`](../../docs/core_catalog/bindings/image.lm2#L57049):**

  ```lm2
  image.gpu\sokol\sfetch_pause(input_h)
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2775) · [LMX adapter: image.lm2:57032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57032)

  Источник: [sokol_fetch.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1111) · [LMX adapter: image.lm2:57032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57032) · [sokol_fetch.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1112) · [LMX adapter: image.lm2:57032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57032)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_33535e37564a56ae).

  <a id="reading-method-capi_33535e37564a56ae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfetch_send`](../../docs/core_catalog/bindings/image.lm2#L56554)

  отправить запрос на выборку, получить handle для обратного запроса

  **Форма вызова [`sfetch_send`](../../docs/core_catalog/bindings/image.lm2#L56554):**

  ```lm2
  image.gpu\sokol\sfetch_send(input_request)
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2703) · [LMX adapter: image.lm2:56548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56548)

  Источник: [sokol_fetch.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1098) · [LMX adapter: image.lm2:56548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56548) · [sokol_fetch.h:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1099) · [LMX adapter: image.lm2:56548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56548)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_284b03b8528bb0ac).

  <a id="reading-method-capi_284b03b8528bb0ac"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfetch_setup`](../../docs/core_catalog/bindings/image.lm2#L56543)

  настройка sokol-fetch (может вызываться в нескольких thread)

  **Форма вызова [`sfetch_setup`](../../docs/core_catalog/bindings/image.lm2#L56543):**

  ```lm2
  image.gpu\sokol\sfetch_setup(input_desc)
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2630) · [LMX adapter: image.lm2:56537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56537)

  Источник: [sokol_fetch.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1085) · [LMX adapter: image.lm2:56537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56537) · [sokol_fetch.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1086) · [LMX adapter: image.lm2:56537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56537)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4d0aa44ade260cb3).

  <a id="reading-method-capi_4d0aa44ade260cb3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfetch_shutdown`](../../docs/core_catalog/bindings/image.lm2#L56266)

  отказаться от context sokol-fetch

  **Форма вызова [`sfetch_shutdown`](../../docs/core_catalog/bindings/image.lm2#L56266):**

  ```lm2
  image.gpu\sokol\sfetch_shutdown()
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2658) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  Источник: [sokol_fetch.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1087) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185) · [sokol_fetch.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1088) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6ac27dcbe143a197).

  <a id="reading-method-capi_6ac27dcbe143a197"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfetch_unbind_buffer`](../../docs/core_catalog/bindings/image.lm2#L57028)

  очищает «binding buffer» запроса, возвращает pointer предыдущего buffer (может быть 0), должен вызываться из callback ответа

  **Форма вызова [`sfetch_unbind_buffer`](../../docs/core_catalog/bindings/image.lm2#L57028):**

  ```lm2
  image.gpu\sokol\sfetch_unbind_buffer(input_h)
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2760) · [LMX adapter: image.lm2:57021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57021)

  Источник: [sokol_fetch.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1107) · [LMX adapter: image.lm2:57021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57021) · [sokol_fetch.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1108) · [LMX adapter: image.lm2:57021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57021)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a7de266250cd401c).

  <a id="reading-method-capi_a7de266250cd401c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfetch_valid`](../../docs/core_catalog/bindings/image.lm2#L55883)

  вернуть true, если sokol-fetch настроен

  **Форма вызова [`sfetch_valid`](../../docs/core_catalog/bindings/image.lm2#L55883):**

  ```lm2
  image.gpu\sokol\sfetch_valid()
  ```

  **Реализация в заголовке:** [sokol_fetch.h:2674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-2674) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  Источник: [sokol_fetch.h:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1089) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829) · [sokol_fetch.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_fetch.h&lang=ru#line-1090) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4d8a6f54865540f1).

  <a id="reading-method-capi_4d8a6f54865540f1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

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

- [`image.gpu\sshape_box_sizes`](../../docs/core_catalog/bindings/image.lm2#L55510)

  **Форма вызова [`sshape_box_sizes`](../../docs/core_catalog/bindings/image.lm2#L55510):**

  ```lm2
  image.gpu\sokol\sshape_box_sizes(input_tiles input_vertex_size)
  ```

  **Реализация в заголовке:** [sokol_shape.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-961) · [LMX adapter: image.lm2:55503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55503)

  Источник: [sokol_shape.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-541) · [LMX adapter: image.lm2:55503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55503) · [sokol_shape.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-541) · [LMX adapter: image.lm2:55503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55503)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b90bcb20ce8f55e8).

  <a id="reading-method-capi_b90bcb20ce8f55e8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_build_box`](../../docs/core_catalog/bindings/image.lm2#L55059)

  **Форма вызова [`sshape_build_box`](../../docs/core_catalog/bindings/image.lm2#L55059):**

  ```lm2
  image.gpu\sokol\sshape_build_box(input_state input_params)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1068) · [LMX adapter: image.lm2:55052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55052)

  Источник: [sokol_shape.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-531) · [LMX adapter: image.lm2:55052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55052) · [sokol_shape.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-531) · [LMX adapter: image.lm2:55052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55052)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bb138bfb06eac307).

  <a id="reading-method-capi_bb138bfb06eac307"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_build_cylinder`](../../docs/core_catalog/bindings/image.lm2#L55071)

  **Форма вызова [`sshape_build_cylinder`](../../docs/core_catalog/bindings/image.lm2#L55071):**

  ```lm2
  image.gpu\sokol\sshape_build_cylinder(input_state input_params)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1297) · [LMX adapter: image.lm2:55064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55064)

  Источник: [sokol_shape.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-533) · [LMX adapter: image.lm2:55064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55064) · [sokol_shape.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-533) · [LMX adapter: image.lm2:55064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55064)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2f3dfa252e28cfa1).

  <a id="reading-method-capi_2f3dfa252e28cfa1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_build_plane`](../../docs/core_catalog/bindings/image.lm2#L55084)

  function построения фигур

  **Форма вызова [`sshape_build_plane`](../../docs/core_catalog/bindings/image.lm2#L55084):**

  ```lm2
  image.gpu\sokol\sshape_build_plane(input_state input_params)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1021) · [LMX adapter: image.lm2:55076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55076)

  Источник: [sokol_shape.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-529) · [LMX adapter: image.lm2:55076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55076) · [sokol_shape.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-530) · [LMX adapter: image.lm2:55076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55076)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_88f769846cb783ff).

  <a id="reading-method-capi_88f769846cb783ff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_build_sphere`](../../docs/core_catalog/bindings/image.lm2#L55096)

  **Форма вызова [`sshape_build_sphere`](../../docs/core_catalog/bindings/image.lm2#L55096):**

  ```lm2
  image.gpu\sokol\sshape_build_sphere(input_state input_params)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1182) · [LMX adapter: image.lm2:55089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55089)

  Источник: [sokol_shape.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-532) · [LMX adapter: image.lm2:55089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55089) · [sokol_shape.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-532) · [LMX adapter: image.lm2:55089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55089)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d7ef51bc1e0c4333).

  <a id="reading-method-capi_d7ef51bc1e0c4333"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_build_torus`](../../docs/core_catalog/bindings/image.lm2#L55108)

  **Форма вызова [`sshape_build_torus`](../../docs/core_catalog/bindings/image.lm2#L55108):**

  ```lm2
  image.gpu\sokol\sshape_build_torus(input_state input_params)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1388) · [LMX adapter: image.lm2:55101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55101)

  Источник: [sokol_shape.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-534) · [LMX adapter: image.lm2:55101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55101) · [sokol_shape.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-534) · [LMX adapter: image.lm2:55101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55101)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b5ece30fe812487b).

  <a id="reading-method-capi_b5ece30fe812487b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_color_3b`](../../docs/core_catalog/bindings/image.lm2#L57850)

  **Форма вызова [`sshape_color_3b`](../../docs/core_catalog/bindings/image.lm2#L57850):**

  ```lm2
  image.gpu\sokol\sshape_color_3b(input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_shape.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-925) · [LMX adapter: image.lm2:57843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57843)

  Источник: [sokol_shape.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-560) · [LMX adapter: image.lm2:57843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57843)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b86514e8d10be983).

  <a id="reading-method-capi_b86514e8d10be983"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_color_3f`](../../docs/core_catalog/bindings/image.lm2#L54286)

  **Форма вызова [`sshape_color_3f`](../../docs/core_catalog/bindings/image.lm2#L54286):**

  ```lm2
  image.gpu\sokol\sshape_color_3f(input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_shape.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-917) · [LMX adapter: image.lm2:54279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54279)

  Источник: [sokol_shape.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-558) · [LMX adapter: image.lm2:54279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54279)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2ae104dc3333aff7).

  <a id="reading-method-capi_2ae104dc3333aff7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_color_4b`](../../docs/core_catalog/bindings/image.lm2#L57900)

  **Форма вызова [`sshape_color_4b`](../../docs/core_catalog/bindings/image.lm2#L57900):**

  ```lm2
  image.gpu\sokol\sshape_color_4b(input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_shape.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-921) · [LMX adapter: image.lm2:57892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57892)

  Источник: [sokol_shape.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-559) · [LMX adapter: image.lm2:57892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57892)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_cc5b69f5e5efd334).

  <a id="reading-method-capi_cc5b69f5e5efd334"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_color_4f`](../../docs/core_catalog/bindings/image.lm2#L54316)

  вспомогательные function для создания упакованного значения цвета из чисел с плавающей запятой или byte

  **Форма вызова [`sshape_color_4f`](../../docs/core_catalog/bindings/image.lm2#L54316):**

  ```lm2
  image.gpu\sokol\sshape_color_4f(input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_shape.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-913) · [LMX adapter: image.lm2:54307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54307)

  Источник: [sokol_shape.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-556) · [LMX adapter: image.lm2:54307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54307) · [sokol_shape.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-557) · [LMX adapter: image.lm2:54307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54307)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e44a5a10b236f44b).

  <a id="reading-method-capi_e44a5a10b236f44b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_color_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L56839)

  **Форма вызова [`sshape_color_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L56839):**

  ```lm2
  image.gpu\sokol\sshape_color_vertex_attr_state(input_state)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1520) · [LMX adapter: image.lm2:56834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56834)

  Источник: [sokol_shape.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-554) · [LMX adapter: image.lm2:56834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56834)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_20d4510bb5648212).

  <a id="reading-method-capi_20d4510bb5648212"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_cylinder_sizes`](../../docs/core_catalog/bindings/image.lm2#L55542)

  **Форма вызова [`sshape_cylinder_sizes`](../../docs/core_catalog/bindings/image.lm2#L55542):**

  ```lm2
  image.gpu\sokol\sshape_cylinder_sizes(input_slices input_stacks input_vertex_size)
  ```

  **Реализация в заголовке:** [sokol_shape.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-983) · [LMX adapter: image.lm2:55534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55534)

  Источник: [sokol_shape.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-543) · [LMX adapter: image.lm2:55534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55534) · [sokol_shape.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-543) · [LMX adapter: image.lm2:55534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55534)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_57840825797312bf).

  <a id="reading-method-capi_57840825797312bf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_element_range`](../../docs/core_catalog/bindings/image.lm2#L56873)

  извлечь структуры desc sokol-gfx и диапазоны примитивов из состояния сборки

  **Форма вызова [`sshape_element_range`](../../docs/core_catalog/bindings/image.lm2#L56873):**

  ```lm2
  image.gpu\sokol\sshape_element_range(input_state)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1472) · [LMX adapter: image.lm2:56867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56867)

  Источник: [sokol_shape.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-546) · [LMX adapter: image.lm2:56867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56867) · [sokol_shape.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-547) · [LMX adapter: image.lm2:56867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56867)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e8fe70b4048cad60).

  <a id="reading-method-capi_e8fe70b4048cad60"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_index_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L56825)

  **Форма вызова [`sshape_index_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L56825):**

  ```lm2
  image.gpu\sokol\sshape_index_buffer_desc(input_state)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1461) · [LMX adapter: image.lm2:56820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56820)

  Источник: [sokol_shape.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-549) · [LMX adapter: image.lm2:56820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56820)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_10ddf5641d41d16f).

  <a id="reading-method-capi_10ddf5641d41d16f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_mat4`](../../docs/core_catalog/bindings/image.lm2#L54142)

  function adapter для заполнения матричной структуры из универсального float[16] array

  **Форма вызова [`sshape_mat4`](../../docs/core_catalog/bindings/image.lm2#L54142):**

  ```lm2
  image.gpu\sokol\sshape_mat4(input_m)
  ```

  **Реализация в заголовке:** [sokol_shape.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-929) · [LMX adapter: image.lm2:54136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54136)

  Источник: [sokol_shape.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-562) · [LMX adapter: image.lm2:54136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54136) · [sokol_shape.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-563) · [LMX adapter: image.lm2:54136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54136)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_33b57831e88b8c83).

  <a id="reading-method-capi_33b57831e88b8c83"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_mat4_transpose`](../../docs/core_catalog/bindings/image.lm2#L54147)

  **Форма вызова [`sshape_mat4_transpose`](../../docs/core_catalog/bindings/image.lm2#L54147):**

  ```lm2
  image.gpu\sokol\sshape_mat4_transpose(input_m)
  ```

  **Реализация в заголовке:** [sokol_shape.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-935) · [LMX adapter: image.lm2:54136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54136)

  Источник: [sokol_shape.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-564) · [LMX adapter: image.lm2:54136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54136) · [sokol_shape.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-564) · [LMX adapter: image.lm2:54136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54136)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_06a982e736453aa7).

  <a id="reading-method-capi_06a982e736453aa7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_normal_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L56844)

  **Форма вызова [`sshape_normal_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L56844):**

  ```lm2
  image.gpu\sokol\sshape_normal_vertex_attr_state(input_state)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1500) · [LMX adapter: image.lm2:56834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56834)

  Источник: [sokol_shape.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-552) · [LMX adapter: image.lm2:56834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56834)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_407b8db760dc964e).

  <a id="reading-method-capi_407b8db760dc964e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_plane_sizes`](../../docs/core_catalog/bindings/image.lm2#L55517)

  запросить требуемые размеры buffer vertex и index в byte

  **Форма вызова [`sshape_plane_sizes`](../../docs/core_catalog/bindings/image.lm2#L55517):**

  ```lm2
  image.gpu\sokol\sshape_plane_sizes(input_tiles input_vertex_size)
  ```

  **Реализация в заголовке:** [sokol_shape.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-950) · [LMX adapter: image.lm2:55503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55503)

  Источник: [sokol_shape.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-539) · [LMX adapter: image.lm2:55503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55503) · [sokol_shape.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-540) · [LMX adapter: image.lm2:55503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55503)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_54817bff2d3a6f29).

  <a id="reading-method-capi_54817bff2d3a6f29"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_position_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L56849)

  **Форма вызова [`sshape_position_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L56849):**

  ```lm2
  image.gpu\sokol\sshape_position_vertex_attr_state(input_state)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1492) · [LMX adapter: image.lm2:56834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56834)

  Источник: [sokol_shape.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-551) · [LMX adapter: image.lm2:56834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56834)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_861820bd17512a5b).

  <a id="reading-method-capi_861820bd17512a5b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_sphere_sizes`](../../docs/core_catalog/bindings/image.lm2#L55549)

  **Форма вызова [`sshape_sphere_sizes`](../../docs/core_catalog/bindings/image.lm2#L55549):**

  ```lm2
  image.gpu\sokol\sshape_sphere_sizes(input_slices input_stacks input_vertex_size)
  ```

  **Реализация в заголовке:** [sokol_shape.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-972) · [LMX adapter: image.lm2:55534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55534)

  Источник: [sokol_shape.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-542) · [LMX adapter: image.lm2:55534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55534) · [sokol_shape.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-542) · [LMX adapter: image.lm2:55534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55534)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e2a9c9a18b8afa52).

  <a id="reading-method-capi_e2a9c9a18b8afa52"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_texcoord_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L56854)

  **Форма вызова [`sshape_texcoord_vertex_attr_state`](../../docs/core_catalog/bindings/image.lm2#L56854):**

  ```lm2
  image.gpu\sokol\sshape_texcoord_vertex_attr_state(input_state)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1510) · [LMX adapter: image.lm2:56834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56834)

  Источник: [sokol_shape.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-553) · [LMX adapter: image.lm2:56834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56834)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_02bef11f0222fa28).

  <a id="reading-method-capi_02bef11f0222fa28"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_torus_sizes`](../../docs/core_catalog/bindings/image.lm2#L55530)

  **Форма вызова [`sshape_torus_sizes`](../../docs/core_catalog/bindings/image.lm2#L55530):**

  ```lm2
  image.gpu\sokol\sshape_torus_sizes(input_sides input_rings input_vertex_size)
  ```

  **Реализация в заголовке:** [sokol_shape.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-994) · [LMX adapter: image.lm2:55522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55522)

  Источник: [sokol_shape.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-544) · [LMX adapter: image.lm2:55522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55522) · [sokol_shape.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-544) · [LMX adapter: image.lm2:55522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55522)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5499efa6c64e373b).

  <a id="reading-method-capi_5499efa6c64e373b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_vertex_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L56830)

  **Форма вызова [`sshape_vertex_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L56830):**

  ```lm2
  image.gpu\sokol\sshape_vertex_buffer_desc(input_state)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1450) · [LMX adapter: image.lm2:56820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56820)

  Источник: [sokol_shape.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-548) · [LMX adapter: image.lm2:56820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56820)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a106733f86649417).

  <a id="reading-method-capi_a106733f86649417"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_vertex_buffer_layout_state`](../../docs/core_catalog/bindings/image.lm2#L56863)

  **Форма вызова [`sshape_vertex_buffer_layout_state`](../../docs/core_catalog/bindings/image.lm2#L56863):**

  ```lm2
  image.gpu\sokol\sshape_vertex_buffer_layout_state(input_state)
  ```

  **Реализация в заголовке:** [sokol_shape.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-1485) · [LMX adapter: image.lm2:56858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56858)

  Источник: [sokol_shape.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-550) · [LMX adapter: image.lm2:56858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56858)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_021e4618d078fe8c).

  <a id="reading-method-capi_021e4618d078fe8c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sshape_vertex_size`](../../docs/core_catalog/bindings/image.lm2#L56815)

  вычислить размер vertex с учетом необязательных компонентов

  **Форма вызова [`sshape_vertex_size`](../../docs/core_catalog/bindings/image.lm2#L56815):**

  ```lm2
  image.gpu\sokol\sshape_vertex_size(input_components)
  ```

  <a id="worked-capi_a85b158b48f1748e"></a>
  **Пример на LMX · `sshape_vertex_size`**

  Сравним результат `sshape_vertex_size` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t image.gpu\sokol\sshape_vertex_size(components)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [sokol_shape.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-945) · [LMX adapter: image.lm2:56808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56808)

  Источник: [sokol_shape.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-536) · [LMX adapter: image.lm2:56808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56808) · [sokol_shape.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_shape.h&lang=ru#line-537) · [LMX adapter: image.lm2:56808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56808)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a85b158b48f1748e).

  <a id="reading-method-capi_a85b158b48f1748e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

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

- [`image.gpu\glFeedbackBuffer`](../../docs/core_catalog/bindings/image.lm2#L28540)

  Выбор и обратная связь

  **Форма вызова [`glFeedbackBuffer`](../../docs/core_catalog/bindings/image.lm2#L28540):**

  ```lm2
  image.gpu\sdl\glFeedbackBuffer(input_size input_type input_buffer)
  ```

  <a id="worked-capi_69a1dc77e914d539"></a>
  **Пример на LMX · `glFeedbackBuffer`**

  Посчитаем вызовы `glFeedbackBuffer` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glFeedbackBuffer(size givenType buffer)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1466) · [LMX adapter: image.lm2:28529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28529) · [SDL_opengl.h:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1470) · [LMX adapter: image.lm2:28529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28529)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69a1dc77e914d539).

  <a id="reading-method-capi_69a1dc77e914d539"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFeedbackBufferxOES`](../../docs/core_catalog/bindings/image.lm2#L28555)

  **Форма вызова [`glFeedbackBufferxOES`](../../docs/core_catalog/bindings/image.lm2#L28555):**

  ```lm2
  image.gpu\sdl\glFeedbackBufferxOES(input_n input_type input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:5573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5573) · [LMX adapter: image.lm2:28545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28545) · [gl.xml:12126](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d71dd14c166926d8).

  <a id="reading-method-capi_d71dd14c166926d8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-feedback-capture"></a>
### Управление записью результатов вершин

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `primitiveMode` | Вид записываемых примитивов при BeginTransformFeedback: точки, линии или треугольники. End/Pause/Resume работают с текущей записью без аргументов. |

- [`image.gpu\glBeginTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L5955)

  **Форма вызова [`glBeginTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L5955):**

  ```lm2
  image.gpu\sdl\glBeginTransformFeedback(input_primitiveMode)
  ```

  <a id="worked-capi_794737f03d20cd01"></a>
  **Пример на LMX · `glBeginTransformFeedback`**

  Вызовем `glBeginTransformFeedback` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\glBeginTransformFeedback(primitiveMode)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl_glext.h:1508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1508) · [LMX adapter: image.lm2:5950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5950) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_794737f03d20cd01).

  <a id="reading-method-capi_794737f03d20cd01"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBeginTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L5960)

  **Форма вызова [`glBeginTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L5960):**

  ```lm2
  image.gpu\sdl\glBeginTransformFeedbackEXT(input_primitiveMode)
  ```

  Источник: [SDL_opengl_glext.h:9022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9022) · [LMX adapter: image.lm2:5950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5950) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d728824b544aa206).

  <a id="reading-method-capi_d728824b544aa206"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBeginTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L5965)

  **Форма вызова [`glBeginTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L5965):**

  ```lm2
  image.gpu\sdl\glBeginTransformFeedbackNV(input_primitiveMode)
  ```

  Источник: [SDL_opengl_glext.h:11728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11728) · [LMX adapter: image.lm2:5950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5950) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bf24e74ec6b96ac).

  <a id="reading-method-capi_6bf24e74ec6b96ac"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEndTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L46051)

  **Форма вызова [`glEndTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L46051):**

  ```lm2
  image.gpu\sdl\glEndTransformFeedback()
  ```

  Источник: [SDL_opengl_glext.h:1509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1509) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de1bc631691c9218).

  <a id="reading-method-capi_de1bc631691c9218"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEndTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L46056)

  **Форма вызова [`glEndTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L46056):**

  ```lm2
  image.gpu\sdl\glEndTransformFeedbackEXT()
  ```

  Источник: [SDL_opengl_glext.h:9023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9023) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b125896be102a816).

  <a id="reading-method-capi_b125896be102a816"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEndTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L46061)

  **Форма вызова [`glEndTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L46061):**

  ```lm2
  image.gpu\sdl\glEndTransformFeedbackNV()
  ```

  Источник: [SDL_opengl_glext.h:11729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11729) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78540e94b7710381).

  <a id="reading-method-capi_78540e94b7710381"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPauseTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L46111)

  **Форма вызова [`glPauseTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L46111):**

  ```lm2
  image.gpu\sdl\glPauseTransformFeedback()
  ```

  Источник: [SDL_opengl_glext.h:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2094) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab0c6bf432195381).

  <a id="reading-method-capi_ab0c6bf432195381"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPauseTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L46116)

  **Форма вызова [`glPauseTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L46116):**

  ```lm2
  image.gpu\sdl\glPauseTransformFeedbackNV()
  ```

  Источник: [SDL_opengl_glext.h:11761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11761) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc78e098182d06ce).

  <a id="reading-method-capi_dc78e098182d06ce"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glResumeTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L46151)

  **Форма вызова [`glResumeTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L46151):**

  ```lm2
  image.gpu\sdl\glResumeTransformFeedback()
  ```

  Источник: [SDL_opengl_glext.h:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2095) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9158146a2012d095).

  <a id="reading-method-capi_9158146a2012d095"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glResumeTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L46156)

  **Форма вызова [`glResumeTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L46156):**

  ```lm2
  image.gpu\sdl\glResumeTransformFeedbackNV()
  ```

  Источник: [SDL_opengl_glext.h:11762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11762) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_560a204f6b4ecc43).

  <a id="reading-method-capi_560a204f6b4ecc43"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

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

- [`image.gpu\glActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L42100)

  **Форма вызова [`glActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L42100):**

  ```lm2
  image.gpu\sdl\glActiveVaryingNV(input_program input_name)
  ```

  Источник: [SDL_opengl_glext.h:11735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11735) · [LMX adapter: image.lm2:42093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42093) · [gl.xml:7252](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7252)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ded9bbce6353872).

  <a id="reading-method-capi_0ded9bbce6353872"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L41343)

  **Форма вызова [`glGetActiveVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L41343):**

  ```lm2
  image.gpu\sdl\glGetActiveVaryingNV(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Источник: [SDL_opengl_glext.h:11737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11737) · [LMX adapter: image.lm2:41328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41328) · [gl.xml:13154](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4409ef4827000905).

  <a id="reading-method-capi_4409ef4827000905"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetTransformFeedbackVarying`](../../docs/core_catalog/bindings/image.lm2#L41354)

  **Форма вызова [`glGetTransformFeedbackVarying`](../../docs/core_catalog/bindings/image.lm2#L41354):**

  ```lm2
  image.gpu\sdl\glGetTransformFeedbackVarying(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Источник: [SDL_opengl_glext.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1513) · [LMX adapter: image.lm2:41328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41328) · [gl.xml:15745](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15745)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f61c1f2010ee61e).

  <a id="reading-method-capi_9f61c1f2010ee61e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetTransformFeedbackVaryingEXT`](../../docs/core_catalog/bindings/image.lm2#L41365)

  **Форма вызова [`glGetTransformFeedbackVaryingEXT`](../../docs/core_catalog/bindings/image.lm2#L41365):**

  ```lm2
  image.gpu\sdl\glGetTransformFeedbackVaryingEXT(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Источник: [SDL_opengl_glext.h:9028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9028) · [LMX adapter: image.lm2:41328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41328) · [gl.xml:15756](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15756)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2ae1cd954221c000).

  <a id="reading-method-capi_2ae1cd954221c000"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetTransformFeedbackVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L41827)

  **Форма вызова [`glGetTransformFeedbackVaryingNV`](../../docs/core_catalog/bindings/image.lm2#L41827):**

  ```lm2
  image.gpu\sdl\glGetTransformFeedbackVaryingNV(input_program input_index input_location)
  ```

  Источник: [SDL_opengl_glext.h:11738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11738) · [LMX adapter: image.lm2:41819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41819) · [gl.xml:15767](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15767)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_60a39b3dddf81d85).

  <a id="reading-method-capi_60a39b3dddf81d85"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVaryingLocationNV`](../../docs/core_catalog/bindings/image.lm2#L42089)

  **Форма вызова [`glGetVaryingLocationNV`](../../docs/core_catalog/bindings/image.lm2#L42089):**

  ```lm2
  image.gpu\sdl\glGetVaryingLocationNV(input_program input_name)
  ```

  <a id="worked-capi_8c892fc37d2a92d3"></a>
  **Пример на LMX · `glGetVaryingLocationNV`**

  Соберём входные данные для `glGetVaryingLocationNV` в одном описании метода.

  ```lm2
  ReadGlGetVaryingLocationNV:
      program :image.gpu\sdl\GLuint
      const: name :@image.gpu\sdl\GLchar
      return: image.gpu\sdl\GLAPI_GLint_APIENTRY
      run:
          return: image.gpu\sdl\glGetVaryingLocationNV(program name)
  ```

  При вызове `run` получим значение типа `GLAPI_GLint_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:11736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11736) · [LMX adapter: image.lm2:42050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42050) · [gl.xml:15957](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15957)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c892fc37d2a92d3).

  <a id="reading-method-capi_8c892fc37d2a92d3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTransformFeedbackAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L29248)

  **Форма вызова [`glTransformFeedbackAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L29248):**

  ```lm2
  image.gpu\sdl\glTransformFeedbackAttribsNV(input_count input_attribs input_bufferMode)
  ```

  Источник: [SDL_opengl_glext.h:11730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11730) · [LMX adapter: image.lm2:29239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29239) · [gl.xml:25688](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25688)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28a94f5e48085a6e).

  <a id="reading-method-capi_28a94f5e48085a6e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTransformFeedbackBufferBase`](../../docs/core_catalog/bindings/image.lm2#L9907)

  **Форма вызова [`glTransformFeedbackBufferBase`](../../docs/core_catalog/bindings/image.lm2#L9907):**

  ```lm2
  image.gpu\sdl\glTransformFeedbackBufferBase(input_xfb input_index input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:3019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3019) · [LMX adapter: image.lm2:9900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9900) · [glTransformFeedbackBufferBase.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTransformFeedbackBufferBase.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8bd04977e7a4846).

  <a id="reading-method-capi_d8bd04977e7a4846"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTransformFeedbackBufferRange`](../../docs/core_catalog/bindings/image.lm2#L41650)

  **Форма вызова [`glTransformFeedbackBufferRange`](../../docs/core_catalog/bindings/image.lm2#L41650):**

  ```lm2
  image.gpu\sdl\glTransformFeedbackBufferRange(input_xfb input_index input_buffer input_offset input_size)
  ```

  Источник: [SDL_opengl_glext.h:3020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3020) · [LMX adapter: image.lm2:41639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41639) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_72a27dc53e1d78dd).

  <a id="reading-method-capi_72a27dc53e1d78dd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTransformFeedbackStreamAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L29266)

  **Форма вызова [`glTransformFeedbackStreamAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L29266):**

  ```lm2
  image.gpu\sdl\glTransformFeedbackStreamAttribsNV(input_count input_attribs input_nbuffers input_bufstreams input_bufferMode)
  ```

  Источник: [SDL_opengl_glext.h:11739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11739) · [LMX adapter: image.lm2:29253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29253) · [gl.xml:25708](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25708)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2fc9d0c135bf840c).

  <a id="reading-method-capi_2fc9d0c135bf840c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTransformFeedbackVaryings`](../../docs/core_catalog/bindings/image.lm2#L39365)

  **Форма вызова [`glTransformFeedbackVaryings`](../../docs/core_catalog/bindings/image.lm2#L39365):**

  ```lm2
  image.gpu\sdl\glTransformFeedbackVaryings(input_program input_count input_varyings input_bufferMode)
  ```

  Источник: [SDL_opengl_glext.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1512) · [LMX adapter: image.lm2:39354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39354) · [gl.xml:25716](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25716)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6df4732aa48fdfc4).

  <a id="reading-method-capi_6df4732aa48fdfc4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTransformFeedbackVaryingsEXT`](../../docs/core_catalog/bindings/image.lm2#L39373)

  **Форма вызова [`glTransformFeedbackVaryingsEXT`](../../docs/core_catalog/bindings/image.lm2#L39373):**

  ```lm2
  image.gpu\sdl\glTransformFeedbackVaryingsEXT(input_program input_count input_varyings input_bufferMode)
  ```

  Источник: [SDL_opengl_glext.h:9027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9027) · [LMX adapter: image.lm2:39354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39354) · [gl.xml:25724](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25724)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ebbf81d0149b5dc).

  <a id="reading-method-capi_5ebbf81d0149b5dc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTransformFeedbackVaryingsNV`](../../docs/core_catalog/bindings/image.lm2#L39721)

  **Форма вызова [`glTransformFeedbackVaryingsNV`](../../docs/core_catalog/bindings/image.lm2#L39721):**

  ```lm2
  image.gpu\sdl\glTransformFeedbackVaryingsNV(input_program input_count input_locations input_bufferMode)
  ```

  Источник: [SDL_opengl_glext.h:11734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11734) · [LMX adapter: image.lm2:39710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39710) · [gl.xml:25732](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25732)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73666372c3842a65).

  <a id="reading-method-capi_73666372c3842a65"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-feedback-reuse"></a>
### Рисование записанных результатов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id` | Объект transform feedback с ранее записанными вершинами. |
| `mode`, `stream`, `instancecount` | Вид примитива, выбранный поток и число экземпляров рисования. |

- [`image.gpu\glDrawTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L22222)

  **Форма вызова [`glDrawTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L22222):**

  ```lm2
  image.gpu\sdl\glDrawTransformFeedback(input_mode input_id)
  ```

  <a id="worked-capi_1040d0cb0e0793c5"></a>
  **Пример на LMX · `glDrawTransformFeedback`**

  Посчитаем вызовы `glDrawTransformFeedback` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glDrawTransformFeedback(mode id)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2096) · [LMX adapter: image.lm2:22213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22213) · [glDrawTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1040d0cb0e0793c5).

  <a id="reading-method-capi_1040d0cb0e0793c5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L22243)

  **Форма вызова [`glDrawTransformFeedbackEXT`](../../docs/core_catalog/bindings/image.lm2#L22243):**

  ```lm2
  image.gpu\sdl\glDrawTransformFeedbackEXT(input_mode input_id)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1402) · [LMX adapter: image.lm2:22234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22234) · [glDrawTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8db91860aed816ea).

  <a id="reading-method-capi_8db91860aed816ea"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawTransformFeedbackInstanced`](../../docs/core_catalog/bindings/image.lm2#L22945)

  **Форма вызова [`glDrawTransformFeedbackInstanced`](../../docs/core_catalog/bindings/image.lm2#L22945):**

  ```lm2
  image.gpu\sdl\glDrawTransformFeedbackInstanced(input_mode input_id input_instancecount)
  ```

  Источник: [SDL_opengl_glext.h:2458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2458) · [LMX adapter: image.lm2:22934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22934) · [glDrawTransformFeedbackInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48e218ba4f593c3e).

  <a id="reading-method-capi_48e218ba4f593c3e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawTransformFeedbackInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L22960)

  **Форма вызова [`glDrawTransformFeedbackInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L22960):**

  ```lm2
  image.gpu\sdl\glDrawTransformFeedbackInstancedEXT(input_mode input_id input_instancecount)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1403) · [LMX adapter: image.lm2:22949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22949) · [glDrawTransformFeedbackInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f9fb5efd40009dbe).

  <a id="reading-method-capi_f9fb5efd40009dbe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L22230)

  **Форма вызова [`glDrawTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L22230):**

  ```lm2
  image.gpu\sdl\glDrawTransformFeedbackNV(input_mode input_id)
  ```

  Источник: [SDL_opengl_glext.h:11763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11763) · [LMX adapter: image.lm2:22213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22213) · [glDrawTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78b84074e5a3917c).

  <a id="reading-method-capi_78b84074e5a3917c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawTransformFeedbackStream`](../../docs/core_catalog/bindings/image.lm2#L23283)

  **Форма вызова [`glDrawTransformFeedbackStream`](../../docs/core_catalog/bindings/image.lm2#L23283):**

  ```lm2
  image.gpu\sdl\glDrawTransformFeedbackStream(input_mode input_id input_stream)
  ```

  Источник: [SDL_opengl_glext.h:2097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2097) · [LMX adapter: image.lm2:23272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23272) · [glDrawTransformFeedbackStream.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackStream.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_496f55aea08673c0).

  <a id="reading-method-capi_496f55aea08673c0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDrawTransformFeedbackStreamInstanced`](../../docs/core_catalog/bindings/image.lm2#L23472)

  **Форма вызова [`glDrawTransformFeedbackStreamInstanced`](../../docs/core_catalog/bindings/image.lm2#L23472):**

  ```lm2
  image.gpu\sdl\glDrawTransformFeedbackStreamInstanced(input_mode input_id input_stream input_instancecount)
  ```

  Источник: [SDL_opengl_glext.h:2459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2459) · [LMX adapter: image.lm2:23459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23459) · [glDrawTransformFeedbackStreamInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawTransformFeedbackStreamInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be00e1f6d12d45b3).

  <a id="reading-method-capi_be00e1f6d12d45b3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-feedback-objects"></a>
### Объекты transform feedback и их состояние

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `ids`, `xfb`, `n` | Объект transform feedback либо массив объектов и его длина. Создание заполняет массив идентификаторов, удаление читает его. |
| `target` | Категория привязанного объекта или источник/назначение операции. Например, target выбирает вид буфера либо текстуры, а не номер самого объекта. |
| `pname`, `param` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `index` | Индекс запрашиваемой привязки буфера. |

- [`image.gpu\glBindTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L22334)

  **Форма вызова [`glBindTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L22334):**

  ```lm2
  image.gpu\sdl\glBindTransformFeedback(input_target input_id)
  ```

  Источник: [SDL_opengl_glext.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2090) · [LMX adapter: image.lm2:22306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22306) · [glBindTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7dbe54fa29b426b).

  <a id="reading-method-capi_b7dbe54fa29b426b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L22340)

  **Форма вызова [`glBindTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L22340):**

  ```lm2
  image.gpu\sdl\glBindTransformFeedbackNV(input_target input_id)
  ```

  Источник: [SDL_opengl_glext.h:11757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11757) · [LMX adapter: image.lm2:22306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22306) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c69a9d6d12a5c4f9).

  <a id="reading-method-capi_c69a9d6d12a5c4f9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCreateTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L28915)

  **Форма вызова [`glCreateTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L28915):**

  ```lm2
  image.gpu\sdl\glCreateTransformFeedbacks(input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:3018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3018) · [LMX adapter: image.lm2:28908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28908) · [glCreateTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateTransformFeedbacks.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_276c5977203af395).

  <a id="reading-method-capi_276c5977203af395"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L29389)

  **Форма вызова [`glDeleteTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L29389):**

  ```lm2
  image.gpu\sdl\glDeleteTransformFeedbacks(input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2091) · [LMX adapter: image.lm2:29364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29364) · [glDeleteTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteTransformFeedbacks.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_658ce86beb49197d).

  <a id="reading-method-capi_658ce86beb49197d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L29395)

  **Форма вызова [`glDeleteTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L29395):**

  ```lm2
  image.gpu\sdl\glDeleteTransformFeedbacksNV(input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:11758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11758) · [LMX adapter: image.lm2:29364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29364) · [glDeleteTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteTransformFeedbacks.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3e6a929f9c00245).

  <a id="reading-method-capi_a3e6a929f9c00245"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L28939)

  **Форма вызова [`glGenTransformFeedbacks`](../../docs/core_catalog/bindings/image.lm2#L28939):**

  ```lm2
  image.gpu\sdl\glGenTransformFeedbacks(input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2092) · [LMX adapter: image.lm2:28908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28908) · [glGenTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenTransformFeedbacks.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91b1b1531e7d923f).

  <a id="reading-method-capi_91b1b1531e7d923f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L28945)

  **Форма вызова [`glGenTransformFeedbacksNV`](../../docs/core_catalog/bindings/image.lm2#L28945):**

  ```lm2
  image.gpu\sdl\glGenTransformFeedbacksNV(input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:11759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11759) · [LMX adapter: image.lm2:28908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28908) · [glGenTransformFeedbacks.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenTransformFeedbacks.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cedb857cb3dce773).

  <a id="reading-method-capi_cedb857cb3dce773"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetTransformFeedbacki64_v`](../../docs/core_catalog/bindings/image.lm2#L33184)

  **Форма вызова [`glGetTransformFeedbacki64_v`](../../docs/core_catalog/bindings/image.lm2#L33184):**

  ```lm2
  image.gpu\sdl\glGetTransformFeedbacki64_v(input_xfb input_pname input_index input_param)
  ```

  Источник: [SDL_opengl_glext.h:3023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3023) · [LMX adapter: image.lm2:33170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33170) · [glGetTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_530dccaa29b4296a).

  <a id="reading-method-capi_530dccaa29b4296a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetTransformFeedbacki_v`](../../docs/core_catalog/bindings/image.lm2#L33165)

  **Форма вызова [`glGetTransformFeedbacki_v`](../../docs/core_catalog/bindings/image.lm2#L33165):**

  ```lm2
  image.gpu\sdl\glGetTransformFeedbacki_v(input_xfb input_pname input_index input_param)
  ```

  Источник: [SDL_opengl_glext.h:3022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3022) · [LMX adapter: image.lm2:33151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33151) · [glGetTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ececf2be88d287cd).

  <a id="reading-method-capi_ececf2be88d287cd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetTransformFeedbackiv`](../../docs/core_catalog/bindings/image.lm2#L34209)

  **Форма вызова [`glGetTransformFeedbackiv`](../../docs/core_catalog/bindings/image.lm2#L34209):**

  ```lm2
  image.gpu\sdl\glGetTransformFeedbackiv(input_xfb input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3021) · [LMX adapter: image.lm2:34197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34197) · [glGetTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c98c7b2e70a026ad).

  <a id="reading-method-capi_c98c7b2e70a026ad"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L8932)

  **Форма вызова [`glIsTransformFeedback`](../../docs/core_catalog/bindings/image.lm2#L8932):**

  ```lm2
  image.gpu\sdl\glIsTransformFeedback(input_id)
  ```

  <a id="worked-capi_804a145b1a094811"></a>
  **Пример на LMX · `glIsTransformFeedback`**

  Соберём входные данные для `glIsTransformFeedback` в одном описании метода.

  ```lm2
  ReadGlIsTransformFeedback:
      id :image.gpu\sdl\GLuint
      return: image.gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image.gpu\sdl\glIsTransformFeedback(id)
  ```

  При вызове `run` получим значение типа `GLAPI_GLboolean_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2093) · [LMX adapter: image.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8907) · [glIsTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_804a145b1a094811).

  <a id="reading-method-capi_804a145b1a094811"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L8937)

  **Форма вызова [`glIsTransformFeedbackNV`](../../docs/core_catalog/bindings/image.lm2#L8937):**

  ```lm2
  image.gpu\sdl\glIsTransformFeedbackNV(input_id)
  ```

  Источник: [SDL_opengl_glext.h:11760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11760) · [LMX adapter: image.lm2:8907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8907) · [glIsTransformFeedback.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsTransformFeedback.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_07788fe4cab6ebe6).

  <a id="reading-method-capi_07788fe4cab6ebe6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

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

- [`image.gpu\glDeformSGIX`](../../docs/core_catalog/bindings/image.lm2#L4719)

  **Форма вызова [`glDeformSGIX`](../../docs/core_catalog/bindings/image.lm2#L4719):**

  ```lm2
  image.gpu\sdl\glDeformSGIX(input_mask)
  ```

  Источник: [SDL_opengl_glext.h:12830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12830) · [LMX adapter: image.lm2:4709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4709) · [gl.xml:10669](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10669)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e03489b20be1a62f).

  <a id="reading-method-capi_e03489b20be1a62f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeformationMap3dSGIX`](../../docs/core_catalog/bindings/image.lm2#L12690)

  **Форма вызова [`glDeformationMap3dSGIX`](../../docs/core_catalog/bindings/image.lm2#L12690):**

  ```lm2
  image.gpu\sdl\glDeformationMap3dSGIX(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_w1 input_w2 input_wstride input_worder input_points)
  ```

  Источник: [SDL_opengl_glext.h:12828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12828) · [LMX adapter: image.lm2:12665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12665) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a116dde71c8b8b43).

  <a id="reading-method-capi_a116dde71c8b8b43"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeformationMap3fSGIX`](../../docs/core_catalog/bindings/image.lm2#L17968)

  **Форма вызова [`glDeformationMap3fSGIX`](../../docs/core_catalog/bindings/image.lm2#L17968):**

  ```lm2
  image.gpu\sdl\glDeformationMap3fSGIX(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_w1 input_w2 input_wstride input_worder input_points)
  ```

  Источник: [SDL_opengl_glext.h:12829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12829) · [LMX adapter: image.lm2:17943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17943) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_74e0b11ade6363e0).

  <a id="reading-method-capi_74e0b11ade6363e0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalCoord1d`](../../docs/core_catalog/bindings/image.lm2#L5295)

  **Форма вызова [`glEvalCoord1d`](../../docs/core_catalog/bindings/image.lm2#L5295):**

  ```lm2
  image.gpu\sdl\glEvalCoord1d(input_u)
  ```

  Источник: [SDL_opengl.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1424) · [LMX adapter: image.lm2:5289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5289) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a64f8ac7be1306ed).

  <a id="reading-method-capi_a64f8ac7be1306ed"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L46954)

  **Форма вызова [`glEvalCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L46954):**

  ```lm2
  image.gpu\sdl\glEvalCoord1dv(input_u)
  ```

  Источник: [SDL_opengl.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1427) · [LMX adapter: image.lm2:46948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46948) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3c4fc845653dd07).

  <a id="reading-method-capi_c3c4fc845653dd07"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalCoord1f`](../../docs/core_catalog/bindings/image.lm2#L7261)

  **Форма вызова [`glEvalCoord1f`](../../docs/core_catalog/bindings/image.lm2#L7261):**

  ```lm2
  image.gpu\sdl\glEvalCoord1f(input_u)
  ```

  Источник: [SDL_opengl.h:1425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1425) · [LMX adapter: image.lm2:7255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7255) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ccb486a08f72e1d9).

  <a id="reading-method-capi_ccb486a08f72e1d9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L47407)

  **Форма вызова [`glEvalCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L47407):**

  ```lm2
  image.gpu\sdl\glEvalCoord1fv(input_u)
  ```

  Источник: [SDL_opengl.h:1428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1428) · [LMX adapter: image.lm2:47401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47401) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b8cf0521d5d4cda6).

  <a id="reading-method-capi_b8cf0521d5d4cda6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L6595)

  **Форма вызова [`glEvalCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L6595):**

  ```lm2
  image.gpu\sdl\glEvalCoord1xOES(input_u)
  ```

  Источник: [SDL_opengl_glext.h:5569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5569) · [LMX adapter: image.lm2:6590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6590) · [gl.xml:11952](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11952)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de821ce8e34c66d3).

  <a id="reading-method-capi_de821ce8e34c66d3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L47150)

  **Форма вызова [`glEvalCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L47150):**

  ```lm2
  image.gpu\sdl\glEvalCoord1xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5570) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47145) · [gl.xml:11956](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11956)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f1e13d368ee1a55).

  <a id="reading-method-capi_8f1e13d368ee1a55"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalCoord2d`](../../docs/core_catalog/bindings/image.lm2#L5307)

  **Форма вызова [`glEvalCoord2d`](../../docs/core_catalog/bindings/image.lm2#L5307):**

  ```lm2
  image.gpu\sdl\glEvalCoord2d(input_u input_v)
  ```

  Источник: [SDL_opengl.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1430) · [LMX adapter: image.lm2:5299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5299) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95aeb6079ae64946).

  <a id="reading-method-capi_95aeb6079ae64946"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L46960)

  **Форма вызова [`glEvalCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L46960):**

  ```lm2
  image.gpu\sdl\glEvalCoord2dv(input_u)
  ```

  Источник: [SDL_opengl.h:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1433) · [LMX adapter: image.lm2:46948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46948) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_68ed0921cbb5ca37).

  <a id="reading-method-capi_68ed0921cbb5ca37"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalCoord2f`](../../docs/core_catalog/bindings/image.lm2#L7273)

  **Форма вызова [`glEvalCoord2f`](../../docs/core_catalog/bindings/image.lm2#L7273):**

  ```lm2
  image.gpu\sdl\glEvalCoord2f(input_u input_v)
  ```

  Источник: [SDL_opengl.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1431) · [LMX adapter: image.lm2:7265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7265) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39e511e01d3a8f1b).

  <a id="reading-method-capi_39e511e01d3a8f1b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L47413)

  **Форма вызова [`glEvalCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L47413):**

  ```lm2
  image.gpu\sdl\glEvalCoord2fv(input_u)
  ```

  Источник: [SDL_opengl.h:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1434) · [LMX adapter: image.lm2:47401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47401) · [glEvalCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_afc0df96cf6af7b1).

  <a id="reading-method-capi_afc0df96cf6af7b1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L6605)

  **Форма вызова [`glEvalCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L6605):**

  ```lm2
  image.gpu\sdl\glEvalCoord2xOES(input_u input_v)
  ```

  Источник: [SDL_opengl_glext.h:5571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5571) · [LMX adapter: image.lm2:6599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6599) · [gl.xml:11982](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11982)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_921d1ce6127790d5).

  <a id="reading-method-capi_921d1ce6127790d5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47155)

  **Форма вызова [`glEvalCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47155):**

  ```lm2
  image.gpu\sdl\glEvalCoord2xvOES(input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5572) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47145) · [gl.xml:11987](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11987)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3389d434f8c5978).

  <a id="reading-method-capi_b3389d434f8c5978"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalMapsNV`](../../docs/core_catalog/bindings/image.lm2#L6148)

  **Форма вызова [`glEvalMapsNV`](../../docs/core_catalog/bindings/image.lm2#L6148):**

  ```lm2
  image.gpu\sdl\glEvalMapsNV(input_target input_mode)
  ```

  Источник: [SDL_opengl_glext.h:10233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10233) · [LMX adapter: image.lm2:6142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6142) · [gl.xml:11991](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11991)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6ea2dda121efc4d).

  <a id="reading-method-capi_a6ea2dda121efc4d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalMesh1`](../../docs/core_catalog/bindings/image.lm2#L18918)

  **Форма вызова [`glEvalMesh1`](../../docs/core_catalog/bindings/image.lm2#L18918):**

  ```lm2
  image.gpu\sdl\glEvalMesh1(input_mode input_i1 input_i2)
  ```

  Источник: [SDL_opengl.h:1448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1448) · [LMX adapter: image.lm2:18909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18909) · [glEvalMesh.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalMesh.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb00eb7ca95eff01).

  <a id="reading-method-capi_bb00eb7ca95eff01"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalMesh2`](../../docs/core_catalog/bindings/image.lm2#L19031)

  **Форма вызова [`glEvalMesh2`](../../docs/core_catalog/bindings/image.lm2#L19031):**

  ```lm2
  image.gpu\sdl\glEvalMesh2(input_mode input_i1 input_i2 input_j1 input_j2)
  ```

  Источник: [SDL_opengl.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1450) · [LMX adapter: image.lm2:19020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19020) · [glEvalMesh.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalMesh.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1dd2024079a2d94).

  <a id="reading-method-capi_a1dd2024079a2d94"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalPoint1`](../../docs/core_catalog/bindings/image.lm2#L7733)

  **Форма вызова [`glEvalPoint1`](../../docs/core_catalog/bindings/image.lm2#L7733):**

  ```lm2
  image.gpu\sdl\glEvalPoint1(input_i)
  ```

  Источник: [SDL_opengl.h:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1444) · [LMX adapter: image.lm2:7723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7723) · [glEvalPoint.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalPoint.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a3df4d89ab5d012).

  <a id="reading-method-capi_2a3df4d89ab5d012"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvalPoint2`](../../docs/core_catalog/bindings/image.lm2#L7743)

  **Форма вызова [`glEvalPoint2`](../../docs/core_catalog/bindings/image.lm2#L7743):**

  ```lm2
  image.gpu\sdl\glEvalPoint2(input_i input_j)
  ```

  Источник: [SDL_opengl.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1446) · [LMX adapter: image.lm2:7737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7737) · [glEvalPoint.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEvalPoint.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8ef124f9ea7a474).

  <a id="reading-method-capi_a8ef124f9ea7a474"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEvaluateDepthValuesARB`](../../docs/core_catalog/bindings/image.lm2#L46071)

  **Форма вызова [`glEvaluateDepthValuesARB`](../../docs/core_catalog/bindings/image.lm2#L46071):**

  ```lm2
  image.gpu\sdl\glEvaluateDepthValuesARB()
  ```

  <a id="worked-capi_36934106ae02bb12"></a>
  **Пример на LMX · `glEvaluateDepthValuesARB`**

  Посчитаем вызовы `glEvaluateDepthValuesARB` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glEvaluateDepthValuesARB()
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:4302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4302) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36934106ae02bb12).

  <a id="reading-method-capi_36934106ae02bb12"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLoadIdentityDeformationMapSGIX`](../../docs/core_catalog/bindings/image.lm2#L4724)

  **Форма вызова [`glLoadIdentityDeformationMapSGIX`](../../docs/core_catalog/bindings/image.lm2#L4724):**

  ```lm2
  image.gpu\sdl\glLoadIdentityDeformationMapSGIX(input_mask)
  ```

  Источник: [SDL_opengl_glext.h:12831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12831) · [LMX adapter: image.lm2:4709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4709) · [gl.xml:17344](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17344)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7772f3cdd009442).

  <a id="reading-method-capi_d7772f3cdd009442"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMap1d`](../../docs/core_catalog/bindings/image.lm2#L12754)

  оценщики

  **Форма вызова [`glMap1d`](../../docs/core_catalog/bindings/image.lm2#L12754):**

  ```lm2
  image.gpu\sdl\glMap1d(input_target input_u1 input_u2 input_stride input_order input_points)
  ```

  Источник: [SDL_opengl.h:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1400) · [LMX adapter: image.lm2:12733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12733) · [SDL_opengl.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1404) · [LMX adapter: image.lm2:12733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12733)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fd658bc35d39cf6).

  <a id="reading-method-capi_5fd658bc35d39cf6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMap1f`](../../docs/core_catalog/bindings/image.lm2#L18031)

  **Форма вызова [`glMap1f`](../../docs/core_catalog/bindings/image.lm2#L18031):**

  ```lm2
  image.gpu\sdl\glMap1f(input_target input_u1 input_u2 input_stride input_order input_points)
  ```

  Источник: [SDL_opengl.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1407) · [LMX adapter: image.lm2:18011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18011) · [glMap1.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMap1.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3f66c8dfdfb521e).

  <a id="reading-method-capi_c3f66c8dfdfb521e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMap1xOES`](../../docs/core_catalog/bindings/image.lm2#L17563)

  **Форма вызова [`glMap1xOES`](../../docs/core_catalog/bindings/image.lm2#L17563):**

  ```lm2
  image.gpu\sdl\glMap1xOES(input_target input_u1 input_u2 input_stride input_order input_points)
  ```

  Источник: [SDL_opengl_glext.h:5585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5585) · [LMX adapter: image.lm2:17550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17550) · [gl.xml:17487](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17487)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43acdef80ecfc02b).

  <a id="reading-method-capi_43acdef80ecfc02b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMap2d`](../../docs/core_catalog/bindings/image.lm2#L12728)

  **Форма вызова [`glMap2d`](../../docs/core_catalog/bindings/image.lm2#L12728):**

  ```lm2
  image.gpu\sdl\glMap2d(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Источник: [SDL_opengl.h:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1411) · [LMX adapter: image.lm2:12695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12695) · [glMap2.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMap2.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1177683a7d49e711).

  <a id="reading-method-capi_1177683a7d49e711"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMap2f`](../../docs/core_catalog/bindings/image.lm2#L18006)

  **Форма вызова [`glMap2f`](../../docs/core_catalog/bindings/image.lm2#L18006):**

  ```lm2
  image.gpu\sdl\glMap2f(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Источник: [SDL_opengl.h:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1415) · [LMX adapter: image.lm2:17973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17973) · [glMap2.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMap2.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84ea7c16661f6cd1).

  <a id="reading-method-capi_84ea7c16661f6cd1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMap2xOES`](../../docs/core_catalog/bindings/image.lm2#L17587)

  **Форма вызова [`glMap2xOES`](../../docs/core_catalog/bindings/image.lm2#L17587):**

  ```lm2
  image.gpu\sdl\glMap2xOES(input_target input_u1 input_u2 input_ustride input_uorder input_v1 input_v2 input_vstride input_vorder input_points)
  ```

  Источник: [SDL_opengl_glext.h:5586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5586) · [LMX adapter: image.lm2:17568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17568) · [gl.xml:17524](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17524)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48d593ee93588f17).

  <a id="reading-method-capi_48d593ee93588f17"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapGrid1d`](../../docs/core_catalog/bindings/image.lm2#L26314)

  **Форма вызова [`glMapGrid1d`](../../docs/core_catalog/bindings/image.lm2#L26314):**

  ```lm2
  image.gpu\sdl\glMapGrid1d(input_un input_u1 input_u2)
  ```

  Источник: [SDL_opengl.h:1436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1436) · [LMX adapter: image.lm2:26306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26306) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c52c6ea0b3023c5).

  <a id="reading-method-capi_4c52c6ea0b3023c5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapGrid1f`](../../docs/core_catalog/bindings/image.lm2#L26682)

  **Форма вызова [`glMapGrid1f`](../../docs/core_catalog/bindings/image.lm2#L26682):**

  ```lm2
  image.gpu\sdl\glMapGrid1f(input_un input_u1 input_u2)
  ```

  Источник: [SDL_opengl.h:1437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1437) · [LMX adapter: image.lm2:26674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26674) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_370815cd738862fb).

  <a id="reading-method-capi_370815cd738862fb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapGrid1xOES`](../../docs/core_catalog/bindings/image.lm2#L26617)

  **Форма вызова [`glMapGrid1xOES`](../../docs/core_catalog/bindings/image.lm2#L26617):**

  ```lm2
  image.gpu\sdl\glMapGrid1xOES(input_n input_u1 input_u2)
  ```

  Источник: [SDL_opengl_glext.h:5587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5587) · [LMX adapter: image.lm2:26609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26609) · [gl.xml:17596](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17596)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c05a79ab1bd0d505).

  <a id="reading-method-capi_c05a79ab1bd0d505"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapGrid2d`](../../docs/core_catalog/bindings/image.lm2#L26361)

  **Форма вызова [`glMapGrid2d`](../../docs/core_catalog/bindings/image.lm2#L26361):**

  ```lm2
  image.gpu\sdl\glMapGrid2d(input_un input_u1 input_u2 input_vn input_v1 input_v2)
  ```

  Источник: [SDL_opengl.h:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1439) · [LMX adapter: image.lm2:26348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26348) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_806237beadb61246).

  <a id="reading-method-capi_806237beadb61246"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapGrid2f`](../../docs/core_catalog/bindings/image.lm2#L26746)

  **Форма вызова [`glMapGrid2f`](../../docs/core_catalog/bindings/image.lm2#L26746):**

  ```lm2
  image.gpu\sdl\glMapGrid2f(input_un input_u1 input_u2 input_vn input_v1 input_v2)
  ```

  Источник: [SDL_opengl.h:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1441) · [LMX adapter: image.lm2:26733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26733) · [glMapGrid.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMapGrid.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edaf50311ce7efb5).

  <a id="reading-method-capi_edaf50311ce7efb5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapGrid2xOES`](../../docs/core_catalog/bindings/image.lm2#L26632)

  **Форма вызова [`glMapGrid2xOES`](../../docs/core_catalog/bindings/image.lm2#L26632):**

  ```lm2
  image.gpu\sdl\glMapGrid2xOES(input_n input_u1 input_u2 input_v1 input_v2)
  ```

  Источник: [SDL_opengl_glext.h:5588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5588) · [LMX adapter: image.lm2:26622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26622) · [gl.xml:17622](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b9d98255d71a9b4e).

  <a id="reading-method-capi_b9d98255d71a9b4e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17030)

  **Форма вызова [`glMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L17030):**

  ```lm2
  image.gpu\sdl\glMapParameterfvNV(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10227) · [LMX adapter: image.lm2:16993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16993)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0214383baa1986c).

  <a id="reading-method-capi_f0214383baa1986c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L17201)

  **Форма вызова [`glMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L17201):**

  ```lm2
  image.gpu\sdl\glMapParameterivNV(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10226) · [LMX adapter: image.lm2:17164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17164)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9263cf610b970f4a).

  <a id="reading-method-capi_9263cf610b970f4a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPatchParameterfv`](../../docs/core_catalog/bindings/image.lm2#L25334)

  **Форма вызова [`glPatchParameterfv`](../../docs/core_catalog/bindings/image.lm2#L25334):**

  ```lm2
  image.gpu\sdl\glPatchParameterfv(input_pname input_values)
  ```

  Источник: [SDL_opengl_glext.h:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2089) · [LMX adapter: image.lm2:25325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25325) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_597336087d6d6c52).

  <a id="reading-method-capi_597336087d6d6c52"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPatchParameteri`](../../docs/core_catalog/bindings/image.lm2#L18227)

  **Форма вызова [`glPatchParameteri`](../../docs/core_catalog/bindings/image.lm2#L18227):**

  ```lm2
  image.gpu\sdl\glPatchParameteri(input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:2088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2088) · [LMX adapter: image.lm2:18213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18213) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7c9e1cb7fbd5ef8).

  <a id="reading-method-capi_f7c9e1cb7fbd5ef8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPatchParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L18239)

  **Форма вызова [`glPatchParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L18239):**

  ```lm2
  image.gpu\sdl\glPatchParameteriEXT(input_pname input_value)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2096) · [LMX adapter: image.lm2:18231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18231) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_309c7cae4d7f8ae6).

  <a id="reading-method-capi_309c7cae4d7f8ae6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPatchParameteriOES`](../../docs/core_catalog/bindings/image.lm2#L18246)

  **Форма вызова [`glPatchParameteriOES`](../../docs/core_catalog/bindings/image.lm2#L18246):**

  ```lm2
  image.gpu\sdl\glPatchParameteriOES(input_pname input_value)
  ```

  Источник: [SDL_opengles2_gl2ext.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-569) · [LMX adapter: image.lm2:18231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18231) · [glPatchParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPatchParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ed481da0a19364b).

  <a id="reading-method-capi_4ed481da0a19364b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReferencePlaneSGIX`](../../docs/core_catalog/bindings/image.lm2#L46912)

  **Форма вызова [`glReferencePlaneSGIX`](../../docs/core_catalog/bindings/image.lm2#L46912):**

  ```lm2
  image.gpu\sdl\glReferencePlaneSGIX(input_equation)
  ```

  Источник: [SDL_opengl_glext.h:12841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12841) · [LMX adapter: image.lm2:46907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46907) · [gl.xml:22492](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22492)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e4855ab9fd2d412f).

  <a id="reading-method-capi_e4855ab9fd2d412f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTessellationFactorAMD`](../../docs/core_catalog/bindings/image.lm2#L6792)

  **Форма вызова [`glTessellationFactorAMD`](../../docs/core_catalog/bindings/image.lm2#L6792):**

  ```lm2
  image.gpu\sdl\glTessellationFactorAMD(input_factor)
  ```

  Источник: [SDL_opengl_glext.h:6104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6104) · [LMX adapter: image.lm2:6782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6782) · [gl.xml:23837](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23837)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f5969220804cdade).

  <a id="reading-method-capi_f5969220804cdade"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTessellationModeAMD`](../../docs/core_catalog/bindings/image.lm2#L5778)

  **Форма вызова [`glTessellationModeAMD`](../../docs/core_catalog/bindings/image.lm2#L5778):**

  ```lm2
  image.gpu\sdl\glTessellationModeAMD(input_mode)
  ```

  Источник: [SDL_opengl_glext.h:6105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6105) · [LMX adapter: image.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5727) · [gl.xml:23841](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23841)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1985da7e11d5948).

  <a id="reading-method-capi_e1985da7e11d5948"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L22752)

  **Форма вызова [`glMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L22752):**

  ```lm2
  image.gpu\sdl\glMapControlPointsNV(input_target input_index input_type input_ustride input_vstride input_uorder input_vorder input_packed input_points)
  ```

  Источник: [SDL_opengl_glext.h:10225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10225) · [LMX adapter: image.lm2:22732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22732) · [gl.xml:17570](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17570)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de052b7a76ee7a29).

  <a id="reading-method-capi_de052b7a76ee7a29"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPNTrianglesfATI`](../../docs/core_catalog/bindings/image.lm2#L17624)

  **Форма вызова [`glPNTrianglesfATI`](../../docs/core_catalog/bindings/image.lm2#L17624):**

  ```lm2
  image.gpu\sdl\glPNTrianglesfATI(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:6559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6559) · [LMX adapter: image.lm2:17605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17605) · [gl.xml:19987](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19987)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ebe22bd0f8bdb6ba).

  <a id="reading-method-capi_ebe22bd0f8bdb6ba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPNTrianglesiATI`](../../docs/core_catalog/bindings/image.lm2#L18132)

  **Форма вызова [`glPNTrianglesiATI`](../../docs/core_catalog/bindings/image.lm2#L18132):**

  ```lm2
  image.gpu\sdl\glPNTrianglesiATI(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:6558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6558) · [LMX adapter: image.lm2:18101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18101) · [gl.xml:19992](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19992)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d58bdb092a57b11e).

  <a id="reading-method-capi_d58bdb092a57b11e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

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

- [`image.gpu\GDKResumeGPU`](../../docs/core_catalog/bindings/image.lm2#L46509)

  Вызовите этот метод, чтобы возобновить работу GPU на Xbox при получении события SDL_EVENT_WILL_ENTER_FOREGROUND.

  **Форма вызова [`SDL_GDKResumeGPU`](../../docs/core_catalog/bindings/image.lm2#L46509):**

  ```lm2
  image.gpu\sdl\GDKResumeGPU(input_device)
  ```

  <a id="worked-capi_f92ead9a2b6be6b9"></a>
  **Пример на LMX · `SDL_GDKResumeGPU`**

  Посчитаем вызовы `GDKResumeGPU` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\GDKResumeGPU(device)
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

  Источник: [SDL_gpu.h:4615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4615) · [LMX adapter: image.lm2:46498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46498) · [SDL_gpu.h:4628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4628) · [LMX adapter: image.lm2:46498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46498)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f92ead9a2b6be6b9).

  <a id="reading-method-capi_f92ead9a2b6be6b9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBeginVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9881)

  **Форма вызова [`glBeginVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9881):**

  ```lm2
  image.gpu\sdl\glBeginVideoCaptureNV(input_video_capture_slot)
  ```

  Источник: [SDL_opengl_glext.h:12214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12214) · [LMX adapter: image.lm2:9876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9876) · [gl.xml:7509](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7509)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f630fc290c656502).

  <a id="reading-method-capi_f630fc290c656502"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindVideoCaptureStreamBufferNV`](../../docs/core_catalog/bindings/image.lm2#L40524)

  **Форма вызова [`glBindVideoCaptureStreamBufferNV`](../../docs/core_catalog/bindings/image.lm2#L40524):**

  ```lm2
  image.gpu\sdl\glBindVideoCaptureStreamBufferNV(input_video_capture_slot input_stream input_frame_region input_offset)
  ```

  Источник: [SDL_opengl_glext.h:12215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12215) · [LMX adapter: image.lm2:40514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40514) · [gl.xml:7842](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7842)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e2d0006b8f44a15c).

  <a id="reading-method-capi_e2d0006b8f44a15c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindVideoCaptureStreamTextureNV`](../../docs/core_catalog/bindings/image.lm2#L40441)

  **Форма вызова [`glBindVideoCaptureStreamTextureNV`](../../docs/core_catalog/bindings/image.lm2#L40441):**

  ```lm2
  image.gpu\sdl\glBindVideoCaptureStreamTextureNV(input_video_capture_slot input_stream input_frame_region input_target input_texture)
  ```

  Источник: [SDL_opengl_glext.h:12216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12216) · [LMX adapter: image.lm2:40430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40430) · [gl.xml:7849](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7849)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_08f6fccffaf40760).

  <a id="reading-method-capi_08f6fccffaf40760"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEndVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9886)

  **Форма вызова [`glEndVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L9886):**

  ```lm2
  image.gpu\sdl\glEndVideoCaptureNV(input_video_capture_slot)
  ```

  Источник: [SDL_opengl_glext.h:12217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12217) · [LMX adapter: image.lm2:9876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9876) · [gl.xml:11928](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11928)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d28b86564184737).

  <a id="reading-method-capi_8d28b86564184737"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVideoCaptureStreamdvNV`](../../docs/core_catalog/bindings/image.lm2#L40589)

  **Форма вызова [`glGetVideoCaptureStreamdvNV`](../../docs/core_catalog/bindings/image.lm2#L40589):**

  ```lm2
  image.gpu\sdl\glGetVideoCaptureStreamdvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12221) · [LMX adapter: image.lm2:40579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40579) · [gl.xml:16167](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16167)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26a16c5c81dbe7da).

  <a id="reading-method-capi_26a16c5c81dbe7da"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVideoCaptureStreamfvNV`](../../docs/core_catalog/bindings/image.lm2#L40604)

  **Форма вызова [`glGetVideoCaptureStreamfvNV`](../../docs/core_catalog/bindings/image.lm2#L40604):**

  ```lm2
  image.gpu\sdl\glGetVideoCaptureStreamfvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12220) · [LMX adapter: image.lm2:40594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40594) · [gl.xml:16174](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16c47323120a714f).

  <a id="reading-method-capi_16c47323120a714f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVideoCaptureStreamivNV`](../../docs/core_catalog/bindings/image.lm2#L40689)

  **Форма вызова [`glGetVideoCaptureStreamivNV`](../../docs/core_catalog/bindings/image.lm2#L40689):**

  ```lm2
  image.gpu\sdl\glGetVideoCaptureStreamivNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12219) · [LMX adapter: image.lm2:40679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40679) · [gl.xml:16181](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16181)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d103706ab2e3a7d2).

  <a id="reading-method-capi_d103706ab2e3a7d2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVideoCaptureivNV`](../../docs/core_catalog/bindings/image.lm2#L34180)

  **Форма вызова [`glGetVideoCaptureivNV`](../../docs/core_catalog/bindings/image.lm2#L34180):**

  ```lm2
  image.gpu\sdl\glGetVideoCaptureivNV(input_video_capture_slot input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12218) · [LMX adapter: image.lm2:34171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34171) · [gl.xml:16188](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16188)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_596952fed3b4c88c).

  <a id="reading-method-capi_596952fed3b4c88c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLGPUInterlockNVX`](../../docs/core_catalog/bindings/image.lm2#L46101)

  **Форма вызова [`glLGPUInterlockNVX`](../../docs/core_catalog/bindings/image.lm2#L46101):**

  ```lm2
  image.gpu\sdl\glLGPUInterlockNVX()
  ```

  Источник: [SDL_opengl_glext.h:9832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9832) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f31bac6a537eefe).

  <a id="reading-method-capi_3f31bac6a537eefe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPresentFrameDualFillNV`](../../docs/core_catalog/bindings/image.lm2#L40242)

  **Форма вызова [`glPresentFrameDualFillNV`](../../docs/core_catalog/bindings/image.lm2#L40242):**

  ```lm2
  image.gpu\sdl\glPresentFrameDualFillNV(input_video_slot input_minPresentTime input_beginPresentTimeId input_presentDurationId input_type input_target0 input_fill0 input_target1 input_fill1 input_target2 input_fill2 input_target3 input_fill3)
  ```

  Источник: [SDL_opengl_glext.h:11163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11163) · [LMX adapter: image.lm2:40215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40215) · [gl.xml:20549](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20549)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1bf3eade1cbe7d42).

  <a id="reading-method-capi_1bf3eade1cbe7d42"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPresentFrameKeyedNV`](../../docs/core_catalog/bindings/image.lm2#L40268)

  **Форма вызова [`glPresentFrameKeyedNV`](../../docs/core_catalog/bindings/image.lm2#L40268):**

  ```lm2
  image.gpu\sdl\glPresentFrameKeyedNV(input_video_slot input_minPresentTime input_beginPresentTimeId input_presentDurationId input_type input_target0 input_fill0 input_key0 input_target1 input_fill1 input_key1)
  ```

  Источник: [SDL_opengl_glext.h:11162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11162) · [LMX adapter: image.lm2:40247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40247) · [gl.xml:20565](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20565)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_adbbbea1a8f31ee1).

  <a id="reading-method-capi_adbbbea1a8f31ee1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVDPAUFiniNV`](../../docs/core_catalog/bindings/image.lm2#L46186)

  **Форма вызова [`glVDPAUFiniNV`](../../docs/core_catalog/bindings/image.lm2#L46186):**

  ```lm2
  image.gpu\sdl\glVDPAUFiniNV()
  ```

  Источник: [SDL_opengl_glext.h:11793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11793) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de8c53f7ce456197).

  <a id="reading-method-capi_de8c53f7ce456197"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVDPAUGetSurfaceivNV`](../../docs/core_catalog/bindings/image.lm2#L43072)

  **Форма вызова [`glVDPAUGetSurfaceivNV`](../../docs/core_catalog/bindings/image.lm2#L43072):**

  ```lm2
  image.gpu\sdl\glVDPAUGetSurfaceivNV(input_surface input_pname input_count input_length input_values)
  ```

  Источник: [SDL_opengl_glext.h:11798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11798) · [LMX adapter: image.lm2:43059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43059) · [gl.xml:26690](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26690)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f224222a19f86a19).

  <a id="reading-method-capi_f224222a19f86a19"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVDPAUInitNV`](../../docs/core_catalog/bindings/image.lm2#L10144)

  **Форма вызова [`glVDPAUInitNV`](../../docs/core_catalog/bindings/image.lm2#L10144):**

  ```lm2
  image.gpu\sdl\glVDPAUInitNV(input_vdpDevice input_getProcAddress)
  ```

  Источник: [SDL_opengl_glext.h:11792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11792) · [LMX adapter: image.lm2:10138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10138) · [gl.xml:26698](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26698)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a618296e64415b1d).

  <a id="reading-method-capi_a618296e64415b1d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVDPAUIsSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9978)

  **Форма вызова [`glVDPAUIsSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9978):**

  ```lm2
  image.gpu\sdl\glVDPAUIsSurfaceNV(input_surface)
  ```

  Источник: [SDL_opengl_glext.h:11796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11796) · [LMX adapter: image.lm2:9973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9973) · [gl.xml:26703](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26703)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a77e07970cf4a2de).

  <a id="reading-method-capi_a77e07970cf4a2de"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVDPAUMapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L29751)

  **Форма вызова [`glVDPAUMapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L29751):**

  ```lm2
  image.gpu\sdl\glVDPAUMapSurfacesNV(input_numSurfaces input_surfaces)
  ```

  Источник: [SDL_opengl_glext.h:11800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11800) · [LMX adapter: image.lm2:29744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29744) · [gl.xml:26707](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26707)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23f0a3f9162d6b80).

  <a id="reading-method-capi_23f0a3f9162d6b80"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVDPAURegisterOutputSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L43211)

  **Форма вызова [`glVDPAURegisterOutputSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L43211):**

  ```lm2
  image.gpu\sdl\glVDPAURegisterOutputSurfaceNV(input_vdpSurface input_target input_numTextureNames input_textureNames)
  ```

  Источник: [SDL_opengl_glext.h:11795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11795) · [LMX adapter: image.lm2:43200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43200) · [gl.xml:26712](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26712)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_921974159bcf9c02).

  <a id="reading-method-capi_921974159bcf9c02"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVDPAURegisterVideoSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L43219)

  **Форма вызова [`glVDPAURegisterVideoSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L43219):**

  ```lm2
  image.gpu\sdl\glVDPAURegisterVideoSurfaceNV(input_vdpSurface input_target input_numTextureNames input_textureNames)
  ```

  Источник: [SDL_opengl_glext.h:11794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11794) · [LMX adapter: image.lm2:43200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43200) · [gl.xml:26719](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26719)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ed1b24081ef312b).

  <a id="reading-method-capi_8ed1b24081ef312b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVDPAURegisterVideoSurfaceWithPictureStructureNV`](../../docs/core_catalog/bindings/image.lm2#L43238)

  **Форма вызова [`glVDPAURegisterVideoSurfaceWithPictureStructureNV`](../../docs/core_catalog/bindings/image.lm2#L43238):**

  ```lm2
  image.gpu\sdl\glVDPAURegisterVideoSurfaceWithPictureStructureNV(input_vdpSurface input_target input_numTextureNames input_textureNames input_isFrameStructure)
  ```

  Источник: [SDL_opengl_glext.h:11809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11809) · [LMX adapter: image.lm2:43224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43224) · [gl.xml:26726](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26726)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5756ee2dc0440ec).

  <a id="reading-method-capi_d5756ee2dc0440ec"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVDPAUSurfaceAccessNV`](../../docs/core_catalog/bindings/image.lm2#L43054)

  **Форма вызова [`glVDPAUSurfaceAccessNV`](../../docs/core_catalog/bindings/image.lm2#L43054):**

  ```lm2
  image.gpu\sdl\glVDPAUSurfaceAccessNV(input_surface input_access)
  ```

  Источник: [SDL_opengl_glext.h:11799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11799) · [LMX adapter: image.lm2:43047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43047) · [gl.xml:26734](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26734)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_10297b55f3d7489d).

  <a id="reading-method-capi_10297b55f3d7489d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVDPAUUnmapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L29740)

  **Форма вызова [`glVDPAUUnmapSurfacesNV`](../../docs/core_catalog/bindings/image.lm2#L29740):**

  ```lm2
  image.gpu\sdl\glVDPAUUnmapSurfacesNV(input_numSurface input_surfaces)
  ```

  Источник: [SDL_opengl_glext.h:11801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11801) · [LMX adapter: image.lm2:29733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29733) · [gl.xml:26739](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26739)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1658335ed553f7b6).

  <a id="reading-method-capi_1658335ed553f7b6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVDPAUUnregisterSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9987)

  **Форма вызова [`glVDPAUUnregisterSurfaceNV`](../../docs/core_catalog/bindings/image.lm2#L9987):**

  ```lm2
  image.gpu\sdl\glVDPAUUnregisterSurfaceNV(input_surface)
  ```

  Источник: [SDL_opengl_glext.h:11797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11797) · [LMX adapter: image.lm2:9982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9982) · [gl.xml:26744](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26744)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd942aff28090087).

  <a id="reading-method-capi_cd942aff28090087"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L41986)

  **Форма вызова [`glVideoCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L41986):**

  ```lm2
  image.gpu\sdl\glVideoCaptureNV(input_video_capture_slot input_sequence_num input_capture_time)
  ```

  Источник: [SDL_opengl_glext.h:12222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12222) · [LMX adapter: image.lm2:41977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41977) · [gl.xml:29123](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29123)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_62a8993278f72345).

  <a id="reading-method-capi_62a8993278f72345"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVideoCaptureStreamParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L40769)

  **Форма вызова [`glVideoCaptureStreamParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L40769):**

  ```lm2
  image.gpu\sdl\glVideoCaptureStreamParameterdvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12225) · [LMX adapter: image.lm2:40759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40759) · [gl.xml:29129](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29129)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c47d1d30736bad3).

  <a id="reading-method-capi_4c47d1d30736bad3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVideoCaptureStreamParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L40798)

  **Форма вызова [`glVideoCaptureStreamParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L40798):**

  ```lm2
  image.gpu\sdl\glVideoCaptureStreamParameterfvNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12224) · [LMX adapter: image.lm2:40788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40788) · [gl.xml:29136](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29136)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1aee80803b91f7cd).

  <a id="reading-method-capi_1aee80803b91f7cd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVideoCaptureStreamParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L40813)

  **Форма вызова [`glVideoCaptureStreamParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L40813):**

  ```lm2
  image.gpu\sdl\glVideoCaptureStreamParameterivNV(input_video_capture_slot input_stream input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12223) · [LMX adapter: image.lm2:40803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40803) · [gl.xml:29143](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29143)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab6b9f0e29dfacba).

  <a id="reading-method-capi_ab6b9f0e29dfacba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="purpose-selection"></a>
## Выбор объектов и идентификаторы

Операции выбора связывают нарисованные объекты с числовыми именами. Имена и результат выбора позволяют определить, какие объекты попали в интересующую область.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buffer`, `size` | Выходной selection-буфер и его ёмкость в элементах. |
| `name`, `names`, `identifier`, `num`, `range` | Имя выбираемого объекта или диапазон создаваемых имён. |
| `mode`, `token`, `datatype`, `storagetype`, `components` | Режим selection/render либо описание генерируемого символа: тип данных, вид хранения и число компонентов. |

- [`image.gpu\glDeleteNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L24342)

  **Форма вызова [`glDeleteNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L24342):**

  ```lm2
  image.gpu\sdl\glDeleteNamesAMD(input_identifier input_num input_names)
  ```

  Источник: [SDL_opengl_glext.h:5934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5934) · [LMX adapter: image.lm2:24333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24333) · [gl.xml:10780](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10780)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dfe57c8e8cdacd75).

  <a id="reading-method-capi_dfe57c8e8cdacd75"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L24134)

  **Форма вызова [`glGenNamesAMD`](../../docs/core_catalog/bindings/image.lm2#L24134):**

  ```lm2
  image.gpu\sdl\glGenNamesAMD(input_identifier input_num input_names)
  ```

  Источник: [SDL_opengl_glext.h:5933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5933) · [LMX adapter: image.lm2:24125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24125) · [gl.xml:12870](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12870)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8314ba36fd3884be).

  <a id="reading-method-capi_8314ba36fd3884be"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenSymbolsEXT`](../../docs/core_catalog/bindings/image.lm2#L13172)

  **Форма вызова [`glGenSymbolsEXT`](../../docs/core_catalog/bindings/image.lm2#L13172):**

  ```lm2
  image.gpu\sdl\glGenSymbolsEXT(input_datatype input_storagetype input_range input_components)
  ```

  Источник: [SDL_opengl_glext.h:9297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9297) · [LMX adapter: image.lm2:13163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13163) · [gl.xml:12963](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12963)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_259285efcd54df8f).

  <a id="reading-method-capi_259285efcd54df8f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glInitNames`](../../docs/core_catalog/bindings/image.lm2#L46214)

  **Форма вызова [`glInitNames`](../../docs/core_catalog/bindings/image.lm2#L46214):**

  ```lm2
  image.gpu\sdl\glInitNames()
  ```

  Источник: [SDL_opengl.h:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1476) · [LMX adapter: image.lm2:46189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a36e2730e8c747b1).

  <a id="reading-method-capi_a36e2730e8c747b1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLoadName`](../../docs/core_catalog/bindings/image.lm2#L9270)

  **Форма вызова [`glLoadName`](../../docs/core_catalog/bindings/image.lm2#L9270):**

  ```lm2
  image.gpu\sdl\glLoadName(input_name)
  ```

  Источник: [SDL_opengl.h:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1478) · [LMX adapter: image.lm2:9265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9265) · [glLoadName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLoadName.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0386971c6f83ca3e).

  <a id="reading-method-capi_0386971c6f83ca3e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPassThrough`](../../docs/core_catalog/bindings/image.lm2#L7240)

  **Форма вызова [`glPassThrough`](../../docs/core_catalog/bindings/image.lm2#L7240):**

  ```lm2
  image.gpu\sdl\glPassThrough(input_token)
  ```

  Источник: [SDL_opengl.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1472) · [LMX adapter: image.lm2:7234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7234) · [glPassThrough.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPassThrough.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53cf5e0798c18dcf).

  <a id="reading-method-capi_53cf5e0798c18dcf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPassThroughxOES`](../../docs/core_catalog/bindings/image.lm2#L6586)

  **Форма вызова [`glPassThroughxOES`](../../docs/core_catalog/bindings/image.lm2#L6586):**

  ```lm2
  image.gpu\sdl\glPassThroughxOES(input_token)
  ```

  Источник: [SDL_opengl_glext.h:5598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5598) · [LMX adapter: image.lm2:6581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6581) · [gl.xml:20008](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20008)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87fc61a731f458a4).

  <a id="reading-method-capi_87fc61a731f458a4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPopName`](../../docs/core_catalog/bindings/image.lm2#L46240)

  **Форма вызова [`glPopName`](../../docs/core_catalog/bindings/image.lm2#L46240):**

  ```lm2
  image.gpu\sdl\glPopName()
  ```

  Источник: [SDL_opengl.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1482) · [LMX adapter: image.lm2:46189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46189)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_85f990fdf8dfbbf7).

  <a id="reading-method-capi_85f990fdf8dfbbf7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPushName`](../../docs/core_catalog/bindings/image.lm2#L9275)

  **Форма вызова [`glPushName`](../../docs/core_catalog/bindings/image.lm2#L9275):**

  ```lm2
  image.gpu\sdl\glPushName(input_name)
  ```

  Источник: [SDL_opengl.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1480) · [LMX adapter: image.lm2:9265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9265) · [glPushName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPushName.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_885dea56f973d072).

  <a id="reading-method-capi_885dea56f973d072"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glRenderMode`](../../docs/core_catalog/bindings/image.lm2#L5723)

  **Форма вызова [`glRenderMode`](../../docs/core_catalog/bindings/image.lm2#L5723):**

  ```lm2
  image.gpu\sdl\glRenderMode(input_mode)
  ```

  <a id="worked-capi_ff9de020440cf6a6"></a>
  **Пример на LMX · `glRenderMode`**

  Соберём входные данные для `glRenderMode` в одном описании метода.

  ```lm2
  ReadGlRenderMode:
      mode :image.gpu\sdl\GLenum
      return: image.gpu\sdl\GLAPI_GLint_GLAPIENTRY
      run:
          return: image.gpu\sdl\glRenderMode(mode)
  ```

  При вызове `run` получим значение типа `GLAPI_GLint_GLAPIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-866) · [LMX adapter: image.lm2:5717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5717) · [glRenderMode.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRenderMode.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff9de020440cf6a6).

  <a id="reading-method-capi_ff9de020440cf6a6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSelectBuffer`](../../docs/core_catalog/bindings/image.lm2#L29136)

  **Форма вызова [`glSelectBuffer`](../../docs/core_catalog/bindings/image.lm2#L29136):**

  ```lm2
  image.gpu\sdl\glSelectBuffer(input_size input_buffer)
  ```

  Источник: [SDL_opengl.h:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1474) · [LMX adapter: image.lm2:29129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29129) · [glSelectBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSelectBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1fa51d37b8bdc57).

  <a id="reading-method-capi_e1fa51d37b8bdc57"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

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

- [`image.gpu\sdtx_canvas`](../../docs/core_catalog/bindings/image.lm2#L54364)

  установить новый размер виртуального холста в пикселях экрана

  **Форма вызова [`sdtx_canvas`](../../docs/core_catalog/bindings/image.lm2#L54364):**

  ```lm2
  image.gpu\sokol\sdtx_canvas(input_w input_h)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4522) · [LMX adapter: image.lm2:54358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54358)

  Источник: [sokol_debugtext.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-727) · [LMX adapter: image.lm2:54358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54358) · [sokol_debugtext.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-728) · [LMX adapter: image.lm2:54358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54358)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1b243b73f44475aa).

  <a id="reading-method-capi_1b243b73f44475aa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_color1i`](../../docs/core_catalog/bindings/image.lm2#L57780)

  **Форма вызова [`sdtx_color1i`](../../docs/core_catalog/bindings/image.lm2#L57780):**

  ```lm2
  image.gpu\sokol\sdtx_color1i(input_rgba)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4649) · [LMX adapter: image.lm2:57776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57776)

  Источник: [sokol_debugtext.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-748) · [LMX adapter: image.lm2:57776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57776)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5ad1044ab21486a2).

  <a id="reading-method-capi_5ad1044ab21486a2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_color3b`](../../docs/core_catalog/bindings/image.lm2#L57861)

  установить текущий цвет текста

  **Форма вызова [`sdtx_color3b`](../../docs/core_catalog/bindings/image.lm2#L57861):**

  ```lm2
  image.gpu\sokol\sdtx_color3b(input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4617) · [LMX adapter: image.lm2:57854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57854)

  Источник: [sokol_debugtext.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-743) · [LMX adapter: image.lm2:57854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57854) · [sokol_debugtext.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-744) · [LMX adapter: image.lm2:57854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57854)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6bec9442227d3dbe).

  <a id="reading-method-capi_6bec9442227d3dbe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_color3f`](../../docs/core_catalog/bindings/image.lm2#L54296)

  **Форма вызова [`sdtx_color3f`](../../docs/core_catalog/bindings/image.lm2#L54296):**

  ```lm2
  image.gpu\sokol\sdtx_color3f(input_r input_g input_b)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4625) · [LMX adapter: image.lm2:54290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54290)

  Источник: [sokol_debugtext.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-745) · [LMX adapter: image.lm2:54290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54290)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0a9c2a9e3046e7b7).

  <a id="reading-method-capi_0a9c2a9e3046e7b7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_color4b`](../../docs/core_catalog/bindings/image.lm2#L57911)

  **Форма вызова [`sdtx_color4b`](../../docs/core_catalog/bindings/image.lm2#L57911):**

  ```lm2
  image.gpu\sokol\sdtx_color4b(input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4633) · [LMX adapter: image.lm2:57904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57904)

  Источник: [sokol_debugtext.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-746) · [LMX adapter: image.lm2:57904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57904)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5f0110e15f8740ae).

  <a id="reading-method-capi_5f0110e15f8740ae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_color4f`](../../docs/core_catalog/bindings/image.lm2#L54327)

  **Форма вызова [`sdtx_color4f`](../../docs/core_catalog/bindings/image.lm2#L54327):**

  ```lm2
  image.gpu\sokol\sdtx_color4f(input_r input_g input_b input_a)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4641) · [LMX adapter: image.lm2:54320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54320)

  Источник: [sokol_debugtext.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-747) · [LMX adapter: image.lm2:54320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54320)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1f90e5c76e116490).

  <a id="reading-method-capi_1f90e5c76e116490"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_context_draw`](../../docs/core_catalog/bindings/image.lm2#L56950)

  **Форма вызова [`sdtx_context_draw`](../../docs/core_catalog/bindings/image.lm2#L56950):**

  ```lm2
  image.gpu\sokol\sdtx_context_draw(input_ctx)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4731) · [LMX adapter: image.lm2:56946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56946)

  Источник: [sokol_debugtext.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-717) · [LMX adapter: image.lm2:56946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56946)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9d159c9f4d3865db).

  <a id="reading-method-capi_9d159c9f4d3865db"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L55291)

  **Форма вызова [`sdtx_context_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L55291):**

  ```lm2
  image.gpu\sokol\sdtx_context_draw_layer(input_ctx input_layer_id)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4747) · [LMX adapter: image.lm2:55285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55285)

  Источник: [sokol_debugtext.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-719) · [LMX adapter: image.lm2:55285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55285) · [sokol_debugtext.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-719) · [LMX adapter: image.lm2:55285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55285)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_978a90d1e255b643).

  <a id="reading-method-capi_978a90d1e255b643"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_crlf`](../../docs/core_catalog/bindings/image.lm2#L56231)

  **Форма вызова [`sdtx_crlf`](../../docs/core_catalog/bindings/image.lm2#L56231):**

  ```lm2
  image.gpu\sokol\sdtx_crlf()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4608) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  Источник: [sokol_debugtext.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-741) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_dc4c2b0a6d97fb84).

  <a id="reading-method-capi_dc4c2b0a6d97fb84"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_default_context`](../../docs/core_catalog/bindings/image.lm2#L55961)

  **Форма вызова [`sdtx_default_context`](../../docs/core_catalog/bindings/image.lm2#L55961):**

  ```lm2
  image.gpu\sokol\sdtx_default_context()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4501) · [LMX adapter: image.lm2:55956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55956)

  Источник: [sokol_debugtext.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-713) · [LMX adapter: image.lm2:55956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55956)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_589bfb39595d12d6).

  <a id="reading-method-capi_589bfb39595d12d6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L56955)

  **Форма вызова [`sdtx_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L56955):**

  ```lm2
  image.gpu\sokol\sdtx_destroy_context(input_ctx)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4473) · [LMX adapter: image.lm2:56946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56946)

  Источник: [sokol_debugtext.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-710) · [LMX adapter: image.lm2:56946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56946)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d1b7aaddb5dce3ca).

  <a id="reading-method-capi_d1b7aaddb5dce3ca"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_draw`](../../docs/core_catalog/bindings/image.lm2#L56237)

  function рисования (вызов внутри прохода рендеринга sokol-gfx)

  **Форма вызова [`sdtx_draw`](../../docs/core_catalog/bindings/image.lm2#L56237):**

  ```lm2
  image.gpu\sokol\sdtx_draw()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4723) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  Источник: [sokol_debugtext.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-715) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185) · [sokol_debugtext.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-716) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c338f542c7e21e39).

  <a id="reading-method-capi_c338f542c7e21e39"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L54633)

  **Форма вызова [`sdtx_draw_layer`](../../docs/core_catalog/bindings/image.lm2#L54633):**

  ```lm2
  image.gpu\sokol\sdtx_draw_layer(input_layer_id)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4739) · [LMX adapter: image.lm2:54629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54629)

  Источник: [sokol_debugtext.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-718) · [LMX adapter: image.lm2:54629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54629) · [sokol_debugtext.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-718) · [LMX adapter: image.lm2:54629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54629)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_15b06f2fd6ab3c66).

  <a id="reading-method-capi_15b06f2fd6ab3c66"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_font`](../../docs/core_catalog/bindings/image.lm2#L54593)

  переключиться на другой шрифт

  **Форма вызова [`sdtx_font`](../../docs/core_catalog/bindings/image.lm2#L54593):**

  ```lm2
  image.gpu\sokol\sdtx_font(input_font_index)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4513) · [LMX adapter: image.lm2:54588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54588)

  Источник: [sokol_debugtext.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-724) · [LMX adapter: image.lm2:54588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54588) · [sokol_debugtext.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-725) · [LMX adapter: image.lm2:54588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54588)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ef0e67f19d58f34e).

  <a id="reading-method-capi_ef0e67f19d58f34e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_font_c64`](../../docs/core_catalog/bindings/image.lm2#L55974)

  **Форма вызова [`sdtx_font_c64`](../../docs/core_catalog/bindings/image.lm2#L55974):**

  ```lm2
  image.gpu\sokol\sdtx_font_c64()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4451) · [LMX adapter: image.lm2:55969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55969)

  Источник: [sokol_debugtext.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-705) · [LMX adapter: image.lm2:55969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55969)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9750597071322422).

  <a id="reading-method-capi_9750597071322422"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_font_cpc`](../../docs/core_catalog/bindings/image.lm2#L55979)

  **Форма вызова [`sdtx_font_cpc`](../../docs/core_catalog/bindings/image.lm2#L55979):**

  ```lm2
  image.gpu\sokol\sdtx_font_cpc()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4446) · [LMX adapter: image.lm2:55969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55969)

  Источник: [sokol_debugtext.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-704) · [LMX adapter: image.lm2:55969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55969)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ad2b724a0d363f6e).

  <a id="reading-method-capi_ad2b724a0d363f6e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_font_kc853`](../../docs/core_catalog/bindings/image.lm2#L55985)

  встроенные данные шрифта (используйте для заполнения sdtx_desc.font[])

  **Форма вызова [`sdtx_font_kc853`](../../docs/core_catalog/bindings/image.lm2#L55985):**

  ```lm2
  image.gpu\sokol\sdtx_font_kc853()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4431) · [LMX adapter: image.lm2:55969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55969)

  Источник: [sokol_debugtext.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-700) · [LMX adapter: image.lm2:55969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55969) · [sokol_debugtext.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-701) · [LMX adapter: image.lm2:55969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55969)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1c124ff15efc715e).

  <a id="reading-method-capi_1c124ff15efc715e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_font_kc854`](../../docs/core_catalog/bindings/image.lm2#L55990)

  **Форма вызова [`sdtx_font_kc854`](../../docs/core_catalog/bindings/image.lm2#L55990):**

  ```lm2
  image.gpu\sokol\sdtx_font_kc854()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4436) · [LMX adapter: image.lm2:55969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55969)

  Источник: [sokol_debugtext.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-702) · [LMX adapter: image.lm2:55969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55969)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a95e7f4998967af1).

  <a id="reading-method-capi_a95e7f4998967af1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_font_oric`](../../docs/core_catalog/bindings/image.lm2#L55995)

  **Форма вызова [`sdtx_font_oric`](../../docs/core_catalog/bindings/image.lm2#L55995):**

  ```lm2
  image.gpu\sokol\sdtx_font_oric()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4456) · [LMX adapter: image.lm2:55969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55969)

  Источник: [sokol_debugtext.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-706) · [LMX adapter: image.lm2:55969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55969)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2310b78e995a933e).

  <a id="reading-method-capi_2310b78e995a933e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_font_z1013`](../../docs/core_catalog/bindings/image.lm2#L56000)

  **Форма вызова [`sdtx_font_z1013`](../../docs/core_catalog/bindings/image.lm2#L56000):**

  ```lm2
  image.gpu\sokol\sdtx_font_z1013()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4441) · [LMX adapter: image.lm2:55969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55969)

  Источник: [sokol_debugtext.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-703) · [LMX adapter: image.lm2:55969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55969)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_18148aed3c977434).

  <a id="reading-method-capi_18148aed3c977434"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_get_cleared_fmt_buffer`](../../docs/core_catalog/bindings/image.lm2#L56009)

  Помощник по binding языка: получить внутренний buffer format printf

  **Форма вызова [`sdtx_get_cleared_fmt_buffer`](../../docs/core_catalog/bindings/image.lm2#L56009):**

  ```lm2
  image.gpu\sokol\sdtx_get_cleared_fmt_buffer()
  ```

  <a id="worked-capi_f5daf4dc9ed8cedf"></a>
  **Пример на LMX · `sdtx_get_cleared_fmt_buffer`**

  Соберём входные данные для `sdtx_get_cleared_fmt_buffer` в одном описании метода.

  ```lm2
  ReadSdtxGetClearedFmtBuffer:
      return: image.gpu\sokol\sdtx_range
      run:
          return: image.gpu\sokol\sdtx_get_cleared_fmt_buffer()
  ```

  При вызове `run` получим значение типа `sdtx_range`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [sokol_debugtext.h:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4713) · [LMX adapter: image.lm2:56003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56003)

  Источник: [sokol_debugtext.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-757) · [LMX adapter: image.lm2:56003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56003) · [sokol_debugtext.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-758) · [LMX adapter: image.lm2:56003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56003)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f5daf4dc9ed8cedf).

  <a id="reading-method-capi_f5daf4dc9ed8cedf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_get_context`](../../docs/core_catalog/bindings/image.lm2#L55966)

  **Форма вызова [`sdtx_get_context`](../../docs/core_catalog/bindings/image.lm2#L55966):**

  ```lm2
  image.gpu\sokol\sdtx_get_context()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4496) · [LMX adapter: image.lm2:55956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55956)

  Источник: [sokol_debugtext.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-712) · [LMX adapter: image.lm2:55956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55956)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_eed6e1cce0f2ccae).

  <a id="reading-method-capi_eed6e1cce0f2ccae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_home`](../../docs/core_catalog/bindings/image.lm2#L56243)

  function перемещения курсора (относительно начала координат в символьной сетке)

  **Форма вызова [`sdtx_home`](../../docs/core_catalog/bindings/image.lm2#L56243):**

  ```lm2
  image.gpu\sokol\sdtx_home()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4549) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  Источник: [sokol_debugtext.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-733) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185) · [sokol_debugtext.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-734) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_093d3a6c6fa8a54a).

  <a id="reading-method-capi_093d3a6c6fa8a54a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_layer`](../../docs/core_catalog/bindings/image.lm2#L54639)

  переключить слой рендеринга

  **Форма вызова [`sdtx_layer`](../../docs/core_catalog/bindings/image.lm2#L54639):**

  ```lm2
  image.gpu\sokol\sdtx_layer(input_layer_id)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4505) · [LMX adapter: image.lm2:54629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54629)

  Источник: [sokol_debugtext.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-721) · [LMX adapter: image.lm2:54629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54629) · [sokol_debugtext.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-722) · [LMX adapter: image.lm2:54629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54629)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a201bc2aea883220).

  <a id="reading-method-capi_a201bc2aea883220"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_make_context`](../../docs/core_catalog/bindings/image.lm2#L56501)

  контекстные function

  **Форма вызова [`sdtx_make_context`](../../docs/core_catalog/bindings/image.lm2#L56501):**

  ```lm2
  image.gpu\sokol\sdtx_make_context(input_desc)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4461) · [LMX adapter: image.lm2:56494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56494)

  Источник: [sokol_debugtext.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-708) · [LMX adapter: image.lm2:56494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56494) · [sokol_debugtext.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-709) · [LMX adapter: image.lm2:56494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56494)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_61786012798584d1).

  <a id="reading-method-capi_61786012798584d1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_move`](../../docs/core_catalog/bindings/image.lm2#L54200)

  **Форма вызова [`sdtx_move`](../../docs/core_catalog/bindings/image.lm2#L54200):**

  ```lm2
  image.gpu\sokol\sdtx_move(input_dx input_dy)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4583) · [LMX adapter: image.lm2:54195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54195)

  Источник: [sokol_debugtext.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-738) · [LMX adapter: image.lm2:54195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54195) · [sokol_debugtext.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-738) · [LMX adapter: image.lm2:54195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54195)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5772101e93494b4b).

  <a id="reading-method-capi_5772101e93494b4b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_move_x`](../../docs/core_catalog/bindings/image.lm2#L54208)

  **Форма вызова [`sdtx_move_x`](../../docs/core_catalog/bindings/image.lm2#L54208):**

  ```lm2
  image.gpu\sokol\sdtx_move_x(input_dx)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4592) · [LMX adapter: image.lm2:54204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54204)

  Источник: [sokol_debugtext.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-739) · [LMX adapter: image.lm2:54204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54204) · [sokol_debugtext.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-739) · [LMX adapter: image.lm2:54204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54204)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_201be948beb789c9).

  <a id="reading-method-capi_201be948beb789c9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_move_y`](../../docs/core_catalog/bindings/image.lm2#L54216)

  **Форма вызова [`sdtx_move_y`](../../docs/core_catalog/bindings/image.lm2#L54216):**

  ```lm2
  image.gpu\sokol\sdtx_move_y(input_dy)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4600) · [LMX adapter: image.lm2:54212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54212)

  Источник: [sokol_debugtext.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-740) · [LMX adapter: image.lm2:54212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54212) · [sokol_debugtext.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-740) · [LMX adapter: image.lm2:54212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54212)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8ab59d57a4895e3a).

  <a id="reading-method-capi_8ab59d57a4895e3a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_origin`](../../docs/core_catalog/bindings/image.lm2#L54382)

  установить новое начало координат в сетке символов

  **Форма вызова [`sdtx_origin`](../../docs/core_catalog/bindings/image.lm2#L54382):**

  ```lm2
  image.gpu\sokol\sdtx_origin(input_x input_y)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4540) · [LMX adapter: image.lm2:54376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54376)

  Источник: [sokol_debugtext.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-730) · [LMX adapter: image.lm2:54376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54376) · [sokol_debugtext.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-731) · [LMX adapter: image.lm2:54376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54376)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_203dc6b697e9ade7).

  <a id="reading-method-capi_203dc6b697e9ade7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_pos`](../../docs/core_catalog/bindings/image.lm2#L54388)

  **Форма вызова [`sdtx_pos`](../../docs/core_catalog/bindings/image.lm2#L54388):**

  ```lm2
  image.gpu\sokol\sdtx_pos(input_x input_y)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4558) · [LMX adapter: image.lm2:54376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54376)

  Источник: [sokol_debugtext.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-735) · [LMX adapter: image.lm2:54376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54376)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_644b59e63d606722).

  <a id="reading-method-capi_644b59e63d606722"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_pos_x`](../../docs/core_catalog/bindings/image.lm2#L54372)

  **Форма вызова [`sdtx_pos_x`](../../docs/core_catalog/bindings/image.lm2#L54372):**

  ```lm2
  image.gpu\sokol\sdtx_pos_x(input_x)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4567) · [LMX adapter: image.lm2:54368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54368)

  Источник: [sokol_debugtext.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-736) · [LMX adapter: image.lm2:54368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54368)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1908f83534139a83).

  <a id="reading-method-capi_1908f83534139a83"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_pos_y`](../../docs/core_catalog/bindings/image.lm2#L54561)

  **Форма вызова [`sdtx_pos_y`](../../docs/core_catalog/bindings/image.lm2#L54561):**

  ```lm2
  image.gpu\sokol\sdtx_pos_y(input_y)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4575) · [LMX adapter: image.lm2:54557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54557)

  Источник: [sokol_debugtext.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-737) · [LMX adapter: image.lm2:54557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54557)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7eb3a91df056ef72).

  <a id="reading-method-capi_7eb3a91df056ef72"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_printf`](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3f19a11d23165678)

  **Форма вызова `sdtx_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [sokol_debugtext.h:4700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4700) · [Описание LMX: graphics_sokol.lmx:2183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_sokol.lmx&lang=ru#line-2183)

  Источник: [sokol_debugtext.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-754) · [Описание LMX: graphics_sokol.lmx:2183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_sokol.lmx&lang=ru#line-2183)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3f19a11d23165678).

  <a id="reading-method-capi_3f19a11d23165678"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_putc`](../../docs/core_catalog/bindings/image.lm2#L54044)

  рендеринг текста

  **Форма вызова [`sdtx_putc`](../../docs/core_catalog/bindings/image.lm2#L54044):**

  ```lm2
  image.gpu\sokol\sdtx_putc(input_c)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4657) · [LMX adapter: image.lm2:54039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54039)

  Источник: [sokol_debugtext.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-750) · [LMX adapter: image.lm2:54039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54039) · [sokol_debugtext.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-751) · [LMX adapter: image.lm2:54039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54039)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0636c408909c897a).

  <a id="reading-method-capi_0636c408909c897a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_putr`](../../docs/core_catalog/bindings/image.lm2#L54670)

  **Форма вызова [`sdtx_putr`](../../docs/core_catalog/bindings/image.lm2#L54670):**

  ```lm2
  image.gpu\sokol\sdtx_putr(input_str input_len)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4676) · [LMX adapter: image.lm2:54664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54664)

  Источник: [sokol_debugtext.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-753) · [LMX adapter: image.lm2:54664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54664) · [sokol_debugtext.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-753) · [LMX adapter: image.lm2:54664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54664)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_96a532c193633905).

  <a id="reading-method-capi_96a532c193633905"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_puts`](../../docs/core_catalog/bindings/image.lm2#L54131)

  **Форма вызова [`sdtx_puts`](../../docs/core_catalog/bindings/image.lm2#L54131):**

  ```lm2
  image.gpu\sokol\sdtx_puts(input_str)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4665) · [LMX adapter: image.lm2:54115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54115)

  Источник: [sokol_debugtext.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-752) · [LMX adapter: image.lm2:54115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54115)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0649b9dc2dca3ce5).

  <a id="reading-method-capi_0649b9dc2dca3ce5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_set_context`](../../docs/core_catalog/bindings/image.lm2#L56960)

  **Форма вызова [`sdtx_set_context`](../../docs/core_catalog/bindings/image.lm2#L56960):**

  ```lm2
  image.gpu\sokol\sdtx_set_context(input_ctx)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4485) · [LMX adapter: image.lm2:56946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56946)

  Источник: [sokol_debugtext.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-711) · [LMX adapter: image.lm2:56946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56946)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bf10a822c4e5deec).

  <a id="reading-method-capi_bf10a822c4e5deec"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_setup`](../../docs/core_catalog/bindings/image.lm2#L56511)

  инициализация/выключение

  **Форма вызова [`sdtx_setup`](../../docs/core_catalog/bindings/image.lm2#L56511):**

  ```lm2
  image.gpu\sokol\sdtx_setup(input_desc)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4408) · [LMX adapter: image.lm2:56506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56506)

  Источник: [sokol_debugtext.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-696) · [LMX adapter: image.lm2:56506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56506) · [sokol_debugtext.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-697) · [LMX adapter: image.lm2:56506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56506)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3a78e512e288d930).

  <a id="reading-method-capi_3a78e512e288d930"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_shutdown`](../../docs/core_catalog/bindings/image.lm2#L56248)

  **Форма вызова [`sdtx_shutdown`](../../docs/core_catalog/bindings/image.lm2#L56248):**

  ```lm2
  image.gpu\sokol\sdtx_shutdown()
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4420) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  Источник: [sokol_debugtext.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-698) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7dd2b9d55b20b83a).

  <a id="reading-method-capi_7dd2b9d55b20b83a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sdtx_vprintf`](../../docs/core_catalog/bindings/image.lm2#L54704)

  **Форма вызова [`sdtx_vprintf`](../../docs/core_catalog/bindings/image.lm2#L54704):**

  ```lm2
  image.gpu\sokol\sdtx_vprintf(input_fmt input_args)
  ```

  **Реализация в заголовке:** [sokol_debugtext.h:4690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-4690) · [LMX adapter: image.lm2:54697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54697)

  Источник: [sokol_debugtext.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_debugtext.h&lang=ru#line-755) · [LMX adapter: image.lm2:54697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54697)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fe3196d5d07f52ad).

  <a id="reading-method-capi_fe3196d5d07f52ad"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="purpose-timing"></a>
## Время и счётчики кадров

Счётчики времени измеряют интервалы, а сведения о кадрах помогают связать их с циклом приложения. Сохраните два отсчёта одной шкалы и преобразуйте их разность в нужную единицу времени.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ticks`, `start_ticks`, `old_ticks`, `new_ticks`, `frame_ticks`, `last_time` | Значения таймера: начало/конец интервала, длительность кадра или сохранённый предыдущий момент. Разность ticks переводится в выбранные единицы соответствующим методом. |

- [`image.gpu\stm_diff`](../../docs/core_catalog/bindings/image.lm2#L57805)

  **Форма вызова [`stm_diff`](../../docs/core_catalog/bindings/image.lm2#L57805):**

  ```lm2
  image.gpu\sokol\stm_diff(input_new_ticks input_old_ticks)
  ```

  **Реализация в заголовке:** [sokol_time.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-250) · [LMX adapter: image.lm2:57799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57799)

  Источник: [sokol_time.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-130) · [LMX adapter: image.lm2:57799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57799) · [sokol_time.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-130) · [LMX adapter: image.lm2:57799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57799)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_92a4a1aa930f5163).

  <a id="reading-method-capi_92a4a1aa930f5163"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\stm_laptime`](../../docs/core_catalog/bindings/image.lm2#L56883)

  **Форма вызова [`stm_laptime`](../../docs/core_catalog/bindings/image.lm2#L56883):**

  ```lm2
  image.gpu\sokol\stm_laptime(input_last_time)
  ```

  **Реализация в заголовке:** [sokol_time.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-263) · [LMX adapter: image.lm2:56878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56878)

  Источник: [sokol_time.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-132) · [LMX adapter: image.lm2:56878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56878) · [sokol_time.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-132) · [LMX adapter: image.lm2:56878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56878)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_766ba63b960c2ded).

  <a id="reading-method-capi_766ba63b960c2ded"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\stm_ms`](../../docs/core_catalog/bindings/image.lm2#L57823)

  **Форма вызова [`stm_ms`](../../docs/core_catalog/bindings/image.lm2#L57823):**

  ```lm2
  image.gpu\sokol\stm_ms(input_ticks)
  ```

  **Реализация в заголовке:** [sokol_time.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-307) · [LMX adapter: image.lm2:57818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57818)

  Источник: [sokol_time.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-135) · [LMX adapter: image.lm2:57818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57818) · [sokol_time.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-135) · [LMX adapter: image.lm2:57818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57818)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_eccd8e7cba61f777).

  <a id="reading-method-capi_eccd8e7cba61f777"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\stm_now`](../../docs/core_catalog/bindings/image.lm2#L56182)

  **Форма вызова [`stm_now`](../../docs/core_catalog/bindings/image.lm2#L56182):**

  ```lm2
  image.gpu\sokol\stm_now()
  ```

  **Реализация в заголовке:** [sokol_time.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-229) · [LMX adapter: image.lm2:56171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56171)

  Источник: [sokol_time.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-129) · [LMX adapter: image.lm2:56171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56171)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c8173e9ca0ee1262).

  <a id="reading-method-capi_c8173e9ca0ee1262"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\stm_ns`](../../docs/core_catalog/bindings/image.lm2#L57828)

  **Форма вызова [`stm_ns`](../../docs/core_catalog/bindings/image.lm2#L57828):**

  ```lm2
  image.gpu\sokol\stm_ns(input_ticks)
  ```

  **Реализация в заголовке:** [sokol_time.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-315) · [LMX adapter: image.lm2:57818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57818)

  Источник: [sokol_time.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-137) · [LMX adapter: image.lm2:57818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57818) · [sokol_time.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-137) · [LMX adapter: image.lm2:57818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57818)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9a4884222a1a3e19).

  <a id="reading-method-capi_9a4884222a1a3e19"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\stm_round_to_common_refresh_rate`](../../docs/core_catalog/bindings/image.lm2#L57795)

  **Форма вызова [`stm_round_to_common_refresh_rate`](../../docs/core_catalog/bindings/image.lm2#L57795):**

  ```lm2
  image.gpu\sokol\stm_round_to_common_refresh_rate(input_frame_ticks)
  ```

  <a id="worked-capi_9f09852af8c33a50"></a>
  **Пример на LMX · `stm_round_to_common_refresh_rate`**

  Сравним результат `stm_round_to_common_refresh_rate` с порогом 16, включая саму границу.

  ```lm2
  measured :uint64_t image.gpu\sokol\stm_round_to_common_refresh_rate(frame_ticks)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [sokol_time.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-289) · [LMX adapter: image.lm2:57790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57790)

  Источник: [sokol_time.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-133) · [LMX adapter: image.lm2:57790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57790) · [sokol_time.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-133) · [LMX adapter: image.lm2:57790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57790)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9f09852af8c33a50).

  <a id="reading-method-capi_9f09852af8c33a50"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\stm_sec`](../../docs/core_catalog/bindings/image.lm2#L57833)

  **Форма вызова [`stm_sec`](../../docs/core_catalog/bindings/image.lm2#L57833):**

  ```lm2
  image.gpu\sokol\stm_sec(input_ticks)
  ```

  **Реализация в заголовке:** [sokol_time.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-303) · [LMX adapter: image.lm2:57818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57818)

  Источник: [sokol_time.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-134) · [LMX adapter: image.lm2:57818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57818) · [sokol_time.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-134) · [LMX adapter: image.lm2:57818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57818)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_73339a629a394836).

  <a id="reading-method-capi_73339a629a394836"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\stm_setup`](../../docs/core_catalog/bindings/image.lm2#L56417)

  **Форма вызова [`stm_setup`](../../docs/core_catalog/bindings/image.lm2#L56417):**

  ```lm2
  image.gpu\sokol\stm_setup()
  ```

  **Реализация в заголовке:** [sokol_time.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-211) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  Источник: [sokol_time.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-128) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b78c514d2e08d6aa).

  <a id="reading-method-capi_b78c514d2e08d6aa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\stm_since`](../../docs/core_catalog/bindings/image.lm2#L57814)

  **Форма вызова [`stm_since`](../../docs/core_catalog/bindings/image.lm2#L57814):**

  ```lm2
  image.gpu\sokol\stm_since(input_start_ticks)
  ```

  **Реализация в заголовке:** [sokol_time.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-259) · [LMX adapter: image.lm2:57809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57809)

  Источник: [sokol_time.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-131) · [LMX adapter: image.lm2:57809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57809) · [sokol_time.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-131) · [LMX adapter: image.lm2:57809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57809)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_aa3bf4e26801c1a4).

  <a id="reading-method-capi_aa3bf4e26801c1a4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\stm_us`](../../docs/core_catalog/bindings/image.lm2#L57838)

  **Форма вызова [`stm_us`](../../docs/core_catalog/bindings/image.lm2#L57838):**

  ```lm2
  image.gpu\sokol\stm_us(input_ticks)
  ```

  **Реализация в заголовке:** [sokol_time.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-311) · [LMX adapter: image.lm2:57818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57818)

  Источник: [sokol_time.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-136) · [LMX adapter: image.lm2:57818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57818) · [sokol_time.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_time.h&lang=ru#line-136) · [LMX adapter: image.lm2:57818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57818)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e89aa00c0473c88d).

  <a id="reading-method-capi_e89aa00c0473c88d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="purpose-arguments"></a>
## Параметры приложения

Аргументы приложения доступны как пары ключ–значение. После настройки разбора можно перечислять пары, проверять наличие ключа и получать его значение.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `desc` | Описание параметров запуска приложения. |
| `key`, `val`, `def`, `index` | Ключ параметра, искомое значение, значение по умолчанию и номер записи при перечислении. |

- [`image.gpu\sargs_boolean`](../../docs/core_catalog/bindings/image.lm2#L54086)

  вернуть true, если значение ключа равно "true", "yes", "on"  или существующий ключ не имеет значения

  **Форма вызова [`sargs_boolean`](../../docs/core_catalog/bindings/image.lm2#L54086):**

  ```lm2
  image.gpu\sokol\sargs_boolean(input_key)
  ```

  **Реализация в заголовке:** [sokol_args.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-842) · [LMX adapter: image.lm2:54080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54080)

  Источник: [sokol_args.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-350) · [LMX adapter: image.lm2:54080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54080) · [sokol_args.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-351) · [LMX adapter: image.lm2:54080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54080)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fe8abf2eb106b130).

  <a id="reading-method-capi_fe8abf2eb106b130"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sargs_equals`](../../docs/core_catalog/bindings/image.lm2#L54103)

  вернуть true, если val arg соответствует значению, связанному с ключом

  **Форма вызова [`sargs_equals`](../../docs/core_catalog/bindings/image.lm2#L54103):**

  ```lm2
  image.gpu\sokol\sargs_equals(input_key input_val)
  ```

  **Реализация в заголовке:** [sokol_args.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-837) · [LMX adapter: image.lm2:54096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54096)

  Источник: [sokol_args.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-348) · [LMX adapter: image.lm2:54096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54096) · [sokol_args.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-349) · [LMX adapter: image.lm2:54096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54096)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_dee5fc551c304078).

  <a id="reading-method-capi_dee5fc551c304078"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sargs_exists`](../../docs/core_catalog/bindings/image.lm2#L54092)

  проверить, существует ли argument по имени ключа

  **Форма вызова [`sargs_exists`](../../docs/core_catalog/bindings/image.lm2#L54092):**

  ```lm2
  image.gpu\sokol\sargs_exists(input_key)
  ```

  **Реализация в заголовке:** [sokol_args.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-811) · [LMX adapter: image.lm2:54080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54080)

  Источник: [sokol_args.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-342) · [LMX adapter: image.lm2:54080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54080) · [sokol_args.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-343) · [LMX adapter: image.lm2:54080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54080)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_994190245292b1f9).

  <a id="reading-method-capi_994190245292b1f9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sargs_find`](../../docs/core_catalog/bindings/image.lm2#L54076)

  получить index аргумента по имени ключа, вернуть -1, если он не существует

  **Форма вызова [`sargs_find`](../../docs/core_catalog/bindings/image.lm2#L54076):**

  ```lm2
  image.gpu\sokol\sargs_find(input_key)
  ```

  **Реализация в заголовке:** [sokol_args.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-776) · [LMX adapter: image.lm2:54070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54070)

  Источник: [sokol_args.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-352) · [LMX adapter: image.lm2:54070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54070) · [sokol_args.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-353) · [LMX adapter: image.lm2:54070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54070)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d63dee681f910296).

  <a id="reading-method-capi_d63dee681f910296"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sargs_isvalid`](../../docs/core_catalog/bindings/image.lm2#L55877)

  true между sargs_setup() и sargs_shutdown()

  **Форма вызова [`sargs_isvalid`](../../docs/core_catalog/bindings/image.lm2#L55877):**

  ```lm2
  image.gpu\sokol\sargs_isvalid()
  ```

  <a id="worked-capi_222b6bf6e6ff7fc2"></a>
  **Пример на LMX · `sargs_isvalid`**

  Сохраним ответ `sargs_isvalid` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sokol\sargs_isvalid()
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [sokol_args.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-772) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  Источник: [sokol_args.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-340) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829) · [sokol_args.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-341) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_222b6bf6e6ff7fc2).

  <a id="reading-method-capi_222b6bf6e6ff7fc2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sargs_key_at`](../../docs/core_catalog/bindings/image.lm2#L54609)

  получить ключевое имя argument по index или пустую string

  **Форма вызова [`sargs_key_at`](../../docs/core_catalog/bindings/image.lm2#L54609):**

  ```lm2
  image.gpu\sokol\sargs_key_at(input_index)
  ```

  **Реализация в заголовке:** [sokol_args.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-791) · [LMX adapter: image.lm2:54597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54597)

  Источник: [sokol_args.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-356) · [LMX adapter: image.lm2:54597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54597) · [sokol_args.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-357) · [LMX adapter: image.lm2:54597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7230a82a34f47566).

  <a id="reading-method-capi_7230a82a34f47566"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sargs_num_args`](../../docs/core_catalog/bindings/image.lm2#L55803)

  получить количество проанализированных argument

  **Форма вызова [`sargs_num_args`](../../docs/core_catalog/bindings/image.lm2#L55803):**

  ```lm2
  image.gpu\sokol\sargs_num_args()
  ```

  **Реализация в заголовке:** [sokol_args.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-786) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  Источник: [sokol_args.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-354) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761) · [sokol_args.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-355) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e48bd3f1f2923583).

  <a id="reading-method-capi_e48bd3f1f2923583"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sargs_setup`](../../docs/core_catalog/bindings/image.lm2#L56468)

  настройка сокол-args

  **Форма вызова [`sargs_setup`](../../docs/core_catalog/bindings/image.lm2#L56468):**

  ```lm2
  image.gpu\sokol\sargs_setup(input_desc)
  ```

  **Реализация в заголовке:** [sokol_args.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-737) · [LMX adapter: image.lm2:56463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56463)

  Источник: [sokol_args.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-336) · [LMX adapter: image.lm2:56463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56463) · [sokol_args.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-337) · [LMX adapter: image.lm2:56463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56463)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2571d1b93ea694fe).

  <a id="reading-method-capi_2571d1b93ea694fe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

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
          args :[]@char [@program[0] @width[0] @sync[0]]
          graphics_sokol.Arguments: config
          standard.memset(@config 0 sizeof(config))
          config\argc := 3
          config\argv := @args[0]
          image.gpu\sokol\sargs_setup(@config)
          standard.assert(image.gpu\sokol\sargs_isvalid())
          standard.assert(standard.strcmp(image.gpu\sokol\sargs_value("width") "640") = 0)
          standard.assert(image.gpu\sokol\sargs_boolean("vsync"))
          standard.assert(standard.strcmp(image.gpu\sokol\sargs_value_def("title" "Preview") "Preview") = 0)
          standard.assert(image.gpu\sokol\sargs_exists("title") = 0)
          image.gpu\sokol\sargs_shutdown()
          standard.puts("Sokol args: width=640; vsync=true; title=Preview")
          return: 0
  ```

  Ширина прочитана как строка «640», вертикальная синхронизация включена, а отсутствующий title получает заданное значение по умолчанию.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sokol_arguments.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sokol_arguments.lm3&lang=ru&ref=main#line-1)

- [`image.gpu\sargs_shutdown`](../../docs/core_catalog/bindings/image.lm2#L56220)

  завершение работы sokol-args

  **Форма вызова [`sargs_shutdown`](../../docs/core_catalog/bindings/image.lm2#L56220):**

  ```lm2
  image.gpu\sokol\sargs_shutdown()
  ```

  **Реализация в заголовке:** [sokol_args.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-759) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  Источник: [sokol_args.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-338) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185) · [sokol_args.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-339) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bbb9f8b48e5a2bb7).

  <a id="reading-method-capi_bbb9f8b48e5a2bb7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sargs_value`](../../docs/core_catalog/bindings/image.lm2#L54055)

  получить значение по имени ключа, вернуть пустую string, если ключ не существует или существующий ключ не имеет значения

  **Форма вызова [`sargs_value`](../../docs/core_catalog/bindings/image.lm2#L54055):**

  ```lm2
  image.gpu\sokol\sargs_value(input_key)
  ```

  **Реализация в заголовке:** [sokol_args.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-816) · [LMX adapter: image.lm2:54049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54049)

  Источник: [sokol_args.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-344) · [LMX adapter: image.lm2:54049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54049) · [sokol_args.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-345) · [LMX adapter: image.lm2:54049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54049)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b586ff9c91aedc3c).

  <a id="reading-method-capi_b586ff9c91aedc3c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sargs_value_at`](../../docs/core_catalog/bindings/image.lm2#L54615)

  получить string значения argument по index или пустую string

  **Форма вызова [`sargs_value_at`](../../docs/core_catalog/bindings/image.lm2#L54615):**

  ```lm2
  image.gpu\sokol\sargs_value_at(input_index)
  ```

  **Реализация в заголовке:** [sokol_args.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-801) · [LMX adapter: image.lm2:54597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54597)

  Источник: [sokol_args.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-358) · [LMX adapter: image.lm2:54597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54597) · [sokol_args.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-359) · [LMX adapter: image.lm2:54597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bd98e08bf3880ac4).

  <a id="reading-method-capi_bd98e08bf3880ac4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sargs_value_def`](../../docs/core_catalog/bindings/image.lm2#L54066)

  получить значение по имени ключа, вернуть значение по умолчанию, если ключ не существует или не имеет значения

  **Форма вызова [`sargs_value_def`](../../docs/core_catalog/bindings/image.lm2#L54066):**

  ```lm2
  image.gpu\sokol\sargs_value_def(input_key input_def)
  ```

  **Реализация в заголовке:** [sokol_args.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-821) · [LMX adapter: image.lm2:54059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54059)

  Источник: [sokol_args.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-346) · [LMX adapter: image.lm2:54059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54059) · [sokol_args.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_args.h&lang=ru#line-347) · [LMX adapter: image.lm2:54059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54059)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f89beab4a60f10ac).

  <a id="reading-method-capi_f89beab4a60f10ac"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="example-capi_e48bd3f1f2923583"></a>
### Пример на LMX · `sargs_num_args`

Настроим разбор командной строки Sokol для программы с двумя параметрами `alpha=1` и `beta=2`.

```lm2
OptionCount:
    return: int
    run:
        return: image.gpu\sokol\sargs_num_args()
```

Получим 2. Имя самой программы в число параметров не входит.

[`sargs_num_args`](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e48bd3f1f2923583) · [Исходные данные](../../docs/core_catalog/bindings/graphics_sokol.help.lm2#L43) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_sokol.help.lm2#L55)

**Практические примеры**

- [Разобрать параметры запуска без графического окна](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#scenario-more_systems_sokol_arguments)
