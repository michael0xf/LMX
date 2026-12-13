# Размещение и размеры

Размещение и размеры — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Размещение делит доступную область на строки, столбцы и вложенные контейнеры. Перед добавлением элементов задают размеры и правила строки; clip ограничивает видимую часть, а прокрутка смещает содержимое внутри области.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L9) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L916) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

<a id="purpose-layout"></a>
## Размещение и размеры

### Строки, столбцы и контейнеры

Правила размещения распределяют доступную область между последующими элементами.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст, в котором строится размещение элементов и выбирается текущее окно. |
| `name`, `opt` | Name выбирает окно/панель; opt задаёт свойства панели Microui. |
| `height`, `width`, `pixel_width`, `row_height`, `item_width`, `row_height` (`height`), `min_width` | Размеры элементов и строк. Static-ширина задаётся в пикселях; min_width ограничивает переменную колонку снизу. Ratio_from_pixel переводит pixel_width в долю доступной ширины. |
| `items`, `widths`, `arg2` (`fmt`), `cols`, `ratio`, `fmt`, `value` (`ratio_or_width`) | Items/cols — число колонок, widths/ratio — их ширины. NK_STATIC использует пиксели, NK_DYNAMIC — доли ширины; row_push получает соответствующее value. |
| `r`, `relative` | Mu_layout_set_next получает следующий прямоугольник r; relative выбирает смещение относительно текущей раскладки. |
| `widget_count`, `bounds` (`rect`), `bounds` | Layout_space_begin задаёт высоту области и число элементов; push получает прямоугольник элемента. Window_set_bounds задаёт прямоугольник окна. |
| `vec`, `pos`, `size` | Входной вектор для преобразования локальных/экранных координат либо новая позиция/размер именованного окна. |
| `arg1` (`b`), `arg2` (`r`) | Nk_push_scissor добавляет прямоугольник отсечения r в буфер команд b. |

- [`ui\mu_begin_panel_ex`](../../docs/core_catalog/bindings/ui.lm2#L137)

  **Форма вызова [`mu_begin_panel_ex`](../../docs/core_catalog/bindings/ui.lm2#L137):**

  ```lm2
  ui\microui\mu_begin_panel_ex(input_ctx input_name input_opt)
  ```

  **Реализация C:** [microui.c:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1191)

  Источник: [microui.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-293) · [Адаптер LMX: ui.lm2:129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-129) · [microui.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-293) · [Адаптер LMX: ui.lm2:129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-129)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_ec41f61be4d8bbee).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:293 (microui: mu_begin_panel_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-293) · [Адаптер LMX: ui.lm2:129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-129)

- [`ui\mu_end_panel`](../../docs/core_catalog/bindings/ui.lm2#L767)

  **Форма вызова [`mu_end_panel`](../../docs/core_catalog/bindings/ui.lm2#L767):**

  ```lm2
  ui\microui\mu_end_panel(input_ctx)
  ```

  **Реализация C:** [microui.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1205)

  Источник: [microui.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-294) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_534a833699627fa8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:294 (microui: mu_end_panel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-294) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

- [`ui\mu_layout_begin_column`](../../docs/core_catalog/bindings/ui.lm2#L792)

  **Форма вызова [`mu_layout_begin_column`](../../docs/core_catalog/bindings/ui.lm2#L792):**

  ```lm2
  ui\microui\mu_layout_begin_column(input_ctx)
  ```

  **Реализация C:** [microui.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-530)

  Источник: [microui.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-258) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_d64874a26056620f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:258 (microui: mu_layout_begin_column)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-258) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

- [`ui\mu_layout_end_column`](../../docs/core_catalog/bindings/ui.lm2#L797)

  **Форма вызова [`mu_layout_end_column`](../../docs/core_catalog/bindings/ui.lm2#L797):**

  ```lm2
  ui\microui\mu_layout_end_column(input_ctx)
  ```

  **Реализация C:** [microui.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-535)

  Источник: [microui.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-259) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_69e944b2876d0f5c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:259 (microui: mu_layout_end_column)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-259) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

- [`ui\mu_layout_height`](../../docs/core_catalog/bindings/ui.lm2#L237)

  **Форма вызова [`mu_layout_height`](../../docs/core_catalog/bindings/ui.lm2#L237):**

  ```lm2
  ui\microui\mu_layout_height(input_ctx input_height)
  ```

  **Реализация C:** [microui.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-566)

  Источник: [microui.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-257) · [Адаптер LMX: ui.lm2:231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-231) · [microui.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-257) · [Адаптер LMX: ui.lm2:231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-231)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_fa663b6afbd37dc8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:257 (microui: mu_layout_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-257) · [Адаптер LMX: ui.lm2:231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-231)

- [`ui\mu_layout_next`](../../docs/core_catalog/bindings/ui.lm2#L740)

  **Форма вызова [`mu_layout_next`](../../docs/core_catalog/bindings/ui.lm2#L740):**

  ```lm2
  ui\microui\mu_layout_next(input_ctx)
  ```

  **Реализация C:** [microui.c:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-578)

  Источник: [microui.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-261) · [Адаптер LMX: ui.lm2:730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-730)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_9de6aa3e7a91dd8d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:261 (microui: mu_layout_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-261) · [Адаптер LMX: ui.lm2:730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-730)

- [`ui\mu_layout_row`](../../docs/core_catalog/bindings/ui.lm2#L278)

  **Форма вызова [`mu_layout_row`](../../docs/core_catalog/bindings/ui.lm2#L278):**

  ```lm2
  ui\microui\mu_layout_row(input_ctx input_items input_widths input_height)
  ```

  **Реализация C:** [microui.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-548)

  Источник: [microui.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-255) · [Адаптер LMX: ui.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-268) · [microui.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-255) · [Адаптер LMX: ui.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-268)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_d0157644497f8dfb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:255 (microui: mu_layout_row)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-255) · [Адаптер LMX: ui.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-268)

- [`ui\mu_layout_set_next`](../../docs/core_catalog/bindings/ui.lm2#L467)

  **Форма вызова [`mu_layout_set_next`](../../docs/core_catalog/bindings/ui.lm2#L467):**

  ```lm2
  ui\microui\mu_layout_set_next(input_ctx input_r input_relative)
  ```

  **Реализация C:** [microui.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-571)

  Источник: [microui.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-260) · [Адаптер LMX: ui.lm2:459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-459) · [microui.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-260) · [Адаптер LMX: ui.lm2:459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-459)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_dcddca99f811ef86).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:260 (microui: mu_layout_set_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-260) · [Адаптер LMX: ui.lm2:459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-459)

- [`ui\mu_layout_width`](../../docs/core_catalog/bindings/ui.lm2#L263)

  **Форма вызова [`mu_layout_width`](../../docs/core_catalog/bindings/ui.lm2#L263):**

  ```lm2
  ui\microui\mu_layout_width(input_ctx input_width)
  ```

  **Реализация C:** [microui.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-561)

  Источник: [microui.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-256) · [Адаптер LMX: ui.lm2:257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-257) · [microui.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-256) · [Адаптер LMX: ui.lm2:257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-257)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_bbe8a353d1a86430).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:256 (microui: mu_layout_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-256) · [Адаптер LMX: ui.lm2:257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-257)

- [`ui\nk_layout_ratio_from_pixel`](../../docs/core_catalog/bindings/ui.lm2#L1963)

  Служебные function для расчета соотношения окон по размеру пикселей

  **Результат:** `nk_rect` с позицией и размером следующей строки

  **Форма вызова [`nk_layout_ratio_from_pixel`](../../docs/core_catalog/bindings/ui.lm2#L1963):**

  ```lm2
  ui\nuklear\nk_layout_ratio_from_pixel(input_ctx input_pixel_width)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  float nk_layout_ratio_from_pixel(struct nk_context*, float pixel_width);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:22385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22385) · [Адаптер LMX: ui.lm2:1953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1953)

  Источник: [nuklear.h:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2490) · [Адаптер LMX: ui.lm2:1953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1953) · [nuklear.h:2503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2503) · [Адаптер LMX: ui.lm2:1953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1953)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c93a3845fd63d1c1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2503 (nuklear: nk_layout_ratio_from_pixel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2503) · [Адаптер LMX: ui.lm2:1953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1953)

- [`ui\nk_layout_reset_min_row_height`](../../docs/core_catalog/bindings/ui.lm2#L8632)

  Сбросьте используемую в данный момент минимальную высоту строки обратно на `font_height + text_padding + padding` ```c void nk_layout_reset_min_row_height(struct nk_context*); ```.

  **Форма вызова [`nk_layout_reset_min_row_height`](../../docs/core_catalog/bindings/ui.lm2#L8632):**

  ```lm2
  ui\nuklear\nk_layout_reset_min_row_height(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:22274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22274) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2466) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [nuklear.h:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2474) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0dc5b9531e1e6563).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2474 (nuklear: nk_layout_reset_min_row_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2474) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_layout_row`](../../docs/core_catalog/bindings/ui.lm2#L5030)

  Указывает столбцы строк в array как соотношение сторон или размер окна.

  **Фрагмент исходного примера:**

  ```c
  nk_layout_row_static(ctx, 30, 80, 3);
  option_right = nk_option_label_align(ctx, "optionA", option_right == A, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? A : option_right;
  option_right = nk_option_label_align(ctx, "optionB", option_right == B, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? B : option_right;
  option_right = nk_option_label_align(ctx, "optionC", option_right == C, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? C : option_right;

  nk_layout_row(ctx, NK_STATIC, 30, 2, ratio);
  nk_labelf(ctx, NK_TEXT_LEFT, "Slider int");
  nk_slider_int(ctx, 0, &int_slider, 10, 1);

  nk_label(ctx, "Slider float", NK_TEXT_LEFT);
  nk_slider_float(ctx, 0, &float_slider, 5.0, 0.5f);
  nk_labelf(ctx, NK_TEXT_LEFT, "Progressbar: %u" , (int)prog_value);
  nk_progress(ctx, &prog_value, 100, NK_MODIFIABLE);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_row`](../../docs/core_catalog/bindings/ui.lm2#L5030):**

  ```lm2
  ui\nuklear\nk_layout_row(input_arg1 input_arg2 input_height input_cols input_ratio)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_layout_row(struct nk_context*, enum nk_layout_format, float height, int cols, const float *ratio);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:22477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22477) · [Адаптер LMX: ui.lm2:5015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5015)

  Источник: [nuklear.h:2578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2578) · [Адаптер LMX: ui.lm2:5015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5015) · [nuklear.h:2591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2591) · [Адаптер LMX: ui.lm2:5015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5015)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8c322fbaed76900a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2591 (nuklear: nk_layout_row)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2591) · [Адаптер LMX: ui.lm2:5015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5015)

- [`ui\nk_layout_row_begin`](../../docs/core_catalog/bindings/ui.lm2#L5010)

  Начинает новую динамическую или фиксированную строку с заданной высотой и столбцами.

  **Фрагмент исходного примера:**

  ```c
  static int mslider = 10;
  static nk_bool mcheck = nk_true;
  nk_menubar_begin(ctx);

  /* menu #1 */
  nk_layout_row_begin(ctx, NK_STATIC, 25, 5);
  nk_layout_row_push(ctx, 45);
  if (nk_menu_begin_label(ctx, "MENU", NK_TEXT_LEFT, nk_vec2(120, 200)))
  {
      static size_t prog = 40;
      static int slider = 10;
      static nk_bool check = nk_true;
      nk_layout_row_dynamic(ctx, 25, 1);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_row_begin`](../../docs/core_catalog/bindings/ui.lm2#L5010):**

  ```lm2
  ui\nuklear\nk_layout_row_begin(input_ctx input_fmt input_row_height input_cols)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_layout_row_begin(struct nk_context *ctx, enum nk_layout_format fmt, float row_height, int cols);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:22405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22405) · [Адаптер LMX: ui.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4998)

  Источник: [nuklear.h:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2538) · [Адаптер LMX: ui.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4998) · [nuklear.h:2551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2551) · [Адаптер LMX: ui.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4998)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_64c50adda544caa5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2551 (nuklear: nk_layout_row_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2551) · [Адаптер LMX: ui.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4998)

- [`ui\nk_layout_row_dynamic`](../../docs/core_catalog/bindings/ui.lm2#L5615)

  Устанавливает текущий макет строки для равномерного распределения горизонтального пространства между количеством виджетов @cols. После вызова все последующие вызовы виджетов, превышающие @cols, будут выделять новую строку с тем же макетом.

  **Фрагмент исходного примера:**

  ```c
  static double *current = &a;

  size_t i = 0;
  int solve = 0;
  {int len; char buffer[256];
  nk_layout_row_dynamic(ctx, 35, 1);
  len = snprintf(buffer, 256, "%.2f", *current);
  nk_edit_string(ctx, NK_EDIT_SIMPLE, buffer, &len, 255, nk_filter_float);
  buffer[len] = 0;
  *current = atof(buffer);}

  nk_layout_row_dynamic(ctx, 35, 4);
  for (i = 0; i < 16; ++i) {
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_row_dynamic`](../../docs/core_catalog/bindings/ui.lm2#L5615):**

  ```lm2
  ui\nuklear\nk_layout_row_dynamic(input_ctx input_height input_cols)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_layout_row_dynamic(struct nk_context *ctx, float height, int cols);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:22395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22395) · [Адаптер LMX: ui.lm2:5604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5604)

  Источник: [nuklear.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2505) · [Адаптер LMX: ui.lm2:5604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5604) · [nuklear.h:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2519) · [Адаптер LMX: ui.lm2:5604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5604)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9ab58dae79083606).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2519 (nuklear: nk_layout_row_dynamic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2519) · [Адаптер LMX: ui.lm2:5604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5604)

- [`ui\nk_layout_row_end`](../../docs/core_catalog/bindings/ui.lm2#L8639)

  Завершен ранее начатый ряд

  **Фрагмент исходного примера:**

  ```c
      if (sel_date.tm_mon == 11) {
          sel_date.tm_mon = 0;
          sel_date.tm_year++;
      } else sel_date.tm_mon++;
  }
  nk_layout_row_end(ctx);

  /* good old week day formula (double because precision) */
  {int year_n = (sel_date.tm_mon < 2) ? year-1: year;
  int y = year_n % 100;
  int c = year_n / 100;
  int y4 = (int)((float)y / 4);
  int c4 = (int)((float)c / 4);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_row_end`](../../docs/core_catalog/bindings/ui.lm2#L8639):**

  ```lm2
  ui\nuklear\nk_layout_row_end(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_layout_row_end(struct nk_context*);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:22457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22457) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2566) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [nuklear.h:2576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2576) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_483b2ca832fbd497).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2576 (nuklear: nk_layout_row_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2576) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_layout_row_push`](../../docs/core_catalog/bindings/ui.lm2#L5524)

  Указывает либо соотношение окон, либо ширину одного столбца.

  **Фрагмент исходного примера:**

  ```c
  static nk_bool mcheck = nk_true;
  nk_menubar_begin(ctx);

  /* menu #1 */
  nk_layout_row_begin(ctx, NK_STATIC, 25, 5);
  nk_layout_row_push(ctx, 45);
  if (nk_menu_begin_label(ctx, "MENU", NK_TEXT_LEFT, nk_vec2(120, 200)))
  {
      static size_t prog = 40;
      static int slider = 10;
      static nk_bool check = nk_true;
      nk_layout_row_dynamic(ctx, 25, 1);
      if (nk_menu_item_label(ctx, "Hide", NK_TEXT_LEFT))
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_row_push`](../../docs/core_catalog/bindings/ui.lm2#L5524):**

  ```lm2
  ui\nuklear\nk_layout_row_push(input_arg1 input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_layout_row_push(struct nk_context*, float value);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:22431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22431) · [Адаптер LMX: ui.lm2:5515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5515)

  Источник: [nuklear.h:2553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2553) · [Адаптер LMX: ui.lm2:5515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5515) · [nuklear.h:2564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2564) · [Адаптер LMX: ui.lm2:5515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5515)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e924f453a39a8dcf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2564 (nuklear: nk_layout_row_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2564) · [Адаптер LMX: ui.lm2:5515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5515)

- [`ui\nk_layout_row_static`](../../docs/core_catalog/bindings/ui.lm2#L5633)

  Устанавливает текущий макет строки для заполнения количества @cols виджетов в строке одинакового горизонтального размера @item_width. После вызова все последующие вызовы виджетов, превышающие @cols, будут выделять новую строку с тем же макетом.

  **Фрагмент исходного примера:**

  ```c
      nk_label(ctx, "Label aligned right", NK_TEXT_RIGHT);
      nk_label_colored(ctx, "Blue text", NK_TEXT_LEFT, nk_rgb(0,0,255));
      nk_label_colored(ctx, "Yellow text", NK_TEXT_LEFT, nk_rgb(255,255,0));
      nk_text(ctx, "Text without /0", 15, NK_TEXT_RIGHT);

      nk_layout_row_static(ctx, 100, 200, 1);
      nk_label_wrap(ctx, "This is a very long line to hopefully get this text to be wrapped into multiple lines to show line wrapping");
      nk_layout_row_dynamic(ctx, 100, 1);
      nk_label_wrap(ctx, "This is another long text to show dynamic window changes on multiline text");
      nk_tree_pop(ctx);
  }

  if (nk_tree_push(ctx, NK_TREE_NODE, "Link", NK_MINIMIZED))
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_row_static`](../../docs/core_catalog/bindings/ui.lm2#L5633):**

  ```lm2
  ui\nuklear\nk_layout_row_static(input_ctx input_height input_item_width input_cols)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_layout_row_static(struct nk_context *ctx, float height, int item_width, int cols);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:22400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22400) · [Адаптер LMX: ui.lm2:5620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5620)

  Источник: [nuklear.h:2521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2521) · [Адаптер LMX: ui.lm2:5620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5620) · [nuklear.h:2536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2536) · [Адаптер LMX: ui.lm2:5620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5620)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d61d31e1c212e3d2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2536 (nuklear: nk_layout_row_static)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2536) · [Адаптер LMX: ui.lm2:5620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5620)

- [`ui\nk_layout_row_template_begin`](../../docs/core_catalog/bindings/ui.lm2#L5511)

  # # nk_layout_row_template_begin Начинает объявление шаблона строки ```c void nk_layout_row_template_begin(struct nk_context*, float row_height); ```

  **Фрагмент исходного примера:**

  ```c
  nk_button_label(ctx, "button");
  nk_layout_space_end(ctx);

  nk_layout_row_dynamic(ctx, 30, 1);
  nk_label(ctx, "Row template:", NK_TEXT_LEFT);
  nk_layout_row_template_begin(ctx, 30);
  nk_layout_row_template_push_dynamic(ctx);
  nk_layout_row_template_push_variable(ctx, 80);
  nk_layout_row_template_push_static(ctx, 80);
  nk_layout_row_template_end(ctx);
  nk_button_label(ctx, "button");
  nk_button_label(ctx, "button");
  nk_button_label(ctx, "button");
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_row_template_begin`](../../docs/core_catalog/bindings/ui.lm2#L5511):**

  ```lm2
  ui\nuklear\nk_layout_row_template_begin(input_arg1 input_row_height)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:22516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22516) · [Адаптер LMX: ui.lm2:5502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5502)

  Источник: [nuklear.h:2593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2593) · [Адаптер LMX: ui.lm2:5502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5502) · [nuklear.h:2605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2605) · [Адаптер LMX: ui.lm2:5502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5502)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_aedf8f97e4515b68).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2605 (nuklear: nk_layout_row_template_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2605) · [Адаптер LMX: ui.lm2:5502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5502)

- [`ui\nk_layout_row_template_end`](../../docs/core_catalog/bindings/ui.lm2#L8647)

  # # nk_layout_row_template_end Отмечает конец шаблона строки ```c void nk_layout_row_template_end(struct nk_context*); ```

  **Фрагмент исходного примера:**

  ```c
      nk_label(ctx, "Row template:", NK_TEXT_LEFT);
      nk_layout_row_template_begin(ctx, 30);
      nk_layout_row_template_push_dynamic(ctx);
      nk_layout_row_template_push_variable(ctx, 80);
      nk_layout_row_template_push_static(ctx, 80);
      nk_layout_row_template_end(ctx);
      nk_button_label(ctx, "button");
      nk_button_label(ctx, "button");
      nk_button_label(ctx, "button");

      nk_tree_pop(ctx);
  }

  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_row_template_end`](../../docs/core_catalog/bindings/ui.lm2#L8647):**

  ```lm2
  ui\nuklear\nk_layout_row_template_end(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:22603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22603) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:2649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2649) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [nuklear.h:2660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2660) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f38025e5bebf887d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2660 (nuklear: nk_layout_row_template_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2660) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_layout_row_template_push_dynamic`](../../docs/core_catalog/bindings/ui.lm2#L8655)

  # # nk_layout_row_template_push_dynamic Добавляет динамический столбец, который динамически увеличивается и может обнулиться, если недостаточно места ```c void nk_layout_row_template_push_dynamic(struct nk_context*); ```

  **Фрагмент исходного примера:**

  ```c
  nk_layout_space_end(ctx);

  nk_layout_row_dynamic(ctx, 30, 1);
  nk_label(ctx, "Row template:", NK_TEXT_LEFT);
  nk_layout_row_template_begin(ctx, 30);
  nk_layout_row_template_push_dynamic(ctx);
  nk_layout_row_template_push_variable(ctx, 80);
  nk_layout_row_template_push_static(ctx, 80);
  nk_layout_row_template_end(ctx);
  nk_button_label(ctx, "button");
  nk_button_label(ctx, "button");
  nk_button_label(ctx, "button");

  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_row_template_push_dynamic`](../../docs/core_catalog/bindings/ui.lm2#L8655):**

  ```lm2
  ui\nuklear\nk_layout_row_template_push_dynamic(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:22543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22543) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:2607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2607) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [nuklear.h:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2619) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_96d583d0b18f9b8a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2619 (nuklear: nk_layout_row_template_push_dynamic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2619) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_layout_row_template_push_static`](../../docs/core_catalog/bindings/ui.lm2#L5549)

  # # nk_layout_row_template_push_static Добавляет статический столбец, который не увеличивается и всегда будет иметь одинаковый размер ```c void nk_layout_row_template_push_static(struct nk_context*, float width); ```.

  **Фрагмент исходного примера:**

  ```c
      nk_layout_row_dynamic(ctx, 30, 1);
      nk_label(ctx, "Row template:", NK_TEXT_LEFT);
      nk_layout_row_template_begin(ctx, 30);
      nk_layout_row_template_push_dynamic(ctx);
      nk_layout_row_template_push_variable(ctx, 80);
      nk_layout_row_template_push_static(ctx, 80);
      nk_layout_row_template_end(ctx);
      nk_button_label(ctx, "button");
      nk_button_label(ctx, "button");
      nk_button_label(ctx, "button");

      nk_tree_pop(ctx);
  }
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_row_template_push_static`](../../docs/core_catalog/bindings/ui.lm2#L5549):**

  ```lm2
  ui\nuklear\nk_layout_row_template_push_static(input_arg1 input_width)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:22583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22583) · [Адаптер LMX: ui.lm2:5540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5540)

  Источник: [nuklear.h:2635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2635) · [Адаптер LMX: ui.lm2:5540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5540) · [nuklear.h:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2647) · [Адаптер LMX: ui.lm2:5540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5540)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5e47731525dc6e69).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2647 (nuklear: nk_layout_row_template_push_static)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2647) · [Адаптер LMX: ui.lm2:5540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5540)

- [`ui\nk_layout_row_template_push_variable`](../../docs/core_catalog/bindings/ui.lm2#L5498)

  # # nk_layout_row_template_push_variable Добавляет переменный столбец, который динамически увеличивается, но не сжимается ниже указанной ширины в пикселях ```c void nk_layout_row_template_push_variable(struct nk_context*, float min_width); ```

  **Фрагмент исходного примера:**

  ```c

  nk_layout_row_dynamic(ctx, 30, 1);
  nk_label(ctx, "Row template:", NK_TEXT_LEFT);
  nk_layout_row_template_begin(ctx, 30);
  nk_layout_row_template_push_dynamic(ctx);
  nk_layout_row_template_push_variable(ctx, 80);
  nk_layout_row_template_push_static(ctx, 80);
  nk_layout_row_template_end(ctx);
  nk_button_label(ctx, "button");
  nk_button_label(ctx, "button");
  nk_button_label(ctx, "button");

  nk_tree_pop(ctx);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_row_template_push_variable`](../../docs/core_catalog/bindings/ui.lm2#L5498):**

  ```lm2
  ui\nuklear\nk_layout_row_template_push_variable(input_arg1 input_min_width)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:22563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22563) · [Адаптер LMX: ui.lm2:5489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5489)

  Источник: [nuklear.h:2621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2621) · [Адаптер LMX: ui.lm2:5489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5489) · [nuklear.h:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2633) · [Адаптер LMX: ui.lm2:5489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5489)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4a052d8a50d0914a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2633 (nuklear: nk_layout_row_template_push_variable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2633) · [Адаптер LMX: ui.lm2:5489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5489)

- [`ui\nk_layout_set_min_row_height`](../../docs/core_catalog/bindings/ui.lm2#L5485)

  Устанавливает используемую в данный момент минимальную высоту строки.

  **Форма вызова [`nk_layout_set_min_row_height`](../../docs/core_catalog/bindings/ui.lm2#L5485):**

  ```lm2
  ui\nuklear\nk_layout_set_min_row_height(input_arg1 input_height)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: переданная высота должна включать как предпочтительную высоту строки, так и отступы. Внутреннее дополнение не добавляется.

  ```c
  void nk_layout_set_min_row_height(struct nk_context*, float height);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:22258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22258) · [Адаптер LMX: ui.lm2:5477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5477)

  Источник: [nuklear.h:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2452) · [Адаптер LMX: ui.lm2:5477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5477) · [nuklear.h:2464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2464) · [Адаптер LMX: ui.lm2:5477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5477)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2b39f40fca9905e4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2464 (nuklear: nk_layout_set_min_row_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2464) · [Адаптер LMX: ui.lm2:5477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5477)

- [`ui\nk_layout_space_begin`](../../docs/core_catalog/bindings/ui.lm2#L4994)

  # # nk_layout_space_begin Начинает новое пространство макета, которое позволяет указать положение и размер каждого виджета. ```c void nk_layout_space_begin(struct nk_context*, enum nk_layout_format, float height, int widget_count); ```

  **Фрагмент исходного примера:**

  ```c
      NK_WINDOW_BORDER|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_MOVABLE|NK_WINDOW_CLOSABLE))
  {
      /* allocate complete window space */
      canvas = nk_window_get_canvas(ctx);
      total_space = nk_window_get_content_region(ctx);
      nk_layout_space_begin(ctx, NK_STATIC, total_space.h, nodedit->node_count);
      {
          struct node *it = nodedit->begin;
          struct nk_rect size = nk_layout_space_bounds(ctx);
          struct nk_panel *node = 0;

          if (nodedit->show_grid) {
              /* display grid */
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_space_begin`](../../docs/core_catalog/bindings/ui.lm2#L4994):**

  ```lm2
  ui\nuklear\nk_layout_space_begin(input_arg1 input_arg2 input_height input_widget_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:22654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22654) · [Адаптер LMX: ui.lm2:4980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4980)

  Источник: [nuklear.h:2662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2662) · [Адаптер LMX: ui.lm2:4980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4980) · [nuklear.h:2676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2676) · [Адаптер LMX: ui.lm2:4980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4980)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f3ec732a44bcf670).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2676 (nuklear: nk_layout_space_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2676) · [Адаптер LMX: ui.lm2:4980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4980)

- [`ui\nk_layout_space_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8322)

  # # nk_layout_space_bounds Служебная function для расчета общего пространства, выделенного для `nk_layout_space` ```c struct nk_rect nk_layout_space_bounds(struct nk_context*); ```

  **Результат:** `nk_rect` содержит общее выделенное пространство.

  **Фрагмент исходного примера:**

  ```c
  canvas = nk_window_get_canvas(ctx);
  total_space = nk_window_get_content_region(ctx);
  nk_layout_space_begin(ctx, NK_STATIC, total_space.h, nodedit->node_count);
  {
      struct node *it = nodedit->begin;
      struct nk_rect size = nk_layout_space_bounds(ctx);
      struct nk_panel *node = 0;

      if (nodedit->show_grid) {
          /* display grid */
          float x, y;
          const float grid_size = 32.0f;
          const struct nk_color grid_color = nk_rgb(50, 50, 50);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_space_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8322):**

  ```lm2
  ui\nuklear\nk_layout_space_bounds(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:22714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22714) · [Адаптер LMX: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8313)

  Источник: [nuklear.h:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2705) · [Адаптер LMX: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8313) · [nuklear.h:2718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2718) · [Адаптер LMX: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8313)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e36226d25a3be3ff).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2718 (nuklear: nk_layout_space_bounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2718) · [Адаптер LMX: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8313)

- [`ui\nk_layout_space_end`](../../docs/core_catalog/bindings/ui.lm2#L8662)

  # # nk_layout_space_end Отмечает конец пространства макета ```c void nk_layout_space_end(struct nk_context*); ```

  **Фрагмент исходного примера:**

  ```c
          if (nk_contextual_item_label(ctx, grid_option[nodedit->show_grid],NK_TEXT_CENTERED))
              nodedit->show_grid = !nodedit->show_grid;
          nk_contextual_end(ctx);
      }
  }
  nk_layout_space_end(ctx);

  /* window content scrolling */
  if (nk_input_is_mouse_hovering_rect(in, nk_window_get_bounds(ctx)) &&
      nk_input_is_mouse_down(in, NK_BUTTON_MIDDLE)) {
      nodedit->scrolling.x += in->mouse.delta.x;
      nodedit->scrolling.y += in->mouse.delta.y;
  }
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_space_end`](../../docs/core_catalog/bindings/ui.lm2#L8662):**

  ```lm2
  ui\nuklear\nk_layout_space_end(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:22679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22679) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:2692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2692) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [nuklear.h:2703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2703) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9371993d4c5c4296).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2703 (nuklear: nk_layout_space_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2703) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_layout_space_push`](../../docs/core_catalog/bindings/ui.lm2#L6905)

  # # nk_layout_space_push Перемещает положение и размер следующего виджета в собственном пространстве координат либо в пикселях, либо в формате ```c void nk_layout_space_push(struct nk_context *ctx, struct nk_rect bounds); ```.

  **Фрагмент исходного примера:**

  ```c
  }

  /* execute each node as a movable group */
  while (it) {
      /* calculate scrolled node window position and size */
      nk_layout_space_push(ctx, nk_rect(it->bounds.x - nodedit->scrolling.x,
          it->bounds.y - nodedit->scrolling.y, it->bounds.w, it->bounds.h));

      /* execute node window */
      if (nk_group_begin(ctx, it->name, NK_WINDOW_MOVABLE|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_BORDER|NK_WINDOW_TITLE))
      {
          /* always have last selected node on top */

  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_space_push`](../../docs/core_catalog/bindings/ui.lm2#L6905):**

  ```lm2
  ui\nuklear\nk_layout_space_push(input_arg1 input_bounds)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:22698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22698) · [Адаптер LMX: ui.lm2:6896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6896)

  Источник: [nuklear.h:2678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2678) · [Адаптер LMX: ui.lm2:6896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6896) · [nuklear.h:2690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2690) · [Адаптер LMX: ui.lm2:6896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6896)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a9695fa654c36aa6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2690 (nuklear: nk_layout_space_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2690) · [Адаптер LMX: ui.lm2:6896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6896)

- [`ui\nk_layout_space_to_local`](../../docs/core_catalog/bindings/ui.lm2#L2104)

  # # nk_layout_space_to_local Преобразует вектор из пространства макета в пространство экрана ```c struct nk_vec2 nk_layout_space_to_local(struct nk_context*, struct nk_vec2); ```

  **Результат:** преобразован `nk_vec2` в координаты пространства макета

  **Форма вызова [`nk_layout_space_to_local`](../../docs/core_catalog/bindings/ui.lm2#L2104):**

  ```lm2
  ui\nuklear\nk_layout_space_to_local(input_ctx input_vec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:22768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22768) · [Адаптер LMX: ui.lm2:2093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2093)

  Источник: [nuklear.h:2736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2736) · [Адаптер LMX: ui.lm2:2093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2093) · [nuklear.h:2750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2750) · [Адаптер LMX: ui.lm2:2093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2093)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_337d25efc26bb5b1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2750 (nuklear: nk_layout_space_to_local)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2750) · [Адаптер LMX: ui.lm2:2093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2093)

- [`ui\nk_layout_space_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L2114)

  # # nk_layout_space_to_screen Преобразует вектор из координатного пространства nk_layout_space в экранное пространство ```c struct nk_vec2 nk_layout_space_to_screen(struct nk_context*, struct nk_vec2); ```

  **Результат:** преобразован `nk_vec2` в координаты экранного пространства

  **Фрагмент исходного примера:**

  ```c
  struct node_link *link = &nodedit->links[n];
  struct node *ni = node_editor_find(nodedit, link->input_id);
  struct node *no = node_editor_find(nodedit, link->output_id);
  float spacei = node->bounds.h / (float)((ni->output_count) + 1);
  float spaceo = node->bounds.h / (float)((no->input_count) + 1);
  struct nk_vec2 l0 = nk_layout_space_to_screen(ctx,
      nk_vec2(ni->bounds.x + ni->bounds.w, 3.0f + ni->bounds.y + spacei * (float)(link->input_slot+1)));
  struct nk_vec2 l1 = nk_layout_space_to_screen(ctx,
      nk_vec2(no->bounds.x, 3.0f + no->bounds.y + spaceo * (float)(link->output_slot+1)));

  l0.x -= nodedit->scrolling.x;
  l0.y -= nodedit->scrolling.y;
  l1.x -= nodedit->scrolling.x;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_space_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L2114):**

  ```lm2
  ui\nuklear\nk_layout_space_to_screen(input_ctx input_vec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:22752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22752) · [Адаптер LMX: ui.lm2:2093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2093)

  Источник: [nuklear.h:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2720) · [Адаптер LMX: ui.lm2:2093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2093) · [nuklear.h:2734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2734) · [Адаптер LMX: ui.lm2:2093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2093)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c5538d4193524ca5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2734 (nuklear: nk_layout_space_to_screen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2734) · [Адаптер LMX: ui.lm2:2093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2093)

- [`ui\nk_layout_widget_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8330)

  Возвращает ширину следующей строки, выделенной одной из function макетирования.

  **Результат:** `nk_rect` с позицией и размером следующей строки

  **Форма вызова [`nk_layout_widget_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8330):**

  ```lm2
  ui\nuklear\nk_layout_widget_bounds(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  struct nk_rect nk_layout_widget_bounds(struct nk_context*);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:22733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22733) · [Адаптер LMX: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8313)

  Источник: [nuklear.h:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2476) · [Адаптер LMX: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8313) · [nuklear.h:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2488) · [Адаптер LMX: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8313)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b92f234577a874cc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2488 (nuklear: nk_layout_widget_bounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2488) · [Адаптер LMX: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8313)

- [`ui\nk_push_scissor`](../../docs/core_catalog/bindings/ui.lm2#L2970)

  **Форма вызова [`nk_push_scissor`](../../docs/core_catalog/bindings/ui.lm2#L2970):**

  ```lm2
  ui\nuklear\nk_push_scissor(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:9362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9362) · [Адаптер LMX: ui.lm2:2963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2963)

  Источник: [nuklear.h:4918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4918) · [Адаптер LMX: ui.lm2:2963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2963) · [nuklear.h:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4888) · [Адаптер LMX: ui.lm2:2963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2963)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f052dc2bc48cc29e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4918 (nuklear: nk_push_scissor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4918) · [Адаптер LMX: ui.lm2:2963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2963)

- [`ui\nk_spacer`](../../docs/core_catalog/bindings/ui.lm2#L8760)

  # # nk_spacer Spacer — виджет-пустышка, который как обычно занимает место, но ничего не рисует ```c void nk_spacer(struct nk_context* ); ```

  **Форма вызова [`nk_spacer`](../../docs/core_catalog/bindings/ui.lm2#L8760):**

  ```lm2
  ui\nuklear\nk_spacer(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:23012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23012) · [Адаптер LMX: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8746)

  Источник: [nuklear.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2784) · [Адаптер LMX: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8746) · [nuklear.h:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2796) · [Адаптер LMX: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8746)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ef408c5dbef63637).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2796 (nuklear: nk_spacer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2796) · [Адаптер LMX: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8746)

- [`ui\nk_spacing`](../../docs/core_catalog/bindings/ui.lm2#L5687)

  **Фрагмент исходного примера:**

  ```c
  nk_layout_row_dynamic(ctx, 35, 7);
  for (i = 0; i < (int)NK_LEN(week_days); ++i)
      nk_label(ctx, week_days[i], NK_TEXT_CENTERED);

  /* days  */
  if (week_day > 0) nk_spacing(ctx, week_day);
  for (i = 1; i <= days; ++i) {
      sprintf(buffer, "%d", i);
      if (nk_button_label(ctx, buffer)) {
          sel_date.tm_mday = i;
          nk_combo_close(ctx);
      }
  }}
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_spacing`](../../docs/core_catalog/bindings/ui.lm2#L5687):**

  ```lm2
  ui\nuklear\nk_spacing(input_arg1 input_cols)
  ```

  **Реализация в заголовке:** [nuklear.h:23896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23896) · [Адаптер LMX: ui.lm2:5680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5680)

  Источник: [nuklear.h:3335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3335) · [Адаптер LMX: ui.lm2:5680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5680) · [overview.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-607)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fe7314f11e816f4e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3335 (nuklear: nk_spacing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3335) · [Адаптер LMX: ui.lm2:5680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5680)

- [`ui\nk_widget_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8212)

  **Фрагмент исходного примера:**

  ```c
  static float delay_timer = 0.0;
  static nk_bool clicked = nk_false;

  /* menu contextual */
  nk_layout_row_static(ctx, 30, 160, 1);
  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Right click me for menu", NK_TEXT_LEFT);

  if (nk_contextual_begin(ctx, 0, nk_vec2(100, 300), bounds)) {
      static size_t prog = 40;
      static int slider = 10;

      nk_layout_row_dynamic(ctx, 25, 1);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_widget_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8212):**

  ```lm2
  ui\nuklear\nk_widget_bounds(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:23718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23718) · [Адаптер LMX: ui.lm2:8206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8206)

  Источник: [nuklear.h:3327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3327) · [Адаптер LMX: ui.lm2:8206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8206) · [overview.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-810)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f82a5e7873553b85).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3327 (nuklear: nk_widget_bounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3327) · [Адаптер LMX: ui.lm2:8206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8206)

- [`ui\nk_widget_position`](../../docs/core_catalog/bindings/ui.lm2#L8222)

  **Форма вызова [`nk_widget_position`](../../docs/core_catalog/bindings/ui.lm2#L8222):**

  ```lm2
  ui\nuklear\nk_widget_position(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:23729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23729) · [Адаптер LMX: ui.lm2:8216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8216)

  Источник: [nuklear.h:3328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3328) · [Адаптер LMX: ui.lm2:8216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8216) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:8216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8216)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_38b1d80646c68ca9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3328 (nuklear: nk_widget_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3328) · [Адаптер LMX: ui.lm2:8216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8216)

- [`ui\nk_widget_size`](../../docs/core_catalog/bindings/ui.lm2#L8228)

  **Форма вызова [`nk_widget_size`](../../docs/core_catalog/bindings/ui.lm2#L8228):**

  ```lm2
  ui\nuklear\nk_widget_size(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:23741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23741) · [Адаптер LMX: ui.lm2:8216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8216)

  Источник: [nuklear.h:3329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3329) · [Адаптер LMX: ui.lm2:8216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8216) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:8216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8216)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5c324c5388a17c3c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3329 (nuklear: nk_widget_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3329) · [Адаптер LMX: ui.lm2:8216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8216)

- [`ui\nk_window_get_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8338)

  # # nk_window_get_bounds

  **Результат:** прямоугольник с положением экрана и размером текущего обрабатываемого окна

  структура `nk_rect` с положением и размером верхнего левого окна.

  **Фрагмент исходного примера:**

  ```c
          it = it->next;
      }
  }

  /* contextual menu */
  if (nk_contextual_begin(ctx, 0, nk_vec2(100, 220), nk_window_get_bounds(ctx))) {
      const char *grid_option[] = {"Show Grid", "Hide Grid"};
      nk_layout_row_dynamic(ctx, 25, 1);
      if (nk_contextual_item_label(ctx, "New", NK_TEXT_CENTERED))
          node_editor_add(nodedit, "New", nk_rect(400, 260, 180, 220),
                  nk_rgb(255, 255, 255), 1, 2);
      if (nk_contextual_item_label(ctx, grid_option[nodedit->show_grid],NK_TEXT_CENTERED))
          nodedit->show_grid = !nodedit->show_grid;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_window_get_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8338):**

  ```lm2
  ui\nuklear\nk_window_get_bounds(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: вызывайте эту function только между вызовами `nk_begin_xxx` и `nk_end`.

  ```c
  struct nk_rect nk_window_get_bounds(const struct nk_context *ctx);
  ```

  Parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21092) · [Адаптер LMX: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8313)

  Источник: [nuklear.h:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1618) · [Адаптер LMX: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8313) · [nuklear.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1635) · [Адаптер LMX: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8313)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e626cb3cee8535f9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1635 (nuklear: nk_window_get_bounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1635) · [Адаптер LMX: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8313)

- [`ui\nk_window_get_content_region_size`](../../docs/core_catalog/bindings/ui.lm2#L8378)

  # # nk_window_get_content_region_size

  **Результат:** размер видимого в данный момент и необрезанного пространства внутри текущего обрабатываемого окна

  `nk_vec2` структура с размером видимого пространства внутри текущего окна.

  **Форма вызова [`nk_window_get_content_region_size`](../../docs/core_catalog/bindings/ui.lm2#L8378):**

  ```lm2
  ui\nuklear\nk_window_get_content_region_size(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: вызывайте эту function только между вызовами `nk_begin_xxx` и `nk_end`

  ```c
  struct nk_vec2 nk_window_get_content_region_size(struct nk_context *ctx);
  ```

  Parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21159) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351)

  Источник: [nuklear.h:1796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1796) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351) · [nuklear.h:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1814) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cf18c435182968e4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1814 (nuklear: nk_window_get_content_region_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1814) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351)

- [`ui\nk_window_get_panel`](../../docs/core_catalog/bindings/ui.lm2#L8309)

  # # nk_window_get_panel

  **Результат:** базовая панель, которая содержит все состояние обработки текущего окна.

  pointer на внутреннее состояние окна `nk_panel`.

  **Фрагмент исходного примера:**

  ```c
  /* execute node window */
  if (nk_group_begin(ctx, it->name, NK_WINDOW_MOVABLE|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_BORDER|NK_WINDOW_TITLE))
  {
      /* always have last selected node on top */

      node = nk_window_get_panel(ctx);
      if (nk_input_mouse_clicked(in, NK_BUTTON_LEFT, node->bounds) &&
          (!(it->prev && nk_input_mouse_clicked(in, NK_BUTTON_LEFT,
          nk_layout_space_rect_to_screen(ctx, node->bounds)))) &&
          nodedit->end != it)
      {
          updated = it;
      }
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_window_get_panel`](../../docs/core_catalog/bindings/ui.lm2#L8309):**

  ```lm2
  ui\nuklear\nk_window_get_panel(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: вызывайте эту function только между вызовами `nk_begin_xxx` и `nk_end`.

  предупреждение: не сохраняйте возвращенный pointer панели, он действителен только до тех пор, пока `nk_end`.

  ```c
  struct nk_panel* nk_window_get_panel(struct nk_context *ctx);
  ```

  Parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21177) · [Адаптер LMX: ui.lm2:8301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8301)

  Источник: [nuklear.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1712) · [Адаптер LMX: ui.lm2:8301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8301) · [nuklear.h:1731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1731) · [Адаптер LMX: ui.lm2:8301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8301)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c526e77ab4497639).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1731 (nuklear: nk_window_get_panel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1731) · [Адаптер LMX: ui.lm2:8301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8301)

- [`ui\nk_window_get_position`](../../docs/core_catalog/bindings/ui.lm2#L8385)

  # # nk_window_get_position

  **Результат:** положение текущего обрабатываемого окна.

  структура `nk_vec2` с верхним левым положением окна

  **Форма вызова [`nk_window_get_position`](../../docs/core_catalog/bindings/ui.lm2#L8385):**

  ```lm2
  ui\nuklear\nk_window_get_position(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: вызывайте эту function только между вызовами `nk_begin_xxx` и `nk_end`.

  ```c
  struct nk_vec2 nk_window_get_position(const struct nk_context *ctx);
  ```

  Parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21100) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351)

  Источник: [nuklear.h:1637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1637) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351) · [nuklear.h:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1654) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7b960735a66dcc12).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1654 (nuklear: nk_window_get_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1654) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351)

- [`ui\nk_window_get_size`](../../docs/core_catalog/bindings/ui.lm2#L8393)

  # # nk_window_get_size

  **Результат:** размер с шириной и высотой обрабатываемого в данный момент окна.

  структура `nk_vec2` с шириной и высотой окна

  **Форма вызова [`nk_window_get_size`](../../docs/core_catalog/bindings/ui.lm2#L8393):**

  ```lm2
  ui\nuklear\nk_window_get_size(input_ctx)
  ```

  <a id="worked-capi_101be88a5c4fdcf0"></a>
  **Пример на LMX · `nk_window_get_size`**

  Соберём входные данные для `nk_window_get_size` в одном описании метода.

  ```lm2
  ReadNkWindowGetSize:
      const: @ui\nuklear\struct_nk_context: ctx
      return: ui\nuklear\struct_nk_vec2
      run:
          return: ui\nuklear\nk_window_get_size(ctx)
  ```

  При вызове `run` получим значение типа `struct_nk_vec2`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: вызывайте эту function только между вызовами `nk_begin_xxx` и `nk_end`.

  ```c
  struct nk_vec2 nk_window_get_size(const struct nk_context *ctx);
  ```

  Parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21108) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351)

  Источник: [nuklear.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1656) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351) · [nuklear.h:1673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1673) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_101be88a5c4fdcf0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1673 (nuklear: nk_window_get_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1673) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351)

- [`ui\nk_window_set_bounds`](../../docs/core_catalog/bindings/ui.lm2#L4656)

  # # nk_window_set_bounds Обновляет положение и размер окна с переданным именем ```c void nk_window_set_bounds(struct nk_context*, const char *name, struct nk_rect bounds); ```.

  **Форма вызова [`nk_window_set_bounds`](../../docs/core_catalog/bindings/ui.lm2#L4656):**

  ```lm2
  ui\nuklear\nk_window_set_bounds(input_ctx input_name input_bounds)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21339) · [Адаптер LMX: ui.lm2:4646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4646)

  Источник: [nuklear.h:1990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1990) · [Адаптер LMX: ui.lm2:4646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4646) · [nuklear.h:2004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2004) · [Адаптер LMX: ui.lm2:4646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4646)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a3e72a3af5d11adc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2004 (nuklear: nk_window_set_bounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2004) · [Адаптер LMX: ui.lm2:4646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4646)

- [`ui\nk_window_set_position`](../../docs/core_catalog/bindings/ui.lm2#L4742)

  # # nk_window_set_position Обновляет положение окна с переданным именем ```c void nk_window_set_position(struct nk_context*, const char *name, struct nk_vec2 pos); ```.

  **Форма вызова [`nk_window_set_position`](../../docs/core_catalog/bindings/ui.lm2#L4742):**

  ```lm2
  ui\nuklear\nk_window_set_position(input_ctx input_name input_pos)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21350) · [Адаптер LMX: ui.lm2:4732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4732)

  Источник: [nuklear.h:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2006) · [Адаптер LMX: ui.lm2:4732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4732) · [nuklear.h:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2020) · [Адаптер LMX: ui.lm2:4732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4732)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ea9cbae9607ba08c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2020 (nuklear: nk_window_set_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2020) · [Адаптер LMX: ui.lm2:4732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4732)

- [`ui\nk_window_set_size`](../../docs/core_catalog/bindings/ui.lm2#L4756)

  # # nk_window_set_size Обновляет размер окна с переданным именем ```c void nk_window_set_size(struct nk_context*, const char *name, struct nk_vec2); ```.

  **Форма вызова [`nk_window_set_size`](../../docs/core_catalog/bindings/ui.lm2#L4756):**

  ```lm2
  ui\nuklear\nk_window_set_size(input_ctx input_name input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21359) · [Адаптер LMX: ui.lm2:4746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4746)

  Источник: [nuklear.h:2022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2022) · [Адаптер LMX: ui.lm2:4746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4746) · [nuklear.h:2036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2036) · [Адаптер LMX: ui.lm2:4746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4746)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_01ccb98dda8c1abc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2036 (nuklear: nk_window_set_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2036) · [Адаптер LMX: ui.lm2:4746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4746)

### Видимая область и прокрутка

Ограничение области и смещение прокрутки определяют видимую часть содержимого.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст, содержащий окно, группу или всплывающее окно. |
| `r`, `rect` | Прямоугольник для проверки пересечения с областью отсечения или установки нового отсечения. |
| `x`, `y`, `val` | Входное смещение колеса/прокрутки: отдельные компоненты x/y в Microui, вектор val в Nuklear. |
| `id`, `title`, `arg4` (`flags`), `flags` | Id/title выбирает группу, flags задаёт её свойства при начале. |
| `x_offset`, `y_offset`, `off` (`scroll`), `offset_x`, `offset_y` | Get_* записывает текущую прокрутку через выходные указатели, set_* получает новые значения. Group_scrolled_begin/offset_begin читает и обновляет предоставленное состояние прокрутки. |

- [`ui\mu_check_clip`](../../docs/core_catalog/bindings/ui.lm2#L427)

  **Форма вызова [`mu_check_clip`](../../docs/core_catalog/bindings/ui.lm2#L427):**

  ```lm2
  ui\microui\mu_check_clip(input_ctx input_r)
  ```

  **Реализация C:** [microui.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-266)

  Источник: [microui.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-230) · [Адаптер LMX: ui.lm2:420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-420) · [microui.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-230) · [Адаптер LMX: ui.lm2:420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-420)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_05763b940ffc14fe).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:230 (microui: mu_check_clip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-230) · [Адаптер LMX: ui.lm2:420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-420)

- [`ui\mu_input_scroll`](../../docs/core_catalog/bindings/ui.lm2#L315)

  **Форма вызова [`mu_input_scroll`](../../docs/core_catalog/bindings/ui.lm2#L315):**

  ```lm2
  ui\microui\mu_input_scroll(input_ctx input_x input_y)
  ```

  **Реализация C:** [microui.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-398)

  Источник: [microui.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-242) · [Адаптер LMX: ui.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-298) · [microui.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-242) · [Адаптер LMX: ui.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-298)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_02fc9a66167c1c0b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:242 (microui: mu_input_scroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-242) · [Адаптер LMX: ui.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-298)

- [`ui\mu_set_clip`](../../docs/core_catalog/bindings/ui.lm2#L454)

  **Форма вызова [`mu_set_clip`](../../docs/core_catalog/bindings/ui.lm2#L454):**

  ```lm2
  ui\microui\mu_set_clip(input_ctx input_rect)
  ```

  **Реализация C:** [microui.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-459)

  Источник: [microui.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-249) · [Адаптер LMX: ui.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-442) · [microui.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-249) · [Адаптер LMX: ui.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-442)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_237fcdcb8275707e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:249 (microui: mu_set_clip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-249) · [Адаптер LMX: ui.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-442)

- [`ui\nk_group_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L4533)

  # # nk_group_get_scroll Получает позицию прокрутки данной группы. ```c void nk_group_get_scroll(struct nk_context*, const char *id, nk_uint *x_offset, nk_uint *y_offset); ```

  **Форма вызова [`nk_group_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L4533):**

  ```lm2
  ui\nuklear\nk_group_get_scroll(input_arg1 input_id input_x_offset input_y_offset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  -------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:23545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23545) · [Адаптер LMX: ui.lm2:4520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4520)

  Источник: [nuklear.h:2985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2985) · [Адаптер LMX: ui.lm2:4520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4520) · [nuklear.h:2999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2999) · [Адаптер LMX: ui.lm2:4520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4520)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_eefeb4575f6b0fd7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2999 (nuklear: nk_group_get_scroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2999) · [Адаптер LMX: ui.lm2:4520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4520)

- [`ui\nk_group_scrolled_begin`](../../docs/core_catalog/bindings/ui.lm2#L6522)

  # # nk_group_scrolled_begin Запускает новую группу виджетов. требуется предыдущая function макетирования для указания размера. Не отслеживает полосу прокрутки. ```c nk_bool nk_group_scrolled_begin(struct nk_context*, struct nk_scroll *off, const char *title, nk_flags); ```

  **Результат:** `true(1)`, если отображается и заполняется виджетами, или `false(0)` в противном случае.

  **Форма вызова [`nk_group_scrolled_begin`](../../docs/core_catalog/bindings/ui.lm2#L6522):**

  ```lm2
  ui\nuklear\nk_group_scrolled_begin(input_arg1 input_off input_title input_arg4)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:23490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23490) · [Адаптер LMX: ui.lm2:6506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6506)

  Источник: [nuklear.h:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2953) · [Адаптер LMX: ui.lm2:6506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6506) · [nuklear.h:2970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2970) · [Адаптер LMX: ui.lm2:6506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6506)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_81bce14f63f5e337).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2970 (nuklear: nk_group_scrolled_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2970) · [Адаптер LMX: ui.lm2:6506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6506)

- [`ui\nk_group_scrolled_end`](../../docs/core_catalog/bindings/ui.lm2#L8609)

  # # nk_group_scrolled_end Завершает группу виджетов после вызова nk_group_scrolled_offset_begin или nk_group_scrolled_begin. ```c void nk_group_scrolled_end(struct nk_context*); ```.

  **Форма вызова [`nk_group_scrolled_end`](../../docs/core_catalog/bindings/ui.lm2#L8609):**

  ```lm2
  ui\nuklear\nk_group_scrolled_end(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:23428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23428) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:2972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2972) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [nuklear.h:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2983) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_45c6dd959d26dcf9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2983 (nuklear: nk_group_scrolled_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2983) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_group_scrolled_offset_begin`](../../docs/core_catalog/bindings/ui.lm2#L6397)

  # # nk_group_scrolled_offset_begin запускает новую группу виджетов. требуется предыдущая function макетирования для указания размера. Не отслеживает полосу прокрутки. ```c nk_bool nk_group_scrolled_offset_begin(struct nk_context*, nk_uint *x_offset, nk_uint *y_offset, const char *title, nk_flags flags); ```

  **Результат:** `true(1)`, если отображается и заполняется виджетами, или `false(0)` в противном случае.

  **Форма вызова [`nk_group_scrolled_offset_begin`](../../docs/core_catalog/bindings/ui.lm2#L6397):**

  ```lm2
  ui\nuklear\nk_group_scrolled_offset_begin(input_arg1 input_x_offset input_y_offset input_title input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:23379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23379) · [Адаптер LMX: ui.lm2:6379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6379)

  Источник: [nuklear.h:2933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2933) · [Адаптер LMX: ui.lm2:6379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6379) · [nuklear.h:2951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2951) · [Адаптер LMX: ui.lm2:6379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6379)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f4373d9ab0a3625d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2951 (nuklear: nk_group_scrolled_offset_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2951) · [Адаптер LMX: ui.lm2:6379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6379)

- [`ui\nk_group_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L4444)

  # # nk_group_set_scroll Устанавливает положение прокрутки данной группы. ```c void nk_group_set_scroll(struct nk_context*, const char *id, nk_uint x_offset, nk_uint y_offset); ```

  **Форма вызова [`nk_group_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L4444):**

  ```lm2
  ui\nuklear\nk_group_set_scroll(input_arg1 input_id input_x_offset input_y_offset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  -------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:23585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23585) · [Адаптер LMX: ui.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4431)

  Источник: [nuklear.h:3001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3001) · [Адаптер LMX: ui.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4431) · [nuklear.h:3015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3015) · [Адаптер LMX: ui.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4431)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_441e904cfc04e35a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3015 (nuklear: nk_group_set_scroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3015) · [Адаптер LMX: ui.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4431)

- [`ui\nk_input_scroll`](../../docs/core_catalog/bindings/ui.lm2#L6917)

  Копирует последнее значение прокрутки мыши в nuklear.

  **Форма вызова [`nk_input_scroll`](../../docs/core_catalog/bindings/ui.lm2#L6917):**

  ```lm2
  ui\nuklear\nk_input_scroll(input_arg1 input_val)
  ```

  <a id="worked-capi_a5ea3929d14bdd72"></a>
  **Пример на LMX · `nk_input_scroll`**

  Посчитаем вызовы `nk_input_scroll` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui\nuklear\nk_input_scroll(inputStructNkContext1 val)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно это значение прокрутки. Таким образом, оно не обязательно исходит от мыши, а также может исходить от шариков, дорожек, линейных направляющих или других программ.

  ```c
  void nk_input_scroll(struct nk_context *ctx, struct nk_vec2 val);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:18379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18379) · [Адаптер LMX: ui.lm2:6910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6910)

  Источник: [nuklear.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-892) · [Адаптер LMX: ui.lm2:6910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6910) · [nuklear.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-906) · [Адаптер LMX: ui.lm2:6910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6910)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a5ea3929d14bdd72).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:906 (nuklear: nk_input_scroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-906) · [Адаптер LMX: ui.lm2:6910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6910)

- [`ui\nk_popup_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L2006)

  **Форма вызова [`nk_popup_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L2006):**

  ```lm2
  ui\nuklear\nk_popup_get_scroll(input_arg1 input_offset_x input_offset_y)
  ```

  **Реализация в заголовке:** [nuklear.h:21692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21692) · [Адаптер LMX: ui.lm2:1997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1997)

  Источник: [nuklear.h:3783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3783) · [Адаптер LMX: ui.lm2:1997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1997) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:1997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1997)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b7b46ecc70909937).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3783 (nuklear: nk_popup_get_scroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3783) · [Адаптер LMX: ui.lm2:1997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1997)

- [`ui\nk_popup_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L5986)

  **Форма вызова [`nk_popup_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L5986):**

  ```lm2
  ui\nuklear\nk_popup_set_scroll(input_arg1 input_offset_x input_offset_y)
  ```

  **Реализация в заголовке:** [nuklear.h:21709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21709) · [Адаптер LMX: ui.lm2:5977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5977)

  Источник: [nuklear.h:3784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3784) · [Адаптер LMX: ui.lm2:5977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5977) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5977)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3a89a06565b455d3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3784 (nuklear: nk_popup_set_scroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3784) · [Адаптер LMX: ui.lm2:5977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5977)

- [`ui\nk_window_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L2019)

  # # nk_window_get_scroll Получает offset прокрутки для текущего окна.

  **Форма вызова [`nk_window_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L2019):**

  ```lm2
  ui\nuklear\nk_window_get_scroll(input_ctx input_offset_x input_offset_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: вызывайте эту function только между вызовами `nk_begin_xxx` и `nk_end`

  ```c
  void nk_window_get_scroll(struct nk_context *ctx, nk_uint *offset_x, nk_uint *offset_y);
  ```

  Parameter | Описание
  -------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21185) · [Адаптер LMX: ui.lm2:2010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2010)

  Источник: [nuklear.h:1835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1835) · [Адаптер LMX: ui.lm2:2010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2010) · [nuklear.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1851) · [Адаптер LMX: ui.lm2:2010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2010)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_bca3f8c9d8469224).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1851 (nuklear: nk_window_get_scroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1851) · [Адаптер LMX: ui.lm2:2010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2010)

- [`ui\nk_window_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L5999)

  # # nk_window_set_scroll Устанавливает offset прокрутки для текущего окна.

  **Форма вызова [`nk_window_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L5999):**

  ```lm2
  ui\nuklear\nk_window_set_scroll(input_ctx input_offset_x input_offset_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: вызывайте эту function только между вызовами `nk_begin_xxx` и `nk_end`

  ```c
  void nk_window_set_scroll(struct nk_context *ctx, nk_uint offset_x, nk_uint offset_y);
  ```

  Parameter | Описание
  -------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21368) · [Адаптер LMX: ui.lm2:5990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5990)

  Источник: [nuklear.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2053) · [Адаптер LMX: ui.lm2:5990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5990) · [nuklear.h:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2069) · [Адаптер LMX: ui.lm2:5990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5990)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_493d51c4b21bc0a8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2069 (nuklear: nk_window_set_scroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2069) · [Адаптер LMX: ui.lm2:5990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5990)

<a id="example-capi_05763b940ffc14fe"></a>
#### Пример на LMX · `mu_check_clip`

Область вывода начинается в (0, 0) и имеет размер 10 × 10. Прямоугольник 2 × 2 начинается в (20, 20). Стоит ли его рисовать?

```lm2
SkipRectangle:
    @ui\microui\mu_Context: context
    ui\microui\mu_Rect: rectangle
    return: int
    run:
        int: clipping := ui\microui\mu_check_clip(context rectangle)
        return: clipping = 2
```

Код 2 означает, что прямоугольник полностью за пределами области. Рисование можно пропустить.

[`mu_check_clip`](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_05763b940ffc14fe) · [Исходные данные](../../docs/core_catalog/bindings/graphics_microui.help.lm2#L50) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_microui.help.lm2#L64)

**Практические примеры**

- [Накопить текст и состояние клавиш для интерфейса](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#scenario-more_systems_microui_input)
