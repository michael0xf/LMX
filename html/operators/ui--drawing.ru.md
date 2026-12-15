# Рисование и draw lists

Рисование и draw lists — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Рисование формирует команды для линий, фигур, текста и изображений. Контур можно накапливать по точкам, затем обвести или заполнить; clip ограничивает результат текущей областью. Готовый список команд передают renderer.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L9) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L900) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

<a id="purpose-drawing"></a>
## Рисование и draw lists

### Заполненные фигуры

Операции формируют заполнение указанной фигуры выбранным цветом.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`list`), `arg1` (`b`), `arg1` (`ctx`) | Контекст интерфейса, список рисования или буфер команд, в который добавляются фигуры. |
| `rect`, `x`, `y`, `w`, `h`, `b`, `arg2` (`r`), `arg2` (`rect`), `arg2` (`b`), `arg3` (`b`), `bounds`, `arg1` (`r`), `pos`, `size`, `xywh`, `r` | Прямоугольник задаётся x/y и шириной/высотой, векторами pos/size либо четырьмя значениями xywh. Layout_space_rect_* преобразует bounds между локальными и экранными координатами. |
| `center`, `radius`, `a`, `c`, `x0`, `y0`, `x1`, `y1`, `x2`, `y2` | Центр и радиус круга либо три вершины треугольника. Координаты передаются входными значениями. |
| `points`, `count` (`points_count`), `point_count` | Входные вершины многоугольника и их число; points содержит nk_vec2 либо последовательные пары float x/y. |
| `color`, `col`, `segs`, `arg4` (`color`), `arg5` (`aliasing`), `arg3` (`col`), `rounding`, `arg5` (`col`), `arg3` (`c`), `arg4` (`col`), `arg4` (`c`), `arg8` (`c`) | Цвет заливки, радиус скругления, число сегментов окружности и режим сглаживания. |
| `arg1` (`in`), `arg1` (`i`), `arg2` (`id`), `down`, `i`, `id` | Сохранённый ввод, кнопка мыши и проверяемое состояние для запросов попадания в прямоугольник. |
| `arg3` (`timer`), `arg4` (`delay`), `arg5` (`clicked`) | Hover-проверки читают и обновляют timer в секундах; delay — требуемая задержка. Clicked хранит факт нажатия и сбрасывается при движении. |
| `result`, `pad_x`, `pad_y`, `arg5` (`direction`) | Triangle_from_direction записывает три вершины в result, используя заданное направление и отступы внутри r. |

- [`ui\mu_draw_box`](../../docs/core_catalog/bindings/ui.lm2#L467)

  **Форма вызова [`mu_draw_box`](../../docs/core_catalog/bindings/ui.lm2#L467):**

  ```lm2
  ui\microui\mu_draw_box(input_ctx input_rect input_color)
  ```

  **Реализация C:** [microui.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-477)

  Источник: [microui.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-251) · [Адаптер LMX: ui.lm2:459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-459) · [microui.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-251) · [Адаптер LMX: ui.lm2:459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-459)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_ccba02d05aeb0903).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:251 (microui: mu_draw_box)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-251) · [Адаптер LMX: ui.lm2:459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-459)

- [`ui\mu_draw_rect`](../../docs/core_catalog/bindings/ui.lm2#L474)

  **Форма вызова [`mu_draw_rect`](../../docs/core_catalog/bindings/ui.lm2#L474):**

  ```lm2
  ui\microui\mu_draw_rect(input_ctx input_rect input_color)
  ```

  **Реализация C:** [microui.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-466)

  Источник: [microui.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-250) · [Адаптер LMX: ui.lm2:459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-459) · [microui.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-250) · [Адаптер LMX: ui.lm2:459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-459)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_7f31eaa7dc8c1e50).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:250 (microui: mu_draw_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-250) · [Адаптер LMX: ui.lm2:459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-459)

- [`ui\mu_rect`](../../docs/core_catalog/bindings/ui.lm2#L43)

  **Форма вызова [`mu_rect`](../../docs/core_catalog/bindings/ui.lm2#L43):**

  ```lm2
  ui\microui\mu_rect(input_x input_y input_w input_h)
  ```

  **Реализация C:** [microui.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-83)

  Источник: [microui.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-217) · [Адаптер LMX: ui.lm2:35](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-35) · [microui.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-217) · [Адаптер LMX: ui.lm2:35](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-35)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_6601e60ce9e2b712).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:217 (microui: mu_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-217) · [Адаптер LMX: ui.lm2:35](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-35)

- [`ui\nk_draw_list_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L6760)

  **Форма вызова [`nk_draw_list_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L6760):**

  ```lm2
  ui\nuklear\nk_draw_list_fill_circle(input_arg1 input_center input_radius input_col input_segs)
  ```

  **Реализация в заголовке:** [nuklear.h:10890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10890) · [Адаптер LMX: ui.lm2:6747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6747)

  Источник: [nuklear.h:5122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5122) · [Адаптер LMX: ui.lm2:6747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6747) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6747)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f472eb137f1936f8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5122 (nuklear: nk_draw_list_fill_circle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5122) · [Адаптер LMX: ui.lm2:6747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6747)

- [`ui\nk_draw_list_fill_poly_convex`](../../docs/core_catalog/bindings/ui.lm2#L6575)

  **Форма вызова [`nk_draw_list_fill_poly_convex`](../../docs/core_catalog/bindings/ui.lm2#L6575):**

  ```lm2
  ui\nuklear\nk_draw_list_fill_poly_convex(input_arg1 input_points input_count input_arg4 input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:10506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10506) · [Адаптер LMX: ui.lm2:6561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6561)

  Источник: [nuklear.h:5123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5123) · [Адаптер LMX: ui.lm2:6561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6561) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6561)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cf12bae55bb47461).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5123 (nuklear: nk_draw_list_fill_poly_convex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5123) · [Адаптер LMX: ui.lm2:6561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6561)

- [`ui\nk_draw_list_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L6661)

  заполнить

  **Форма вызова [`nk_draw_list_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L6661):**

  ```lm2
  ui\nuklear\nk_draw_list_fill_rect(input_arg1 input_rect input_arg3 input_rounding)
  ```

  **Реализация в заголовке:** [nuklear.h:10805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10805) · [Адаптер LMX: ui.lm2:6649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6649)

  Источник: [nuklear.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5118) · [Адаптер LMX: ui.lm2:6649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6649) · [nuklear.h:5119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5119) · [Адаптер LMX: ui.lm2:6649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6649)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_628139bff312d49a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5119 (nuklear: nk_draw_list_fill_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5119) · [Адаптер LMX: ui.lm2:6649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6649)

- [`ui\nk_draw_list_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L6811)

  **Форма вызова [`nk_draw_list_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L6811):**

  ```lm2
  ui\nuklear\nk_draw_list_fill_triangle(input_arg1 input_a input_b input_c input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:10868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10868) · [Адаптер LMX: ui.lm2:6800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6800)

  Источник: [nuklear.h:5121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5121) · [Адаптер LMX: ui.lm2:6800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6800) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6800)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1b23eae63d02dff6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5121 (nuklear: nk_draw_list_fill_triangle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5121) · [Адаптер LMX: ui.lm2:6800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6800)

- [`ui\nk_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L2761)

  **Фрагмент исходного примера:**

  ```c

  nk_fill_rect(canvas.painter, nk_rect(x + 15, y + 15, 210, 210), 5, nk_rgb(247, 230, 154));
  nk_fill_rect(canvas.painter, nk_rect(x + 20, y + 20, 200, 200), 5, nk_rgb(188, 174, 118));
  /* nk_draw_text(canvas.painter, nk_rect(x + 30, y + 30, 150, 20), "Text to draw", 12, &font->handle, nk_rgb(188,174,118), nk_rgb(0,0,0)); */
  nk_fill_rect(canvas.painter, nk_rect(x + 250, y + 20, 100, 100), 0, nk_rgb(0,0,255));
  nk_fill_circle(canvas.painter, nk_rect(x + 20, y + 250, 100, 100), nk_rgb(255,0,0));
  nk_fill_triangle(canvas.painter, x + 250, y + 250, x + 350, y + 250, x + 300, y + 350, nk_rgb(0,255,0));
  nk_fill_arc(canvas.painter, x + 300, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, nk_rgb(255,255,0));

  {
      float points[12];
      points[0]  = x + 200; points[1]  = y + 250;
      points[2]  = x + 250; points[3]  = y + 350;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L2761):**

  ```lm2
  ui\nuklear\nk_fill_circle(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:9516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9516) · [Адаптер LMX: ui.lm2:2752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2752)

  Источник: [nuklear.h:4909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4909) · [Адаптер LMX: ui.lm2:2752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2752) · [canvas.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e222a6085cb8f729).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4909 (nuklear: nk_fill_circle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4909) · [Адаптер LMX: ui.lm2:2752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2752)

- [`ui\nk_fill_polygon`](../../docs/core_catalog/bindings/ui.lm2#L2499)

  **Фрагмент исходного примера:**

  ```c
      points[2]  = x + 250; points[3]  = y + 350;
      points[4]  = x + 225; points[5]  = y + 350;
      points[6]  = x + 200; points[7]  = y + 300;
      points[8]  = x + 175; points[9]  = y + 350;
      points[10] = x + 150; points[11] = y + 350;
      nk_fill_polygon(canvas.painter, points, 6, nk_rgb(0,0,0));
  }

  {
      float points[12];
      points[0]  = x + 200; points[1]  = y + 370;
      points[2]  = x + 250; points[3]  = y + 470;
      points[4]  = x + 225; points[5]  = y + 470;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_fill_polygon`](../../docs/core_catalog/bindings/ui.lm2#L2499):**

  ```lm2
  ui\nuklear\nk_fill_polygon(input_arg1 input_points input_point_count input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:9646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9646) · [Адаптер LMX: ui.lm2:2488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2488)

  Источник: [nuklear.h:4912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4912) · [Адаптер LMX: ui.lm2:2488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2488) · [canvas.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_935a11d991aaa49a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4912 (nuklear: nk_fill_polygon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4912) · [Адаптер LMX: ui.lm2:2488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2488)

- [`ui\nk_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L2697)

  заполненные оттенки

  **Фрагмент исходного примера:**

  ```c
  if (canvas_begin(ctx, &canvas, NK_WINDOW_BORDER|NK_WINDOW_MOVABLE|NK_WINDOW_SCALABLE|
      NK_WINDOW_CLOSABLE|NK_WINDOW_MINIMIZABLE|NK_WINDOW_TITLE, 10, 10, 500, 550, nk_rgb(250,250,250)))
  {
      float x = canvas.painter->clip.x, y = canvas.painter->clip.y;

      nk_fill_rect(canvas.painter, nk_rect(x + 15, y + 15, 210, 210), 5, nk_rgb(247, 230, 154));
      nk_fill_rect(canvas.painter, nk_rect(x + 20, y + 20, 200, 200), 5, nk_rgb(188, 174, 118));
      /* nk_draw_text(canvas.painter, nk_rect(x + 30, y + 30, 150, 20), "Text to draw", 12, &font->handle, nk_rgb(188,174,118), nk_rgb(0,0,0)); */
      nk_fill_rect(canvas.painter, nk_rect(x + 250, y + 20, 100, 100), 0, nk_rgb(0,0,255));
      nk_fill_circle(canvas.painter, nk_rect(x + 20, y + 250, 100, 100), nk_rgb(255,0,0));
      nk_fill_triangle(canvas.painter, x + 250, y + 250, x + 350, y + 250, x + 300, y + 350, nk_rgb(0,255,0));
      nk_fill_arc(canvas.painter, x + 300, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, nk_rgb(255,255,0));

  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L2697):**

  ```lm2
  ui\nuklear\nk_fill_rect(input_arg1 input_arg2 input_rounding input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:9445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9445) · [Адаптер LMX: ui.lm2:2685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2685)

  Источник: [nuklear.h:4906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4906) · [Адаптер LMX: ui.lm2:2685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2685) · [nuklear.h:4907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4907) · [Адаптер LMX: ui.lm2:2685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2685)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_117e44cc097a7762).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4907 (nuklear: nk_fill_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4907) · [Адаптер LMX: ui.lm2:2685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2685)

- [`ui\nk_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L2578)

  **Фрагмент исходного примера:**

  ```c
  nk_fill_rect(canvas.painter, nk_rect(x + 15, y + 15, 210, 210), 5, nk_rgb(247, 230, 154));
  nk_fill_rect(canvas.painter, nk_rect(x + 20, y + 20, 200, 200), 5, nk_rgb(188, 174, 118));
  /* nk_draw_text(canvas.painter, nk_rect(x + 30, y + 30, 150, 20), "Text to draw", 12, &font->handle, nk_rgb(188,174,118), nk_rgb(0,0,0)); */
  nk_fill_rect(canvas.painter, nk_rect(x + 250, y + 20, 100, 100), 0, nk_rgb(0,0,255));
  nk_fill_circle(canvas.painter, nk_rect(x + 20, y + 250, 100, 100), nk_rgb(255,0,0));
  nk_fill_triangle(canvas.painter, x + 250, y + 250, x + 350, y + 250, x + 300, y + 350, nk_rgb(0,255,0));
  nk_fill_arc(canvas.painter, x + 300, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, nk_rgb(255,255,0));

  {
      float points[12];
      points[0]  = x + 200; points[1]  = y + 250;
      points[2]  = x + 250; points[3]  = y + 350;
      points[4]  = x + 225; points[5]  = y + 350;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L2578):**

  ```lm2
  ui\nuklear\nk_fill_triangle(input_arg1 input_x0 input_y0 input_x1 input_y1 input_x2 input_y2 input_arg8)
  ```

  **Реализация в заголовке:** [nuklear.h:9598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9598) · [Адаптер LMX: ui.lm2:2564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2564)

  Источник: [nuklear.h:4911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4911) · [Адаптер LMX: ui.lm2:2564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2564) · [canvas.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4ef062c4e121d69e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4911 (nuklear: nk_fill_triangle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4911) · [Адаптер LMX: ui.lm2:2564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2564)

- [`ui\nk_get_null_rect`](../../docs/core_catalog/bindings/ui.lm2#L7495)

  **Форма вызова [`nk_get_null_rect`](../../docs/core_catalog/bindings/ui.lm2#L7495):**

  ```lm2
  ui\nuklear\nk_get_null_rect()
  ```

  **Реализация в заголовке:** [nuklear.h:6718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6718) · [Адаптер LMX: ui.lm2:7490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7490)

  Источник: [nuklear.h:4055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4055) · [Адаптер LMX: ui.lm2:7490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7490)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d36094e3eb4d3fc2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4055 (nuklear: nk_get_null_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4055) · [Адаптер LMX: ui.lm2:7490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7490)

- [`ui\nk_input_any_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2046)

  **Форма вызова [`nk_input_any_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2046):**

  ```lm2
  ui\nuklear\nk_input_any_mouse_click_in_rect(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:18487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18487) · [Адаптер LMX: ui.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2038)

  Источник: [nuklear.h:4966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4966) · [Адаптер LMX: ui.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2038) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4955) · [Адаптер LMX: ui.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2038)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4d56cd26de1674ab).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4966 (nuklear: nk_input_any_mouse_click_in_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4966) · [Адаптер LMX: ui.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2038)

- [`ui\nk_input_has_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L1990)

  **Фрагмент исходного примера:**

  ```c
  circle.y = node->bounds.y + space * (float)(n+1);
  circle.w = 8; circle.h = 8;
  nk_fill_circle(canvas, circle, nk_rgb(100, 100, 100));

  /* start linking process */
  if (nk_input_has_mouse_click_down_in_rect(in, NK_BUTTON_LEFT, circle, nk_true)) {
      nodedit->linking.active = nk_true;
      nodedit->linking.node = it;
      nodedit->linking.input_id = it->ID;
      nodedit->linking.input_slot = n;
  }

  /* draw curve from linked node slot to mouse position */
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_input_has_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L1990):**

  ```lm2
  ui\nuklear\nk_input_has_mouse_click_down_in_rect(input_arg1 input_arg2 input_arg3 input_down)
  ```

  **Реализация в заголовке:** [nuklear.h:18458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18458) · [Адаптер LMX: ui.lm2:1978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1978)

  Источник: [nuklear.h:4963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4963) · [Адаптер LMX: ui.lm2:1978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1978) · [node_editor.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-234)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_464727fac2af597f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4963 (nuklear: nk_input_has_mouse_click_down_in_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4963) · [Адаптер LMX: ui.lm2:1978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1978)

- [`ui\nk_input_has_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L1957)

  **Форма вызова [`nk_input_has_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L1957):**

  ```lm2
  ui\nuklear\nk_input_has_mouse_click_in_rect(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:18431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18431) · [Адаптер LMX: ui.lm2:1939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1939)

  Источник: [nuklear.h:4961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4961) · [Адаптер LMX: ui.lm2:1939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1939) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4955) · [Адаптер LMX: ui.lm2:1939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1939)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_68d43e2cdb6ef8d8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4961 (nuklear: nk_input_has_mouse_click_in_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4961) · [Адаптер LMX: ui.lm2:1939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1939)

- [`ui\nk_input_is_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2006)

  **Форма вызова [`nk_input_is_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2006):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_click_down_in_rect(input_i input_id input_b input_down)
  ```

  **Реализация в заголовке:** [nuklear.h:18477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18477) · [Адаптер LMX: ui.lm2:1994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1994)

  Источник: [nuklear.h:4965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4965) · [Адаптер LMX: ui.lm2:1994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1994) · [nuklear.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-461) · [Адаптер LMX: ui.lm2:1994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1994)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_bd1c6c553d849b36).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4965 (nuklear: nk_input_is_mouse_click_down_in_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4965) · [Адаптер LMX: ui.lm2:1994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1994)

- [`ui\nk_input_is_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L1965)

  **Форма вызова [`nk_input_is_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L1965):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_click_in_rect(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:18467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18467) · [Адаптер LMX: ui.lm2:1939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1939)

  Источник: [nuklear.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4964) · [Адаптер LMX: ui.lm2:1939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1939) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4955) · [Адаптер LMX: ui.lm2:1939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1939)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c772194526f8abd5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4964 (nuklear: nk_input_is_mouse_click_in_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4964) · [Адаптер LMX: ui.lm2:1939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1939)

- [`ui\nk_input_is_mouse_hovering_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L1774)

  **Форма вызова [`nk_input_is_mouse_hovering_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L1774):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_hovering_delay_rect(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:18528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18528) · [Адаптер LMX: ui.lm2:1763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1763)

  Источник: [nuklear.h:4970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4970) · [Адаптер LMX: ui.lm2:1763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1763) · [nuklear.h:18520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18520) · [Адаптер LMX: ui.lm2:1763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1763)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1861e8d57a8ee7d4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4970 (nuklear: nk_input_is_mouse_hovering_delay_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4970) · [Адаптер LMX: ui.lm2:1763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1763)

- [`ui\nk_input_is_mouse_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2053)

  **Фрагмент исходного примера:**

  ```c
          circle.x = node->bounds.x-4;
          circle.y = node->bounds.y + space * (float)(n+1);
          circle.w = 8; circle.h = 8;
          nk_fill_circle(canvas, circle, nk_rgb(100, 100, 100));
          if (nk_input_is_mouse_released(in, NK_BUTTON_LEFT) &&
              nk_input_is_mouse_hovering_rect(in, circle) &&
              nodedit->linking.active && nodedit->linking.node != it) {
              nodedit->linking.active = nk_false;
              node_editor_link(nodedit, nodedit->linking.input_id,
                  nodedit->linking.input_slot, it->ID, n);
          }
      }
  }
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_input_is_mouse_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2053):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_hovering_rect(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:18495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18495) · [Адаптер LMX: ui.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2038)

  Источник: [nuklear.h:4968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4968) · [Адаптер LMX: ui.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2038) · [node_editor.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-260)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1039e1176058c92e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4968 (nuklear: nk_input_is_mouse_hovering_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4968) · [Адаптер LMX: ui.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2038)

- [`ui\nk_input_is_mouse_hovering_still_delay_clicked_rect`](../../docs/core_catalog/bindings/ui.lm2#L1801)

  **Форма вызова [`nk_input_is_mouse_hovering_still_delay_clicked_rect`](../../docs/core_catalog/bindings/ui.lm2#L1801):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_hovering_still_delay_clicked_rect(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:18602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18602) · [Адаптер LMX: ui.lm2:1787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1787)

  Источник: [nuklear.h:4972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4972) · [Адаптер LMX: ui.lm2:1787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1787) · [nuklear.h:18593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18593) · [Адаптер LMX: ui.lm2:1787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1787)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c11fdfabd399bc11).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4972 (nuklear: nk_input_is_mouse_hovering_still_delay_clicked_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4972) · [Адаптер LMX: ui.lm2:1787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1787)

- [`ui\nk_input_is_mouse_hovering_still_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L1782)

  **Фрагмент исходного примера:**

  ```c
  nk_label(ctx, "Hover motionless for a default delayed tooltip", NK_TEXT_LEFT);
  nk_do_tooltip_delay(ctx, "This is a delayed tooltip", bounds, &delay_timer);

  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Hover motionless longer a custom delayed tooltip", NK_TEXT_LEFT);
  if (nk_input_is_mouse_hovering_still_delay_rect(ctx, bounds, &delay_timer, 1.5)) {
      nk_tooltip(ctx, "This is a custom delayed tooltip");
  }

  bounds = nk_widget_bounds(ctx);
  if (nk_button_label(ctx, "Delayed tooltip with click sensitivity")) {
      clicked = nk_true;
  }
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_input_is_mouse_hovering_still_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L1782):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_hovering_still_delay_rect(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:18561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18561) · [Адаптер LMX: ui.lm2:1763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1763)

  Источник: [nuklear.h:4971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4971) · [Адаптер LMX: ui.lm2:1763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1763) · [overview.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-891)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_efec70ec48a28bac).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4971 (nuklear: nk_input_is_mouse_hovering_still_delay_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4971) · [Адаптер LMX: ui.lm2:1763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1763)

- [`ui\nk_input_is_mouse_hovering_still_rect`](../../docs/core_catalog/bindings/ui.lm2#L2060)

  **Форма вызова [`nk_input_is_mouse_hovering_still_rect`](../../docs/core_catalog/bindings/ui.lm2#L2060):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_hovering_still_rect(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:18507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18507) · [Адаптер LMX: ui.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2038)

  Источник: [nuklear.h:4969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4969) · [Адаптер LMX: ui.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2038) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4955) · [Адаптер LMX: ui.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2038)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6f3b94e022234f63).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4969 (nuklear: nk_input_is_mouse_hovering_still_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4969) · [Адаптер LMX: ui.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2038)

- [`ui\nk_input_is_mouse_prev_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2067)

  **Фрагмент исходного примера:**

  ```c

  /* scaler */
  bounds = nk_widget_bounds(ctx);
  nk_spacing(ctx, 1);
  if ((nk_input_is_mouse_hovering_rect(in, bounds) ||
      nk_input_is_mouse_prev_hovering_rect(in, bounds)) &&
      nk_input_is_mouse_down(in, NK_BUTTON_LEFT))
  {
      a = row_layout[0] + in->mouse.delta.x;
      b = row_layout[2] - in->mouse.delta.x;
  }

  /* middle space */
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_input_is_mouse_prev_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2067):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_prev_hovering_rect(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:18634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18634) · [Адаптер LMX: ui.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2038)

  Источник: [nuklear.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4967) · [Адаптер LMX: ui.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2038) · [overview.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-1352)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2cec70e455b1cfb0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4967 (nuklear: nk_input_is_mouse_prev_hovering_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4967) · [Адаптер LMX: ui.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2038)

- [`ui\nk_layout_space_rect_to_local`](../../docs/core_catalog/bindings/ui.lm2#L1748)

  # # nk_layout_space_rect_to_local Преобразует прямоугольник из пространства макета в пространство экрана ```c struct nk_rect nk_layout_space_rect_to_local(struct nk_context*, struct nk_rect); ```

  **Результат:** преобразован `nk_rect` в координаты пространства макета

  **Фрагмент исходного примера:**

  ```c
  }
  {
      /* node connector and linking */
      float space;
      struct nk_rect bounds;
      bounds = nk_layout_space_rect_to_local(ctx, node->bounds);
      bounds.x += nodedit->scrolling.x;
      bounds.y += nodedit->scrolling.y;
      it->bounds = bounds;

      /* output connector */
      space = node->bounds.h / (float)((it->output_count) + 1);
      for (n = 0; n < it->output_count; ++n) {
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_space_rect_to_local`](../../docs/core_catalog/bindings/ui.lm2#L1748):**

  ```lm2
  ui\nuklear\nk_layout_space_rect_to_local(input_ctx input_bounds)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:22800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22800) · [Адаптер LMX: ui.lm2:1737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1737)

  Источник: [nuklear.h:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2768) · [Адаптер LMX: ui.lm2:1737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1737) · [nuklear.h:2782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2782) · [Адаптер LMX: ui.lm2:1737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1737)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6f57cc3f1aa15671).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2782 (nuklear: nk_layout_space_rect_to_local)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2782) · [Адаптер LMX: ui.lm2:1737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1737)

- [`ui\nk_layout_space_rect_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L1758)

  # # nk_layout_space_rect_to_screen Преобразует прямоугольник из пространства экрана в пространство макета ```c struct nk_rect nk_layout_space_rect_to_screen(struct nk_context*, struct nk_rect); ```

  **Результат:** преобразован `nk_rect` в координаты экранного пространства

  **Фрагмент исходного примера:**

  ```c
  /* always have last selected node on top */

  node = nk_window_get_panel(ctx);
  if (nk_input_mouse_clicked(in, NK_BUTTON_LEFT, node->bounds) &&
      (!(it->prev && nk_input_mouse_clicked(in, NK_BUTTON_LEFT,
      nk_layout_space_rect_to_screen(ctx, node->bounds)))) &&
      nodedit->end != it)
  {
      updated = it;
  }

  /* ================= NODE CONTENT =====================*/
  nk_layout_row_dynamic(ctx, 25, 1);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_layout_space_rect_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L1758):**

  ```lm2
  ui\nuklear\nk_layout_space_rect_to_screen(input_ctx input_bounds)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:22784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22784) · [Адаптер LMX: ui.lm2:1737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1737)

  Источник: [nuklear.h:2752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2752) · [Адаптер LMX: ui.lm2:1737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1737) · [nuklear.h:2766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2766) · [Адаптер LMX: ui.lm2:1737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1737)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d925e97217e6fa61).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2766 (nuklear: nk_layout_space_rect_to_screen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2766) · [Адаптер LMX: ui.lm2:1737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1737)

- [`ui\nk_rect`](../../docs/core_catalog/bindings/ui.lm2#L1172)

  **Фрагмент исходного примера:**

  ```c
  /* nuklear - v1.00 - public domain */
  static void
  calculator(struct nk_context *ctx)
  {
      if (nk_begin(ctx, "Calculator", nk_rect(10, 10, 180, 250),
          NK_WINDOW_BORDER|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_MOVABLE))
      {
          static int set = 0, prev = 0, op = 0;
          static const char numbers[] = "789456123";
          static const char ops[] = "+-*/";
          static double a = 0, b = 0;
          static double *current = &a;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_rect`](../../docs/core_catalog/bindings/ui.lm2#L1172):**

  ```lm2
  ui\nuklear\nk_rect(input_x input_y input_w input_h)
  ```

  **Реализация в заголовке:** [nuklear.h:6723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6723) · [Адаптер LMX: ui.lm2:1164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1164)

  Источник: [nuklear.h:4056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4056) · [Адаптер LMX: ui.lm2:1164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1164) · [calculator.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcalculator.c&lang=ru#line-5)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8f687397fc6da765).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4056 (nuklear: nk_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4056) · [Адаптер LMX: ui.lm2:1164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1164)

- [`ui\nk_rect_pos`](../../docs/core_catalog/bindings/ui.lm2#L8390)

  **Форма вызова [`nk_rect_pos`](../../docs/core_catalog/bindings/ui.lm2#L8390):**

  ```lm2
  ui\nuklear\nk_rect_pos(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:6756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6756) · [Адаптер LMX: ui.lm2:8385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8385)

  Источник: [nuklear.h:4061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4061) · [Адаптер LMX: ui.lm2:8385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8385) · [nuklear.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-461) · [Адаптер LMX: ui.lm2:8385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8385)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f965509a36425859).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4061 (nuklear: nk_rect_pos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4061) · [Адаптер LMX: ui.lm2:8385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8385)

- [`ui\nk_rect_size`](../../docs/core_catalog/bindings/ui.lm2#L8395)

  **Форма вызова [`nk_rect_size`](../../docs/core_catalog/bindings/ui.lm2#L8395):**

  ```lm2
  ui\nuklear\nk_rect_size(input_arg1)
  ```

  <a id="worked-capi_95bf46e65626fbac"></a>
  **Пример на LMX · `nk_rect_size`**

  Соберём входные данные для `nk_rect_size` в одном описании метода.

  ```lm2
  ReadNkRectSize:
      inputStructNkRect1 :ui\nuklear\struct_nk_rect
      return: ui\nuklear\struct_nk_vec2
      run:
          return: ui\nuklear\nk_rect_size(inputStructNkRect1)
  ```

  При вызове `run` получим значение типа `struct_nk_vec2`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [nuklear.h:6763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6763) · [Адаптер LMX: ui.lm2:8385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8385)

  Источник: [nuklear.h:4062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4062) · [Адаптер LMX: ui.lm2:8385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8385) · [nuklear.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-461) · [Адаптер LMX: ui.lm2:8385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8385)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_95bf46e65626fbac).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4062 (nuklear: nk_rect_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4062) · [Адаптер LMX: ui.lm2:8385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8385)

- [`ui\nk_recta`](../../docs/core_catalog/bindings/ui.lm2#L8406)

  **Форма вызова [`nk_recta`](../../docs/core_catalog/bindings/ui.lm2#L8406):**

  ```lm2
  ui\nuklear\nk_recta(input_pos input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:6741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6741) · [Адаптер LMX: ui.lm2:8400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8400)

  Источник: [nuklear.h:4058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4058) · [Адаптер LMX: ui.lm2:8400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8400)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f6b5b004204bd5a1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4058 (nuklear: nk_recta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4058) · [Адаптер LMX: ui.lm2:8400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8400)

- [`ui\nk_recti`](../../docs/core_catalog/bindings/ui.lm2#L1259)

  **Форма вызова [`nk_recti`](../../docs/core_catalog/bindings/ui.lm2#L1259):**

  ```lm2
  ui\nuklear\nk_recti(input_x input_y input_w input_h)
  ```

  **Реализация в заголовке:** [nuklear.h:6731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6731) · [Адаптер LMX: ui.lm2:1251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1251)

  Источник: [nuklear.h:4057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4057) · [Адаптер LMX: ui.lm2:1251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1251) · [nuklear.h:4057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4057) · [Адаптер LMX: ui.lm2:1251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1251)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_748af6d966dd51c9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4057 (nuklear: nk_recti)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4057) · [Адаптер LMX: ui.lm2:1251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1251)

- [`ui\nk_rectiv`](../../docs/core_catalog/bindings/ui.lm2#L1072)

  **Форма вызова [`nk_rectiv`](../../docs/core_catalog/bindings/ui.lm2#L1072):**

  ```lm2
  ui\nuklear\nk_rectiv(input_xywh)
  ```

  **Реализация в заголовке:** [nuklear.h:6751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6751) · [Адаптер LMX: ui.lm2:1067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1067)

  Источник: [nuklear.h:4060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4060) · [Адаптер LMX: ui.lm2:1067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1067) · [nuklear.h:4060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4060) · [Адаптер LMX: ui.lm2:1067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1067)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1dc61381afc91398).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4060 (nuklear: nk_rectiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4060) · [Адаптер LMX: ui.lm2:1067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1067)

- [`ui\nk_rectv`](../../docs/core_catalog/bindings/ui.lm2#L1017)

  **Форма вызова [`nk_rectv`](../../docs/core_catalog/bindings/ui.lm2#L1017):**

  ```lm2
  ui\nuklear\nk_rectv(input_xywh)
  ```

  **Реализация в заголовке:** [nuklear.h:6746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6746) · [Адаптер LMX: ui.lm2:1012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1012)

  Источник: [nuklear.h:4059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4059) · [Адаптер LMX: ui.lm2:1012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1012) · [nuklear.h:4059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4059) · [Адаптер LMX: ui.lm2:1012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1012)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b3518efc05bd7e5e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4059 (nuklear: nk_rectv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4059) · [Адаптер LMX: ui.lm2:1012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1012)

- [`ui\nk_triangle_from_direction`](../../docs/core_catalog/bindings/ui.lm2#L7430)

  **Форма вызова [`nk_triangle_from_direction`](../../docs/core_catalog/bindings/ui.lm2#L7430):**

  ```lm2
  ui\nuklear\nk_triangle_from_direction(input_result input_r input_pad_x input_pad_y input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:6831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6831) · [Адаптер LMX: ui.lm2:7419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7419)

  Источник: [nuklear.h:4048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4048) · [Адаптер LMX: ui.lm2:7419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7419) · [nuklear.h:4048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4048) · [Адаптер LMX: ui.lm2:7419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7419)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e9b574c66e59db49).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4048 (nuklear: nk_triangle_from_direction)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4048) · [Адаптер LMX: ui.lm2:7419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7419)

### Списки команд и выходные буферы

Команды собираются в буфер, который затем читает renderer.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`), `arg1` (`canvas`), `arg3` (`canvas`), `arg3` (`ctx`), `arg1` (`list`), `arg1` (`b`) | Контекст, список рисования или буфер команд для подготовки, перечисления и добавления команд. |
| `arg2` (`buffer`), `arg1` (`cmd`) | Buffer содержит готовые draw commands; begin/end задают границы обхода, next читает текущую cmd и возвращает следующую. |
| `arg2` (`config`), `cmds`, `vertices`, `elements`, `line_aa`, `shape_aa` | Setup получает конфигурацию и заранее созданные выходные буферы команд, вершин и индексов; line_aa/shape_aa задаёт сглаживание линий/фигур. |
| `userdata`, `arg3` (`cb`), `usr` | Push_userdata сохраняет handle в командах списка. Push_custom добавляет обработчик cb, который при отрисовке получает usr. |
| `id`, `rect`, `colorid`, `opt`, `color`, `arg2` (`r`), `rounding` | ID выбирает элемент или значок, rect/r — его область. Colorid выбирает цвет стиля Microui, color задаёт цвет напрямую; opt — параметры, rounding у rule — скругление концов. |

- [`ui\mu_draw_control_frame`](../../docs/core_catalog/bindings/ui.lm2#L402)

  **Форма вызова [`mu_draw_control_frame`](../../docs/core_catalog/bindings/ui.lm2#L402):**

  ```lm2
  ui\microui\mu_draw_control_frame(input_ctx input_id input_rect input_colorid input_opt)
  ```

  **Реализация C:** [microui.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-643)

  Источник: [microui.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-263) · [Адаптер LMX: ui.lm2:391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-391) · [microui.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-263) · [Адаптер LMX: ui.lm2:391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-391)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_9c527178352816c4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:263 (microui: mu_draw_control_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-263) · [Адаптер LMX: ui.lm2:391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-391)

- [`ui\mu_draw_icon`](../../docs/core_catalog/bindings/ui.lm2#L341)

  **Форма вызова [`mu_draw_icon`](../../docs/core_catalog/bindings/ui.lm2#L341):**

  ```lm2
  ui\microui\mu_draw_icon(input_ctx input_id input_rect input_color)
  ```

  **Реализация C:** [microui.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-507)

  Источник: [microui.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-253) · [Адаптер LMX: ui.lm2:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-331) · [microui.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-253) · [Адаптер LMX: ui.lm2:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-331)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_c87d5671af99e7ed).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:253 (microui: mu_draw_icon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-253) · [Адаптер LMX: ui.lm2:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-331)

- [`ui\nk__draw_begin`](../../docs/core_catalog/bindings/ui.lm2#L1694)

  Возвращает iterator command buffer рисования vertex для перебора command buffer рисования vertex.

  **Результат:** pointer команды рисования vertex, указывающий на первую команду внутри command buffer рисования vertex

  **Форма вызова [`nk__draw_begin`](../../docs/core_catalog/bindings/ui.lm2#L1694):**

  ```lm2
  ui\nuklear\nk__draw_begin(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  const struct nk_draw_command* nk__draw_begin(const struct nk_context*, const struct nk_buffer*);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:11173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-11173) · [Адаптер LMX: ui.lm2:1683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1683)

  Источник: [nuklear.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1301) · [Адаптер LMX: ui.lm2:1683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1683) · [nuklear.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1314) · [Адаптер LMX: ui.lm2:1683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1683)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0a5c906e0133d699).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1314 (nuklear: nk__draw_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1314) · [Адаптер LMX: ui.lm2:1683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1683)

- [`ui\nk__draw_end`](../../docs/core_catalog/bindings/ui.lm2#L1707)

  # # nk__draw_end

  **Результат:** команда рисования vertex в конце command buffer рисования vertex

  ```c
  const struct nk_draw_command* nk__draw_end(const struct nk_context *ctx, const struct nk_buffer *buf);
  ```

  parameter | Описание
  ------------|----------------------------------------------------------- pointer команды отрисовки vertex, указывающий на конец последней команды отрисовки vertex внутри command buffer отрисовки vertex

  **Форма вызова [`nk__draw_end`](../../docs/core_catalog/bindings/ui.lm2#L1707):**

  ```lm2
  ui\nuklear\nk__draw_end(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:11179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-11179) · [Адаптер LMX: ui.lm2:1683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1683)

  Источник: [nuklear.h:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1316) · [Адаптер LMX: ui.lm2:1683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1683) · [nuklear.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1333) · [Адаптер LMX: ui.lm2:1683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1683)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_090abb47290cb244).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1333 (nuklear: nk__draw_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1333) · [Адаптер LMX: ui.lm2:1683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1683)

- [`ui\nk__draw_list_begin`](../../docs/core_catalog/bindings/ui.lm2#L1879)

  рисунок

  **Форма вызова [`nk__draw_list_begin`](../../docs/core_catalog/bindings/ui.lm2#L1879):**

  ```lm2
  ui\nuklear\nk__draw_list_begin(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:9903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9903) · [Адаптер LMX: ui.lm2:1869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1869)

  Источник: [nuklear.h:5094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5094) · [Адаптер LMX: ui.lm2:1869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1869) · [nuklear.h:5096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5096) · [Адаптер LMX: ui.lm2:1869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1869)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c66e3e7d0f41a2f9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5096 (nuklear: nk__draw_list_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5096) · [Адаптер LMX: ui.lm2:1869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1869)

- [`ui\nk__draw_list_end`](../../docs/core_catalog/bindings/ui.lm2#L1887)

  **Форма вызова [`nk__draw_list_end`](../../docs/core_catalog/bindings/ui.lm2#L1887):**

  ```lm2
  ui\nuklear\nk__draw_list_end(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:9919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9919) · [Адаптер LMX: ui.lm2:1869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1869)

  Источник: [nuklear.h:5098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5098) · [Адаптер LMX: ui.lm2:1869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1869) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:1869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1869)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fe1690feace5f35e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5098 (nuklear: nk__draw_list_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5098) · [Адаптер LMX: ui.lm2:1869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1869)

- [`ui\nk__draw_list_next`](../../docs/core_catalog/bindings/ui.lm2#L1864)

  **Форма вызова [`nk__draw_list_next`](../../docs/core_catalog/bindings/ui.lm2#L1864):**

  ```lm2
  ui\nuklear\nk__draw_list_next(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:9939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9939) · [Адаптер LMX: ui.lm2:1852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1852)

  Источник: [nuklear.h:5097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5097) · [Адаптер LMX: ui.lm2:1852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1852) · [nuklear.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5056) · [Адаптер LMX: ui.lm2:1852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1852)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a4f45640f3264e72).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5097 (nuklear: nk__draw_list_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5097) · [Адаптер LMX: ui.lm2:1852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1852)

- [`ui\nk__draw_next`](../../docs/core_catalog/bindings/ui.lm2#L1847)

  # # nk__draw_next Увеличивает iterator buffer команды рисования vertex.

  **Результат:** pointer команды рисования vertex, указывающий на конец последней команды рисования vertex внутри command buffer рисования vertex

  **Форма вызова [`nk__draw_next`](../../docs/core_catalog/bindings/ui.lm2#L1847):**

  ```lm2
  ui\nuklear\nk__draw_next(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  const struct nk_draw_command* nk__draw_next(const struct nk_draw_command*, const struct nk_buffer*, const struct nk_context*);
  ```

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:11184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-11184) · [Адаптер LMX: ui.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1832)

  Источник: [nuklear.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1335) · [Адаптер LMX: ui.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1832) · [nuklear.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1352) · [Адаптер LMX: ui.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1832)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3dd132601429835f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1352 (nuklear: nk__draw_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1352) · [Адаптер LMX: ui.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1832)

- [`ui\nk_draw_list_init`](../../docs/core_catalog/bindings/ui.lm2#L8186)

  нарисовать список

  **Форма вызова [`nk_draw_list_init`](../../docs/core_catalog/bindings/ui.lm2#L8186):**

  ```lm2
  ui\nuklear\nk_draw_list_init(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:9862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9862) · [Адаптер LMX: ui.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8180)

  Источник: [nuklear.h:5090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5090) · [Адаптер LMX: ui.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8180) · [nuklear.h:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5091) · [Адаптер LMX: ui.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8180)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e7e11cfb4d43f71f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5091 (nuklear: nk_draw_list_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5091) · [Адаптер LMX: ui.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8180)

- [`ui\nk_draw_list_push_userdata`](../../docs/core_catalog/bindings/ui.lm2#L6510)

  **Форма вызова [`nk_draw_list_push_userdata`](../../docs/core_catalog/bindings/ui.lm2#L6510):**

  ```lm2
  ui\nuklear\nk_draw_list_push_userdata(input_arg1 input_userdata)
  ```

  **Реализация в заголовке:** [nuklear.h:10064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10064) · [Адаптер LMX: ui.lm2:6503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6503)

  Источник: [nuklear.h:5129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5129) · [Адаптер LMX: ui.lm2:6503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6503) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6503)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a8bcc23b4616dfcf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5129 (nuklear: nk_draw_list_push_userdata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5129) · [Адаптер LMX: ui.lm2:6503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6503)

- [`ui\nk_draw_list_setup`](../../docs/core_catalog/bindings/ui.lm2#L6533)

  **Форма вызова [`nk_draw_list_setup`](../../docs/core_catalog/bindings/ui.lm2#L6533):**

  ```lm2
  ui\nuklear\nk_draw_list_setup(input_arg1 input_arg2 input_cmds input_vertices input_elements input_line_aa input_shape_aa)
  ```

  **Реализация в заголовке:** [nuklear.h:9875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9875) · [Адаптер LMX: ui.lm2:6515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6515)

  Источник: [nuklear.h:5092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5092) · [Адаптер LMX: ui.lm2:6515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6515) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6515)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_54b9e1f98a7038cd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5092 (nuklear: nk_draw_list_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5092) · [Адаптер LMX: ui.lm2:6515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6515)

- [`ui\nk_push_custom`](../../docs/core_catalog/bindings/ui.lm2#L2713)

  **Форма вызова [`nk_push_custom`](../../docs/core_catalog/bindings/ui.lm2#L2713):**

  ```lm2
  ui\nuklear\nk_push_custom(input_arg1 input_arg2 input_arg3 input_usr)
  ```

  **Реализация в заголовке:** [nuklear.h:9788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9788) · [Адаптер LMX: ui.lm2:2702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2702)

  Источник: [nuklear.h:4919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4919) · [Адаптер LMX: ui.lm2:2702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2702) · [nuklear.h:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4888) · [Адаптер LMX: ui.lm2:2702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2702)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0c98889bf49eb63f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4919 (nuklear: nk_push_custom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4919) · [Адаптер LMX: ui.lm2:2702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2702)

- [`ui\nk_rule_horizontal`](../../docs/core_catalog/bindings/ui.lm2#L6161)

  # # nk_window_show_if Линия для визуального разделения. Рисует линию, толщина которой определяется текущей высотой строки. ```c void nk_rule_horizontal(struct nk_context *ctx, struct nk_color color, nk_bool rounding) ```

  **Фрагмент исходного примера:**

  ```c
      if (nk_tree_push(ctx, NK_TREE_NODE, "Horizontal Rule", NK_MINIMIZED))
      {
          nk_layout_row_dynamic(ctx, 12, 1);
          nk_label(ctx, "Use this to subdivide spaces visually", NK_TEXT_LEFT);
          nk_layout_row_dynamic(ctx, 4, 1);
          nk_rule_horizontal(ctx, nk_white, nk_true);
          nk_layout_row_dynamic(ctx, 75, 1);
          nk_label_wrap(ctx, "Best used in 'Card'-like layouts, with a bigger title font on top. Takes on the size of the previous layout definition. Rounding optional.");
          nk_tree_pop(ctx);
      }

      nk_tree_pop(ctx);
  }
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_rule_horizontal`](../../docs/core_catalog/bindings/ui.lm2#L6161):**

  ```lm2
  ui\nuklear\nk_rule_horizontal(input_ctx input_color input_rounding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ----------------|-------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21450) · [Адаптер LMX: ui.lm2:6151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6151)

  Источник: [nuklear.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2151) · [Адаптер LMX: ui.lm2:6151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6151) · [nuklear.h:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2164) · [Адаптер LMX: ui.lm2:6151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6151)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b304b3cdf65b998a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2164 (nuklear: nk_rule_horizontal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2164) · [Адаптер LMX: ui.lm2:6151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6151)

- [`ui\nk_window_get_canvas`](../../docs/core_catalog/bindings/ui.lm2#L7702)

  # # nk_window_get_canvas

  **Результат:** command buffer рисования. Может использоваться для рисования пользовательских виджетов: pointer на внутреннюю структуру окна `nk_command_buffer`, используемую в качестве холста для рисования. Можно использовать для создания индивидуального рисунка.

  **Фрагмент исходного примера:**

  ```c
      {
          struct nk_rect total_space;
          total_space = nk_window_get_content_region(ctx);
          nk_layout_row_dynamic(ctx, total_space.h, 1);
          nk_widget(&total_space, ctx);
          canvas->painter = nk_window_get_canvas(ctx);
      }

      return nk_true;
  }

  static void
  canvas_end(struct nk_context *ctx, struct nk_canvas *canvas)
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_window_get_canvas`](../../docs/core_catalog/bindings/ui.lm2#L7702):**

  ```lm2
  ui\nuklear\nk_window_get_canvas(input_ctx)
  ```

  <a id="worked-capi_11c04f70d2b9ff7c"></a>
  **Пример на LMX · `nk_window_get_canvas`**

  Сохраним адрес, возвращённый `nk_window_get_canvas`, и проверим его перед обращением к данным.

  ```lm2
  address :@ui\nuklear\struct_nk_command_buffer ui\nuklear\nk_window_get_canvas(ctx)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: вызывайте эту function только между вызовами `nk_begin_xxx` и `nk_end`.
  предупреждение: не храните возвращенный pointer command buffer вокруг него, он действителен только до тех пор, пока `nk_end`

  ```c
  struct nk_command_buffer* nk_window_get_canvas(struct nk_context *ctx);
  ```

  Parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21168) · [Адаптер LMX: ui.lm2:7694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7694)

  Источник: [nuklear.h:1816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1816) · [Адаптер LMX: ui.lm2:7694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7694) · [nuklear.h:1833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1833) · [Адаптер LMX: ui.lm2:7694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7694)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_11c04f70d2b9ff7c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1833 (nuklear: nk_window_get_canvas)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1833) · [Адаптер LMX: ui.lm2:7694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7694)

### Подписи и вывод текста

Текст передаётся вместе с областью вывода и выбранным оформлением.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`), `arg1` (`list`), `arg1` (`b`) | Контекст или буфер, принимающий текстовую команду. |
| `str`, `len`, `arg3` (`text`), `arg4` (`len`), `text`, `text` (`string`), `len` (`length`), `title` | Входной текст и его длина в байтах; label-формы завершаются NUL. |
| `rect`, `pos`, `arg3` (`rect`), `arg2` (`r`) | Область размещения текста либо положение его начала. |
| `font`, `arg2` (`font`), `font_height`, `arg5` (`font`) | Описание шрифта и высота текста в пикселях для draw_list_add_text. |
| `colorid`, `opt`, `color`, `arg7` (`fg`), `arg6` (`bg`) | Цвет текста и фона; colorid выбирает цвет стиля Microui, opt — параметры размещения control_text. |
| `arg2` (`symbol`), `alignment` (`align`), `align`, `arg5` (`underline`) | Встроенный символ, выравнивание подписи и вид подчёркивания ссылки. |

- [`ui\mu_draw_control_text`](../../docs/core_catalog/bindings/ui.lm2#L178)

  **Форма вызова [`mu_draw_control_text`](../../docs/core_catalog/bindings/ui.lm2#L178):**

  ```lm2
  ui\microui\mu_draw_control_text(input_ctx input_str input_rect input_colorid input_opt)
  ```

  **Реализация C:** [microui.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-652)

  Источник: [microui.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-264) · [Адаптер LMX: ui.lm2:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-167) · [microui.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-264) · [Адаптер LMX: ui.lm2:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-167)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_c5d789809e7c95ec).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:264 (microui: mu_draw_control_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-264) · [Адаптер LMX: ui.lm2:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-167)

- [`ui\mu_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L360)

  **Форма вызова [`mu_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L360):**

  ```lm2
  ui\microui\mu_draw_text(input_ctx input_font input_str input_len input_pos input_color)
  ```

  **Реализация C:** [microui.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-485)

  Источник: [microui.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-252) · [Адаптер LMX: ui.lm2:346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-346) · [microui.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-252) · [Адаптер LMX: ui.lm2:346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-346)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_0f5f7940de6338f7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:252 (microui: mu_draw_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-252) · [Адаптер LMX: ui.lm2:346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-346)

- [`ui\nk_contextual_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4814)

  **Форма вызова [`nk_contextual_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4814):**

  ```lm2
  ui\nuklear\nk_contextual_item_symbol_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:21898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21898) · [Адаптер LMX: ui.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4793)

  Источник: [nuklear.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3830) · [Адаптер LMX: ui.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4793) · [nuklear.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3830) · [Адаптер LMX: ui.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4793)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d8b71a3df39fb06c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3830 (nuklear: nk_contextual_item_symbol_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3830) · [Адаптер LMX: ui.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4793)

- [`ui\nk_contextual_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4736)

  **Форма вызова [`nk_contextual_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4736):**

  ```lm2
  ui\nuklear\nk_contextual_item_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:21868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21868) · [Адаптер LMX: ui.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4702)

  Источник: [nuklear.h:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3831) · [Адаптер LMX: ui.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4702) · [nuklear.h:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3831) · [Адаптер LMX: ui.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4702)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_41b6475d87ad1fc8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3831 (nuklear: nk_contextual_item_symbol_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3831) · [Адаптер LMX: ui.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4702)

- [`ui\nk_draw_list_add_text`](../../docs/core_catalog/bindings/ui.lm2#L6556)

  **Форма вызова [`nk_draw_list_add_text`](../../docs/core_catalog/bindings/ui.lm2#L6556):**

  ```lm2
  ui\nuklear\nk_draw_list_add_text(input_arg1 input_arg2 input_arg3 input_text input_len input_font_height input_arg7)
  ```

  **Реализация в заголовке:** [nuklear.h:10981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10981) · [Адаптер LMX: ui.lm2:6538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6538)

  Источник: [nuklear.h:5127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5127) · [Адаптер LMX: ui.lm2:6538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6538) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6538)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_aa191de0c8f3aed1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5127 (nuklear: nk_draw_list_add_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5127) · [Адаптер LMX: ui.lm2:6538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6538)

- [`ui\nk_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L2648)

  **Форма вызова [`nk_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L2648):**

  ```lm2
  ui\nuklear\nk_draw_text(input_arg1 input_arg2 input_text input_len input_arg5 input_arg6 input_arg7)
  ```

  **Реализация в заголовке:** [nuklear.h:9811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9811) · [Адаптер LMX: ui.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2631)

  Источник: [nuklear.h:4917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4917) · [Адаптер LMX: ui.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2631) · [nuklear.h:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4888) · [Адаптер LMX: ui.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2631)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5a66c1a1c724fe5b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4917 (nuklear: nk_draw_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4917) · [Адаптер LMX: ui.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2631)

- [`ui\nk_link_text_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L3415)

  **Форма вызова [`nk_link_text_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L3415):**

  ```lm2
  ui\nuklear\nk_link_text_hover_underline(input_arg1 input_title input_len input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24566) · [Адаптер LMX: ui.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3394)

  Источник: [nuklear.h:3394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3394) · [Адаптер LMX: ui.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3394) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3394)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1534efba5304cc11).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3394 (nuklear: nk_link_text_hover_underline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3394) · [Адаптер LMX: ui.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3394)

- [`ui\nk_link_text_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L3424)

  **Форма вызова [`nk_link_text_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L3424):**

  ```lm2
  ui\nuklear\nk_link_text_no_underline(input_arg1 input_title input_len input_align)
  ```

  <a id="worked-capi_7c1a3190459d4c0a"></a>
  **Пример на LMX · `nk_link_text_no_underline`**

  Сохраним ответ `nk_link_text_no_underline` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :ui\nuklear\nk_bool ui\nuklear\nk_link_text_no_underline(inputStructNkContext1 title len align)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [nuklear.h:24578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24578) · [Адаптер LMX: ui.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3394)

  Источник: [nuklear.h:3396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3396) · [Адаптер LMX: ui.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3394) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3394)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7c1a3190459d4c0a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3396 (nuklear: nk_link_text_no_underline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3396) · [Адаптер LMX: ui.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3394)

- [`ui\nk_link_text_underline`](../../docs/core_catalog/bindings/ui.lm2#L3443)

  **Форма вызова [`nk_link_text_underline`](../../docs/core_catalog/bindings/ui.lm2#L3443):**

  ```lm2
  ui\nuklear\nk_link_text_underline(input_arg1 input_title input_len input_align input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:24549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24549) · [Адаптер LMX: ui.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3429)

  Источник: [nuklear.h:3392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3392) · [Адаптер LMX: ui.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3429) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3429)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2ae17296c103b0dc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3392 (nuklear: nk_link_text_underline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3392) · [Адаптер LMX: ui.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3429)

### Видимая область и прокрутка

Ограничение области и смещение прокрутки определяют видимую часть содержимого.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx` | Контекст, содержащий стек прямоугольников отсечения. Get читает вершину, pop снимает её. |
| `rect` | Новый входной прямоугольник для push_clip_rect. |

- [`ui\mu_get_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L619)

  **Форма вызова [`mu_get_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L619):**

  ```lm2
  ui\microui\mu_get_clip_rect(input_ctx)
  ```

  <a id="worked-capi_461d2d4ceb40b242"></a>
  **Пример на LMX · `mu_get_clip_rect`**

  Соберём входные данные для `mu_get_clip_rect` в одном описании метода.

  ```lm2
  ReadMuGetClipRect:
      ctx :@ui\microui\mu_Context
      return: ui\microui\mu_Rect
      run:
          return: ui\microui\mu_get_clip_rect(ctx)
  ```

  При вызове `run` получим значение типа `mu_Rect`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [microui.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-260)

  Источник: [microui.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-229) · [Адаптер LMX: ui.lm2:614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-614)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_461d2d4ceb40b242).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:229 (microui: mu_get_clip_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-229) · [Адаптер LMX: ui.lm2:614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-614)

- [`ui\mu_pop_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L686)

  **Форма вызова [`mu_pop_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L686):**

  ```lm2
  ui\microui\mu_pop_clip_rect(input_ctx)
  ```

  **Реализация C:** [microui.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-255)

  Источник: [microui.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-228) · [Адаптер LMX: ui.lm2:637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-637)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_e40bc8f105fa114f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:228 (microui: mu_pop_clip_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-228) · [Адаптер LMX: ui.lm2:637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-637)

- [`ui\mu_push_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L435)

  **Форма вызова [`mu_push_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L435):**

  ```lm2
  ui\microui\mu_push_clip_rect(input_ctx input_rect)
  ```

  **Реализация C:** [microui.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-249)

  Источник: [microui.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-227) · [Адаптер LMX: ui.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-429) · [microui.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-227) · [Адаптер LMX: ui.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-429)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_df4e3077e5acb394).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:227 (microui: mu_push_clip_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-227) · [Адаптер LMX: ui.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-429)

### Элементы с изображением или символом

Эти варианты передают изображение или символ вместе с данными обычного элемента.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`), `ctx` | Контекст элемента с изображением или символом. |
| `img`, `arg2` (`symbol`), `symbol`, `arg3` (`symbol`), `arg3` (`img`), `arg4` (`img`), `arg3` (`type`), `arg4` (`symbol`), `arg2` (`img`), `arg2` (`sym`), `arg5` (`img`), `arg3` (`sym`), `arg4` (`sym`), `arg5` (`sym`), `arg2` (`type`) | Img задаёт изображение, symbol/sym — встроенный символ. Type в tree-формах выбирает вид дерева; в combo_begin_symbol_label — символ. |
| `arg3` (`label`), `arg4` (`label`), `arg3` (`text`), `arg4` (`len`), `arg4` (`text`), `arg5` (`len`), `title`, `selected`, `arg3` (`len`), `arg2` (`id`), `arg2` (`title`), `len`, `arg3` (`str`), `arg3` (`title`), `arg4` (`title_len`) | Подпись или строковый ID меню. Text-формы получают длину подписи в байтах; selected у combo_begin — текст выбранного пункта. |
| `text_alignment` (`align`), `arg2` (`style`), `text_alignment`, `alignment` (`align`), `style`, `align`, `size`, `alignment` | Выравнивание, описание стиля и размер раскрываемого меню/списка. |
| `value` | Select принимает выделение значением и возвращает новое; selectable читает и обновляет его через указатель. |
| `arg1` (`i`), `arg2` (`id`), `arg3` (`b`) | Input_has_mouse_click_in_button_rect читает ввод i и проверяет кнопку id внутри прямоугольника b. |
| `title`, `initial_state`, `selected`, `state` | Tree получает заголовок и начальное раскрытие. State/selected, если переданы указателями, читаются и обновляются элементом. |
| `hash`, `len`, `seed` | Tree вычисляет ID по len входным байтам hash и seed. |

- [`ui\nk_button_image`](../../docs/core_catalog/bindings/ui.lm2#L6233)

  **Форма вызова [`nk_button_image`](../../docs/core_catalog/bindings/ui.lm2#L6233):**

  ```lm2
  ui\nuklear\nk_button_image(input_arg1 input_img)
  ```

  <a id="worked-capi_669a3ac3f8f755da"></a>
  **Пример на LMX · `nk_button_image`**

  Сохраним ответ `nk_button_image` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :ui\nuklear\nk_bool ui\nuklear\nk_button_image(inputStructNkContext1 img)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [nuklear.h:25513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25513) · [Адаптер LMX: ui.lm2:6224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6224)

  Источник: [nuklear.h:3409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3409) · [Адаптер LMX: ui.lm2:6224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6224) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6224)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_669a3ac3f8f755da).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3409 (nuklear: nk_button_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3409) · [Адаптер LMX: ui.lm2:6224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6224)

- [`ui\nk_button_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6401)

  **Форма вызова [`nk_button_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6401):**

  ```lm2
  ui\nuklear\nk_button_image_label(input_arg1 input_img input_arg3 input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25600) · [Адаптер LMX: ui.lm2:6388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6388)

  Источник: [nuklear.h:3412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3412) · [Адаптер LMX: ui.lm2:6388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6388) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6388)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d2ca9534610702bb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3412 (nuklear: nk_button_image_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3412) · [Адаптер LMX: ui.lm2:6388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6388)

- [`ui\nk_button_image_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5801)

  **Форма вызова [`nk_button_image_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5801):**

  ```lm2
  ui\nuklear\nk_button_image_label_styled(input_arg1 input_arg2 input_img input_arg4 input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25605) · [Адаптер LMX: ui.lm2:5785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5785)

  Источник: [nuklear.h:3420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3420) · [Адаптер LMX: ui.lm2:5785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5785) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5785)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a53d326aed207009).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3420 (nuklear: nk_button_image_label_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3420) · [Адаптер LMX: ui.lm2:5785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5785)

- [`ui\nk_button_image_styled`](../../docs/core_catalog/bindings/ui.lm2#L5841)

  **Форма вызова [`nk_button_image_styled`](../../docs/core_catalog/bindings/ui.lm2#L5841):**

  ```lm2
  ui\nuklear\nk_button_image_styled(input_arg1 input_arg2 input_img)
  ```

  **Реализация в заголовке:** [nuklear.h:25487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25487) · [Адаптер LMX: ui.lm2:5829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5829)

  Источник: [nuklear.h:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3417) · [Адаптер LMX: ui.lm2:5829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5829) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5829)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_dd62c03b54494562).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3417 (nuklear: nk_button_image_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3417) · [Адаптер LMX: ui.lm2:5829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5829)

- [`ui\nk_button_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6302)

  **Форма вызова [`nk_button_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6302):**

  ```lm2
  ui\nuklear\nk_button_image_text(input_arg1 input_img input_arg3 input_arg4 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25595) · [Адаптер LMX: ui.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6287)

  Источник: [nuklear.h:3413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3413) · [Адаптер LMX: ui.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6287) · [nuklear.h:3413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3413) · [Адаптер LMX: ui.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6287)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0a79b53754dffbc6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3413 (nuklear: nk_button_image_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3413) · [Адаптер LMX: ui.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6287)

- [`ui\nk_button_image_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5824)

  **Форма вызова [`nk_button_image_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5824):**

  ```lm2
  ui\nuklear\nk_button_image_text_styled(input_arg1 input_arg2 input_img input_arg4 input_arg5 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25567) · [Адаптер LMX: ui.lm2:5806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5806)

  Источник: [nuklear.h:3421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3421) · [Адаптер LMX: ui.lm2:5806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5806) · [nuklear.h:3421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3421) · [Адаптер LMX: ui.lm2:5806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5806)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f1ee757b274b5182).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3421 (nuklear: nk_button_image_text_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3421) · [Адаптер LMX: ui.lm2:5806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5806)

- [`ui\nk_button_symbol`](../../docs/core_catalog/bindings/ui.lm2#L4697)

  **Фрагмент исходного примера:**

  ```c
      fprintf(stdout, "Repeater is being pressed!\n");
  nk_button_set_behavior(ctx, NK_BUTTON_DEFAULT);
  nk_button_color(ctx, nk_rgb(0,0,255));

  nk_layout_row_static(ctx, 25, 25, 8);
  nk_button_symbol(ctx, NK_SYMBOL_CIRCLE_SOLID);
  nk_button_symbol(ctx, NK_SYMBOL_RECT_SOLID);
  nk_button_symbol(ctx, NK_SYMBOL_CIRCLE_OUTLINE);
  nk_button_symbol(ctx, NK_SYMBOL_RECT_OUTLINE);
  nk_button_symbol(ctx, NK_SYMBOL_TRIANGLE_UP);
  nk_button_symbol(ctx, NK_SYMBOL_TRIANGLE_RIGHT);
  nk_button_symbol(ctx, NK_SYMBOL_TRIANGLE_DOWN);
  nk_button_symbol(ctx, NK_SYMBOL_TRIANGLE_LEFT);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_button_symbol`](../../docs/core_catalog/bindings/ui.lm2#L4697):**

  ```lm2
  ui\nuklear\nk_button_symbol(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:25480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25480) · [Адаптер LMX: ui.lm2:4689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4689)

  Источник: [nuklear.h:3408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3408) · [Адаптер LMX: ui.lm2:4689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4689) · [overview.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-229)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_190b7df37937f621).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3408 (nuklear: nk_button_symbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3408) · [Адаптер LMX: ui.lm2:4689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4689)

- [`ui\nk_button_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4839)

  **Фрагмент исходного примера:**

  ```c
      nk_button_symbol(ctx, NK_SYMBOL_UNDERSCORE);
      nk_button_symbol(ctx, NK_SYMBOL_PLUS);
      nk_button_symbol(ctx, NK_SYMBOL_MINUS);

      nk_layout_row_static(ctx, 30, 100, 2);
      nk_button_symbol_label(ctx, NK_SYMBOL_TRIANGLE_LEFT, "prev", NK_TEXT_RIGHT);
      nk_button_symbol_label(ctx, NK_SYMBOL_TRIANGLE_RIGHT, "next", NK_TEXT_LEFT);

      nk_tree_pop(ctx);
  }

  if (nk_tree_push(ctx, NK_TREE_NODE, "Basic", NK_MINIMIZED))
  {
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_button_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4839):**

  ```lm2
  ui\nuklear\nk_button_symbol_label(input_arg1 input_arg2 input_arg3 input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25555) · [Адаптер LMX: ui.lm2:4827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4827)

  Источник: [nuklear.h:3410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3410) · [Адаптер LMX: ui.lm2:4827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4827) · [overview.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-252)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6116f36634073d55).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3410 (nuklear: nk_button_symbol_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3410) · [Адаптер LMX: ui.lm2:4827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4827)

- [`ui\nk_button_symbol_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5764)

  **Форма вызова [`nk_button_symbol_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5764):**

  ```lm2
  ui\nuklear\nk_button_symbol_label_styled(input_ctx input_style input_symbol input_title input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:25560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25560) · [Адаптер LMX: ui.lm2:5750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5750)

  Источник: [nuklear.h:3419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3419) · [Адаптер LMX: ui.lm2:5750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5750) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5750)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_385de5a965399f1b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3419 (nuklear: nk_button_symbol_label_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3419) · [Адаптер LMX: ui.lm2:5750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5750)

- [`ui\nk_button_symbol_styled`](../../docs/core_catalog/bindings/ui.lm2#L5780)

  **Форма вызова [`nk_button_symbol_styled`](../../docs/core_catalog/bindings/ui.lm2#L5780):**

  ```lm2
  ui\nuklear\nk_button_symbol_styled(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:25455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25455) · [Адаптер LMX: ui.lm2:5769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5769)

  Источник: [nuklear.h:3416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3416) · [Адаптер LMX: ui.lm2:5769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5769) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5769)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e27ea3ac1b836cde).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3416 (nuklear: nk_button_symbol_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3416) · [Адаптер LMX: ui.lm2:5769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5769)

- [`ui\nk_button_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4716)

  **Форма вызова [`nk_button_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4716):**

  ```lm2
  ui\nuklear\nk_button_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25548) · [Адаптер LMX: ui.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4702)

  Источник: [nuklear.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3411) · [Адаптер LMX: ui.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4702) · [nuklear.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3411) · [Адаптер LMX: ui.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4702)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f84ab1d01417d6ac).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3411 (nuklear: nk_button_symbol_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3411) · [Адаптер LMX: ui.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4702)

- [`ui\nk_button_symbol_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5745)

  **Форма вызова [`nk_button_symbol_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5745):**

  ```lm2
  ui\nuklear\nk_button_symbol_text_styled(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25520) · [Адаптер LMX: ui.lm2:5728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5728)

  Источник: [nuklear.h:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3418) · [Адаптер LMX: ui.lm2:5728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5728) · [nuklear.h:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3418) · [Адаптер LMX: ui.lm2:5728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5728)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ac6fe29bf7bb8123).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3418 (nuklear: nk_button_symbol_text_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3418) · [Адаптер LMX: ui.lm2:5728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5728)

- [`ui\nk_combo_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L6472)

  **Форма вызова [`nk_combo_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L6472):**

  ```lm2
  ui\nuklear\nk_combo_begin_image(input_arg1 input_img input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:30786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30786) · [Адаптер LMX: ui.lm2:6461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6461)

  Источник: [nuklear.h:3809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3809) · [Адаптер LMX: ui.lm2:6461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6461) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6461)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ea7cea38a829a87b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3809 (nuklear: nk_combo_begin_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3809) · [Адаптер LMX: ui.lm2:6461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6461)

- [`ui\nk_combo_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L4246)

  **Форма вызова [`nk_combo_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L4246):**

  ```lm2
  ui\nuklear\nk_combo_begin_image_label(input_arg1 input_selected input_arg3 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:30992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30992) · [Адаптер LMX: ui.lm2:4233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4233)

  Источник: [nuklear.h:3810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3810) · [Адаптер LMX: ui.lm2:4233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4233) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4233)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d80b5d5560be332c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3810 (nuklear: nk_combo_begin_image_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3810) · [Адаптер LMX: ui.lm2:4233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4233)

- [`ui\nk_combo_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3736)

  **Форма вызова [`nk_combo_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3736):**

  ```lm2
  ui\nuklear\nk_combo_begin_image_text(input_arg1 input_selected input_arg3 input_arg4 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:30877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30877) · [Адаптер LMX: ui.lm2:3721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3721)

  Источник: [nuklear.h:3811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3811) · [Адаптер LMX: ui.lm2:3721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3721) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3721)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0b24cd258c5fb79a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3811 (nuklear: nk_combo_begin_image_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3811) · [Адаптер LMX: ui.lm2:3721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3721)

- [`ui\nk_combo_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L4892)

  **Форма вызова [`nk_combo_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L4892):**

  ```lm2
  ui\nuklear\nk_combo_begin_symbol(input_arg1 input_arg2 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:30583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30583) · [Адаптер LMX: ui.lm2:4882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4882)

  Источник: [nuklear.h:3806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3806) · [Адаптер LMX: ui.lm2:4882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4882) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4882)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fb415f2398271656).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3806 (nuklear: nk_combo_begin_symbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3806) · [Адаптер LMX: ui.lm2:4882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4882)

- [`ui\nk_combo_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L3067)

  **Форма вызова [`nk_combo_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L3067):**

  ```lm2
  ui\nuklear\nk_combo_begin_symbol_label(input_arg1 input_selected input_arg3 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:30986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30986) · [Адаптер LMX: ui.lm2:3055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3055)

  Источник: [nuklear.h:3807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3807) · [Адаптер LMX: ui.lm2:3055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3055) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3055)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_674e8a21940c1e43).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3807 (nuklear: nk_combo_begin_symbol_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3807) · [Адаптер LMX: ui.lm2:3055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3055)

- [`ui\nk_combo_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L3208)

  **Форма вызова [`nk_combo_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L3208):**

  ```lm2
  ui\nuklear\nk_combo_begin_symbol_text(input_arg1 input_selected input_arg3 input_arg4 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:30679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30679) · [Адаптер LMX: ui.lm2:3194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3194)

  Источник: [nuklear.h:3808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3808) · [Адаптер LMX: ui.lm2:3194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3194) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3194)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_33852513f11ea04c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3808 (nuklear: nk_combo_begin_symbol_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3808) · [Адаптер LMX: ui.lm2:3194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3194)

- [`ui\nk_combo_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6364)

  **Форма вызова [`nk_combo_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6364):**

  ```lm2
  ui\nuklear\nk_combo_item_image_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:31014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31014) · [Адаптер LMX: ui.lm2:6351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6351)

  Источник: [nuklear.h:3814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3814) · [Адаптер LMX: ui.lm2:6351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6351) · [nuklear.h:3814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3814) · [Адаптер LMX: ui.lm2:6351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6351)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_696855704329b567).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3814 (nuklear: nk_combo_item_image_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3814) · [Адаптер LMX: ui.lm2:6351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6351)

- [`ui\nk_combo_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6253)

  **Форма вызова [`nk_combo_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6253):**

  ```lm2
  ui\nuklear\nk_combo_item_image_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:31008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31008) · [Адаптер LMX: ui.lm2:6238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6238)

  Источник: [nuklear.h:3815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3815) · [Адаптер LMX: ui.lm2:6238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6238) · [nuklear.h:3815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3815) · [Адаптер LMX: ui.lm2:6238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6238)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ff7e9f3842714c00).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3815 (nuklear: nk_combo_item_image_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3815) · [Адаптер LMX: ui.lm2:6238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6238)

- [`ui\nk_combo_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4805)

  **Форма вызова [`nk_combo_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4805):**

  ```lm2
  ui\nuklear\nk_combo_item_symbol_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:31026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31026) · [Адаптер LMX: ui.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4793)

  Источник: [nuklear.h:3816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3816) · [Адаптер LMX: ui.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4793) · [nuklear.h:3816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3816) · [Адаптер LMX: ui.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4793)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ec0b7c1c7e97e77e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3816 (nuklear: nk_combo_item_symbol_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3816) · [Адаптер LMX: ui.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4793)

- [`ui\nk_combo_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4726)

  **Форма вызова [`nk_combo_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4726):**

  ```lm2
  ui\nuklear\nk_combo_item_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:31020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31020) · [Адаптер LMX: ui.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4702)

  Источник: [nuklear.h:3817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3817) · [Адаптер LMX: ui.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4702) · [nuklear.h:3817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3817) · [Адаптер LMX: ui.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4702)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_12e67b14eceeb38b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3817 (nuklear: nk_combo_item_symbol_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3817) · [Адаптер LMX: ui.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4702)

- [`ui\nk_input_has_mouse_click_in_button_rect`](../../docs/core_catalog/bindings/ui.lm2#L1949)

  **Форма вызова [`nk_input_has_mouse_click_in_button_rect`](../../docs/core_catalog/bindings/ui.lm2#L1949):**

  ```lm2
  ui\nuklear\nk_input_has_mouse_click_in_button_rect(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:18442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18442) · [Адаптер LMX: ui.lm2:1939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1939)

  Источник: [nuklear.h:4962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4962) · [Адаптер LMX: ui.lm2:1939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1939) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4955) · [Адаптер LMX: ui.lm2:1939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1939)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d5df41636853b6eb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4962 (nuklear: nk_input_has_mouse_click_in_button_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4962) · [Адаптер LMX: ui.lm2:1939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1939)

- [`ui\nk_menu_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L4229)

  **Форма вызова [`nk_menu_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L4229):**

  ```lm2
  ui\nuklear\nk_menu_begin_image(input_arg1 input_arg2 input_arg3 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:22093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22093) · [Адаптер LMX: ui.lm2:4216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4216)

  Источник: [nuklear.h:3862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3862) · [Адаптер LMX: ui.lm2:4216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4216) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4216)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_28eecd3368adbfe7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3862 (nuklear: nk_menu_begin_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3862) · [Адаптер LMX: ui.lm2:4216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4216)

- [`ui\nk_menu_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L4031)

  **Форма вызова [`nk_menu_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L4031):**

  ```lm2
  ui\nuklear\nk_menu_begin_image_label(input_arg1 input_arg2 input_align input_arg4 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:22169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22169) · [Адаптер LMX: ui.lm2:4016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4016)

  Источник: [nuklear.h:3864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3864) · [Адаптер LMX: ui.lm2:4016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4016) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4016)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_87e2c9e27229c15e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3864 (nuklear: nk_menu_begin_image_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3864) · [Адаптер LMX: ui.lm2:4016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4016)

- [`ui\nk_menu_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3560)

  **Форма вызова [`nk_menu_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3560):**

  ```lm2
  ui\nuklear\nk_menu_begin_image_text(input_arg1 input_arg2 input_arg3 input_align input_arg5 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:22143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22143) · [Адаптер LMX: ui.lm2:3543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3543)

  Источник: [nuklear.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3863) · [Адаптер LMX: ui.lm2:3543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3543) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3543)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_939c584234419add).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3863 (nuklear: nk_menu_begin_image_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3863) · [Адаптер LMX: ui.lm2:3543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3543)

- [`ui\nk_menu_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L3051)

  **Форма вызова [`nk_menu_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L3051):**

  ```lm2
  ui\nuklear\nk_menu_begin_symbol(input_arg1 input_arg2 input_arg3 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:22118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22118) · [Адаптер LMX: ui.lm2:3039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3039)

  Источник: [nuklear.h:3865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3865) · [Адаптер LMX: ui.lm2:3039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3039) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3039)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1cd4507be05780e6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3865 (nuklear: nk_menu_begin_symbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3865) · [Адаптер LMX: ui.lm2:3039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3039)

- [`ui\nk_menu_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L3945)

  **Форма вызова [`nk_menu_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L3945):**

  ```lm2
  ui\nuklear\nk_menu_begin_symbol_label(input_arg1 input_arg2 input_align input_arg4 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:22201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22201) · [Адаптер LMX: ui.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3931)

  Источник: [nuklear.h:3867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3867) · [Адаптер LMX: ui.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3931) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3931)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_366f9f7bcf3ae631).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3867 (nuklear: nk_menu_begin_symbol_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3867) · [Адаптер LMX: ui.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3931)

- [`ui\nk_menu_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L3464)

  **Форма вызова [`nk_menu_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L3464):**

  ```lm2
  ui\nuklear\nk_menu_begin_symbol_text(input_arg1 input_arg2 input_arg3 input_align input_arg5 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:22175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22175) · [Адаптер LMX: ui.lm2:3448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3448)

  Источник: [nuklear.h:3866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3866) · [Адаптер LMX: ui.lm2:3448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3448) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3448)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4d675b963e750088).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3866 (nuklear: nk_menu_begin_symbol_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3866) · [Адаптер LMX: ui.lm2:3448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3448)

- [`ui\nk_menu_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6384)

  **Форма вызова [`nk_menu_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6384):**

  ```lm2
  ui\nuklear\nk_menu_item_image_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:22217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22217) · [Адаптер LMX: ui.lm2:6351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6351)

  Источник: [nuklear.h:3870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3870) · [Адаптер LMX: ui.lm2:6351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6351) · [nuklear.h:3870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3870) · [Адаптер LMX: ui.lm2:6351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6351)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f96446b2f3315ba3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3870 (nuklear: nk_menu_item_image_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3870) · [Адаптер LMX: ui.lm2:6351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6351)

- [`ui\nk_menu_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6283)

  **Форма вызова [`nk_menu_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6283):**

  ```lm2
  ui\nuklear\nk_menu_item_image_text(input_arg1 input_arg2 input_arg3 input_len input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:22223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22223) · [Адаптер LMX: ui.lm2:6257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6257)

  Источник: [nuklear.h:3871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3871) · [Адаптер LMX: ui.lm2:6257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6257) · [nuklear.h:3871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3871) · [Адаптер LMX: ui.lm2:6257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6257)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_44dc2e0f494c05e5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3871 (nuklear: nk_menu_item_image_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3871) · [Адаптер LMX: ui.lm2:6257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6257)

- [`ui\nk_menu_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4823)

  **Форма вызова [`nk_menu_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4823):**

  ```lm2
  ui\nuklear\nk_menu_item_symbol_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:22233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22233) · [Адаптер LMX: ui.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4793)

  Источник: [nuklear.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3873) · [Адаптер LMX: ui.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4793) · [nuklear.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3873) · [Адаптер LMX: ui.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4793)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9d077bcb64a9a864).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3873 (nuklear: nk_menu_item_symbol_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3873) · [Адаптер LMX: ui.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4793)

- [`ui\nk_menu_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4746)

  **Форма вызова [`nk_menu_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4746):**

  ```lm2
  ui\nuklear\nk_menu_item_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:22228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22228) · [Адаптер LMX: ui.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4702)

  Источник: [nuklear.h:3872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3872) · [Адаптер LMX: ui.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4702) · [nuklear.h:3872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3872) · [Адаптер LMX: ui.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4702)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3307bd533382ecbf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3872 (nuklear: nk_menu_item_symbol_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3872) · [Адаптер LMX: ui.lm2:4702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4702)

- [`ui\nk_select_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6421)

  **Форма вызова [`nk_select_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6421):**

  ```lm2
  ui\nuklear\nk_select_image_label(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26362) · [Адаптер LMX: ui.lm2:6406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6406)

  Источник: [nuklear.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3468) · [Адаптер LMX: ui.lm2:6406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6406) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6406)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_bc7cd47094929870).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3468 (nuklear: nk_select_image_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3468) · [Адаптер LMX: ui.lm2:6406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6406)

- [`ui\nk_select_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6324)

  **Форма вызова [`nk_select_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6324):**

  ```lm2
  ui\nuklear\nk_select_image_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26367) · [Адаптер LMX: ui.lm2:6307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6307)

  Источник: [nuklear.h:3469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3469) · [Адаптер LMX: ui.lm2:6307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6307) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6307)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e21860d3cf741265).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3469 (nuklear: nk_select_image_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3469) · [Адаптер LMX: ui.lm2:6307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6307)

- [`ui\nk_select_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4858)

  **Форма вызова [`nk_select_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4858):**

  ```lm2
  ui\nuklear\nk_select_symbol_label(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26379) · [Адаптер LMX: ui.lm2:4844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4844)

  Источник: [nuklear.h:3470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3470) · [Адаптер LMX: ui.lm2:4844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4844) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4844)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8acc460ed6ad5bef).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3470 (nuklear: nk_select_symbol_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3470) · [Адаптер LMX: ui.lm2:4844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4844)

- [`ui\nk_select_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4767)

  **Форма вызова [`nk_select_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4767):**

  ```lm2
  ui\nuklear\nk_select_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26373) · [Адаптер LMX: ui.lm2:4751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4751)

  Источник: [nuklear.h:3471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3471) · [Адаптер LMX: ui.lm2:4751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4751) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4751)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_124fe27d38804293).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3471 (nuklear: nk_select_symbol_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3471) · [Адаптер LMX: ui.lm2:4751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4751)

- [`ui\nk_selectable_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6441)

  **Форма вызова [`nk_selectable_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6441):**

  ```lm2
  ui\nuklear\nk_selectable_image_label(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26353) · [Адаптер LMX: ui.lm2:6426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6426)

  Источник: [nuklear.h:3461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3461) · [Адаптер LMX: ui.lm2:6426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6426) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6426)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_38b4cb85e8ee2d69).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3461 (nuklear: nk_selectable_image_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3461) · [Адаптер LMX: ui.lm2:6426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6426)

- [`ui\nk_selectable_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6346)

  **Форма вызова [`nk_selectable_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6346):**

  ```lm2
  ui\nuklear\nk_selectable_image_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26281) · [Адаптер LMX: ui.lm2:6329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6329)

  Источник: [nuklear.h:3462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3462) · [Адаптер LMX: ui.lm2:6329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6329) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6329)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f01d4142f75808a6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3462 (nuklear: nk_selectable_image_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3462) · [Адаптер LMX: ui.lm2:6329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6329)

- [`ui\nk_selectable_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4877)

  **Фрагмент исходного примера:**

  ```c
              for (i = 0; i < 4; ++i)
                  sel_nodes[i] = node_select;
          }
          nk_layout_row_static(ctx, 18, 100, 1);
          for (j = 0; j < 4; ++j)
              nk_selectable_symbol_label(ctx, NK_SYMBOL_CIRCLE_SOLID, (sel_nodes[j]) ? "Selected": "Unselected", NK_TEXT_RIGHT, &sel_nodes[j]);
          nk_tree_element_pop(ctx);
      }
      nk_layout_row_static(ctx, 18, 100, 1);
      for (i = 1; i < 8; ++i)
          nk_selectable_symbol_label(ctx, NK_SYMBOL_CIRCLE_SOLID, (selected[i]) ? "Selected": "Unselected", NK_TEXT_RIGHT, &selected[i]);
      nk_tree_element_pop(ctx);
  }
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_selectable_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4877):**

  ```lm2
  ui\nuklear\nk_selectable_symbol_label(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26339) · [Адаптер LMX: ui.lm2:4863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4863)

  Источник: [nuklear.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3463) · [Адаптер LMX: ui.lm2:4863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4863) · [overview.c:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-1122)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_72e0edde69be8ebb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3463 (nuklear: nk_selectable_symbol_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3463) · [Адаптер LMX: ui.lm2:4863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4863)

- [`ui\nk_selectable_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4788)

  **Форма вызова [`nk_selectable_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4788):**

  ```lm2
  ui\nuklear\nk_selectable_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26310) · [Адаптер LMX: ui.lm2:4772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4772)

  Источник: [nuklear.h:3464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3464) · [Адаптер LMX: ui.lm2:4772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4772) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4772)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a0a62d2beefa78e7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3464 (nuklear: nk_selectable_symbol_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3464) · [Адаптер LMX: ui.lm2:4772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4772)

- [`ui\nk_tree_element_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5034)

  **Форма вызова [`nk_tree_element_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5034):**

  ```lm2
  ui\nuklear\nk_tree_element_image_push_hashed(input_arg1 input_arg2 input_arg3 input_title input_initial_state input_selected input_hash input_len input_seed)
  ```

  **Реализация в заголовке:** [nuklear.h:23357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23357) · [Адаптер LMX: ui.lm2:5012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5012)

  Источник: [nuklear.h:3285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3285) · [Адаптер LMX: ui.lm2:5012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5012) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5012)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8c873117540aa331).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3285 (nuklear: nk_tree_element_image_push_hashed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3285) · [Адаптер LMX: ui.lm2:5012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5012)

- [`ui\nk_tree_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5064)

  # # nk_tree_image_push_hashed Запуск свертываемого раздела UI с внутренним управлением состоянием с полным контролем над внутренним уникальным ID, используемым для хранения состояния ```c nk_bool nk_tree_image_push_hashed(struct nk_context*, enum nk_tree_type, struct nk_image, const char *title, enum nk_collapse_states initial_state, const char *hash, int len,int seed); ```.

  **Результат:** `true(1)`, если отображается и заполняется виджетами, или `false(0)` в противном случае.

  **Форма вызова [`nk_tree_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5064):**

  ```lm2
  ui\nuklear\nk_tree_image_push_hashed(input_arg1 input_arg2 input_arg3 input_title input_initial_state input_hash input_len input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:23200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23200) · [Адаптер LMX: ui.lm2:5039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5039)

  Источник: [nuklear.h:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3196) · [Адаптер LMX: ui.lm2:5039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5039) · [nuklear.h:3217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3217) · [Адаптер LMX: ui.lm2:5039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5039)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_79dac62e85860ae5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3217 (nuklear: nk_tree_image_push_hashed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3217) · [Адаптер LMX: ui.lm2:5039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5039)

- [`ui\nk_tree_state_image_push`](../../docs/core_catalog/bindings/ui.lm2#L5007)

  # # nk_tree_state_image_push Запустить свертываемый раздел UI с изображением и заголовком метки и внешним управлением состоянием ```c nk_bool nk_tree_state_image_push(struct nk_context*, enum nk_tree_type, struct nk_image, const char *title, enum nk_collapse_states *state); ```

  **Результат:** `true(1)`, если отображается и заполняется виджетами, или `false(0)` в противном случае.

  **Форма вызова [`nk_tree_state_image_push`](../../docs/core_catalog/bindings/ui.lm2#L5007):**

  ```lm2
  ui\nuklear\nk_tree_state_image_push(input_arg1 input_arg2 input_arg3 input_title input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:23168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23168) · [Адаптер LMX: ui.lm2:4988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4988)

  Источник: [nuklear.h:3250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3250) · [Адаптер LMX: ui.lm2:4988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4988) · [nuklear.h:3267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3267) · [Адаптер LMX: ui.lm2:4988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4988)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1b34de6b30d66330).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3267 (nuklear: nk_tree_state_image_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3267) · [Адаптер LMX: ui.lm2:4988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4988)

### Изображения и фрагменты

Изображение связывается с ресурсом renderer; subimage выбирает его прямоугольный фрагмент.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`), `arg1` (`b`), `arg1` (`list`) | Контекст или буфер назначения команды изображения. |
| `arg2` (`img`), `arg3` (`img`), `texture`, `arg3` (`slc`), `img`, `slice` | Входное изображение или описание nine-slice с отдельно масштабируемой центральной частью. |
| `arg2` (`r`), `arg4` (`col`), `rect`, `arg4` (`color`), `arg3` (`col`), `sub_region` (`r`) | Прямоугольник назначения и цвет, которым умножаются компоненты изображения. |
| `arg1` (`handle`), `arg1` (`id`), `arg1` (`ptr`) | Конструктор получает существующий handle, числовой ID либо указатель на ресурс изображения. |
| `w`, `h`, `sub_region` (`rgn`) | Размер полной текстуры в пикселях и выбираемый прямоугольный фрагмент. |
| `l`, `t`, `r`, `b` | Ширина левой, верхней, правой и нижней полос nine-slice в пикселях. |
| `arg3` (`label`), `alignment` (`align`), `arg3` (`text`), `len` | Подпись пункта с изображением, её длина в байтах и выравнивание. |

- [`ui\nk_contextual_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6374)

  **Форма вызова [`nk_contextual_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6374):**

  ```lm2
  ui\nuklear\nk_contextual_item_image_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:21862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21862) · [Адаптер LMX: ui.lm2:6351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6351)

  Источник: [nuklear.h:3828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3828) · [Адаптер LMX: ui.lm2:6351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6351) · [nuklear.h:3828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3828) · [Адаптер LMX: ui.lm2:6351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6351)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d8ad3cca82ac1055).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3828 (nuklear: nk_contextual_item_image_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3828) · [Адаптер LMX: ui.lm2:6351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6351)

- [`ui\nk_contextual_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6272)

  **Форма вызова [`nk_contextual_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6272):**

  ```lm2
  ui\nuklear\nk_contextual_item_image_text(input_arg1 input_arg2 input_arg3 input_len input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:21832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21832) · [Адаптер LMX: ui.lm2:6257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6257)

  Источник: [nuklear.h:3829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3829) · [Адаптер LMX: ui.lm2:6257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6257) · [nuklear.h:3829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3829) · [Адаптер LMX: ui.lm2:6257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6257)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4c0f1d15c5b96306).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3829 (nuklear: nk_contextual_item_image_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3829) · [Адаптер LMX: ui.lm2:6257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6257)

- [`ui\nk_draw_image`](../../docs/core_catalog/bindings/ui.lm2#L2747)

  разное

  **Форма вызова [`nk_draw_image`](../../docs/core_catalog/bindings/ui.lm2#L2747):**

  ```lm2
  ui\nuklear\nk_draw_image(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:9688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9688) · [Адаптер LMX: ui.lm2:2734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2734)

  Источник: [nuklear.h:4914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4914) · [Адаптер LMX: ui.lm2:2734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2734) · [nuklear.h:4915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4915) · [Адаптер LMX: ui.lm2:2734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2734)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b64894638a7f16a5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4915 (nuklear: nk_draw_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4915) · [Адаптер LMX: ui.lm2:2734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2734)

- [`ui\nk_draw_list_add_image`](../../docs/core_catalog/bindings/ui.lm2#L6644)

  разное

  **Форма вызова [`nk_draw_list_add_image`](../../docs/core_catalog/bindings/ui.lm2#L6644):**

  ```lm2
  ui\nuklear\nk_draw_list_add_image(input_arg1 input_texture input_rect input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:10960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10960) · [Адаптер LMX: ui.lm2:6631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6631)

  Источник: [nuklear.h:5125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5125) · [Адаптер LMX: ui.lm2:6631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6631) · [nuklear.h:5126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5126) · [Адаптер LMX: ui.lm2:6631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6631)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_98ced45ee9bfddb6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5126 (nuklear: nk_draw_list_add_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5126) · [Адаптер LMX: ui.lm2:6631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6631)

- [`ui\nk_draw_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L2729)

  **Форма вызова [`nk_draw_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L2729):**

  ```lm2
  ui\nuklear\nk_draw_nine_slice(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:9711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9711) · [Адаптер LMX: ui.lm2:2718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2718)

  Источник: [nuklear.h:4916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4916) · [Адаптер LMX: ui.lm2:2718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2718) · [nuklear.h:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4888) · [Адаптер LMX: ui.lm2:2718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2718)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_205f2a48aebfe093).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4916 (nuklear: nk_draw_nine_slice)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4916) · [Адаптер LMX: ui.lm2:2718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2718)

- [`ui\nk_image`](../../docs/core_catalog/bindings/ui.lm2#L6220)

  **Форма вызова [`nk_image`](../../docs/core_catalog/bindings/ui.lm2#L6220):**

  ```lm2
  ui\nuklear\nk_image(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:24718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24718) · [Адаптер LMX: ui.lm2:6212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6212)

  Источник: [nuklear.h:3364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3364) · [Адаптер LMX: ui.lm2:6212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6212) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6212)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7e2746b8228d7724).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3364 (nuklear: nk_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3364) · [Адаптер LMX: ui.lm2:6212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6212)

- [`ui\nk_image_color`](../../docs/core_catalog/bindings/ui.lm2#L6456)

  **Форма вызова [`nk_image_color`](../../docs/core_catalog/bindings/ui.lm2#L6456):**

  ```lm2
  ui\nuklear\nk_image_color(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24733) · [Адаптер LMX: ui.lm2:6446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6446)

  Источник: [nuklear.h:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3365) · [Адаптер LMX: ui.lm2:6446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6446) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6446)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_27604de57003ef01).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3365 (nuklear: nk_image_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3365) · [Адаптер LMX: ui.lm2:6446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6446)

- [`ui\nk_image_handle`](../../docs/core_catalog/bindings/ui.lm2#L7452)

  **Форма вызова [`nk_image_handle`](../../docs/core_catalog/bindings/ui.lm2#L7452):**

  ```lm2
  ui\nuklear\nk_image_handle(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:24672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24672) · [Адаптер LMX: ui.lm2:7447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7447)

  Источник: [nuklear.h:4023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4023) · [Адаптер LMX: ui.lm2:7447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7447) · [nuklear.h:24672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24672) · [Адаптер LMX: ui.lm2:7447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7447)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_08caa56742bf1d25).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4023 (nuklear: nk_image_handle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4023) · [Адаптер LMX: ui.lm2:7447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7447)

- [`ui\nk_image_id`](../../docs/core_catalog/bindings/ui.lm2#L1191)

  **Форма вызова [`nk_image_id`](../../docs/core_catalog/bindings/ui.lm2#L1191):**

  ```lm2
  ui\nuklear\nk_image_id(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:24699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24699) · [Адаптер LMX: ui.lm2:1186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1186)

  Источник: [nuklear.h:4025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4025) · [Адаптер LMX: ui.lm2:1186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1186) · [nuklear.h:4025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4025) · [Адаптер LMX: ui.lm2:1186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3271304776b223c3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4025 (nuklear: nk_image_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4025) · [Адаптер LMX: ui.lm2:1186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1186)

- [`ui\nk_image_is_subimage`](../../docs/core_catalog/bindings/ui.lm2#L7809)

  **Форма вызова [`nk_image_is_subimage`](../../docs/core_catalog/bindings/ui.lm2#L7809):**

  ```lm2
  ui\nuklear\nk_image_is_subimage(input_img)
  ```

  **Реализация в заголовке:** [nuklear.h:24712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24712) · [Адаптер LMX: ui.lm2:7803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7803)

  Источник: [nuklear.h:4026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4026) · [Адаптер LMX: ui.lm2:7803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7803) · [nuklear.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-465) · [Адаптер LMX: ui.lm2:7803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7803)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_17d4d056724d1516).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4026 (nuklear: nk_image_is_subimage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4026) · [Адаптер LMX: ui.lm2:7803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7803)

- [`ui\nk_image_ptr`](../../docs/core_catalog/bindings/ui.lm2#L7522)

  **Форма вызова [`nk_image_ptr`](../../docs/core_catalog/bindings/ui.lm2#L7522):**

  ```lm2
  ui\nuklear\nk_image_ptr(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:24685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24685) · [Адаптер LMX: ui.lm2:7517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7517)

  Источник: [nuklear.h:4024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4024) · [Адаптер LMX: ui.lm2:7517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7517) · [nuklear.h:4024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4024) · [Адаптер LMX: ui.lm2:7517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7517)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_06ec17d396adfa6e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4024 (nuklear: nk_image_ptr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4024) · [Адаптер LMX: ui.lm2:7517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7517)

- [`ui\nk_nine_slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L1457)

  **Форма вызова [`nk_nine_slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L1457):**

  ```lm2
  ui\nuklear\nk_nine_slice_handle(input_arg1 input_l input_t input_r input_b)
  ```

  **Реализация в заголовке:** [nuklear.h:24803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24803) · [Адаптер LMX: ui.lm2:1447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1447)

  Источник: [nuklear.h:4035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4035) · [Адаптер LMX: ui.lm2:1447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1447) · [nuklear.h:24803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24803) · [Адаптер LMX: ui.lm2:1447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1447)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8cdbdba79b0aa8e2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4035 (nuklear: nk_nine_slice_handle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4035) · [Адаптер LMX: ui.lm2:1447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1447)

- [`ui\nk_nine_slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1407)

  **Форма вызова [`nk_nine_slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1407):**

  ```lm2
  ui\nuklear\nk_nine_slice_id(input_arg1 input_l input_t input_r input_b)
  ```

  **Реализация в заголовке:** [nuklear.h:24834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24834) · [Адаптер LMX: ui.lm2:1397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1397)

  Источник: [nuklear.h:4037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4037) · [Адаптер LMX: ui.lm2:1397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1397) · [nuklear.h:4037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4037) · [Адаптер LMX: ui.lm2:1397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1397)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_25e238c1d0646e3f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4037 (nuklear: nk_nine_slice_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4037) · [Адаптер LMX: ui.lm2:1397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1397)

- [`ui\nk_nine_slice_is_sub9slice`](../../docs/core_catalog/bindings/ui.lm2#L7830)

  **Форма вызова [`nk_nine_slice_is_sub9slice`](../../docs/core_catalog/bindings/ui.lm2#L7830):**

  ```lm2
  ui\nuklear\nk_nine_slice_is_sub9slice(input_img)
  ```

  <a id="worked-capi_d1ccab77340b6ed6"></a>
  **Пример на LMX · `nk_nine_slice_is_sub9slice`**

  Сохраним ответ `nk_nine_slice_is_sub9slice` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0, flag := ui\nuklear\nk_nine_slice_is_sub9slice(img)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [nuklear.h:24849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24849) · [Адаптер LMX: ui.lm2:7825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7825)

  Источник: [nuklear.h:4038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4038) · [Адаптер LMX: ui.lm2:7825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7825) · [nuklear.h:4038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4038) · [Адаптер LMX: ui.lm2:7825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7825)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d1ccab77340b6ed6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4038 (nuklear: nk_nine_slice_is_sub9slice)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4038) · [Адаптер LMX: ui.lm2:7825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7825)

- [`ui\nk_nine_slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1521)

  **Форма вызова [`nk_nine_slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1521):**

  ```lm2
  ui\nuklear\nk_nine_slice_ptr(input_arg1 input_l input_t input_r input_b)
  ```

  **Реализация в заголовке:** [nuklear.h:24818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24818) · [Адаптер LMX: ui.lm2:1511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1511)

  Источник: [nuklear.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4036) · [Адаптер LMX: ui.lm2:1511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1511) · [nuklear.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4036) · [Адаптер LMX: ui.lm2:1511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1511)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f2a6492509f7c39a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4036 (nuklear: nk_nine_slice_ptr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4036) · [Адаптер LMX: ui.lm2:1511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1511)

- [`ui\nk_style_item_image`](../../docs/core_catalog/bindings/ui.lm2#L8370)

  **Форма вызова [`nk_style_item_image`](../../docs/core_catalog/bindings/ui.lm2#L8370):**

  ```lm2
  ui\nuklear\nk_style_item_image(input_img)
  ```

  **Реализация в заголовке:** [nuklear.h:18774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18774) · [Адаптер LMX: ui.lm2:8364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8364)

  Источник: [nuklear.h:5652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5652) · [Адаптер LMX: ui.lm2:8364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8364) · [nuklear.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-465) · [Адаптер LMX: ui.lm2:8364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8364)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e719b6fb01b6302d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5652 (nuklear: nk_style_item_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5652) · [Адаптер LMX: ui.lm2:8364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8364)

- [`ui\nk_style_item_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L8380)

  **Форма вызова [`nk_style_item_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L8380):**

  ```lm2
  ui\nuklear\nk_style_item_nine_slice(input_slice)
  ```

  **Реализация в заголовке:** [nuklear.h:18782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18782) · [Адаптер LMX: ui.lm2:8375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8375)

  Источник: [nuklear.h:5653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5653) · [Адаптер LMX: ui.lm2:8375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8375) · [nuklear.h:5653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5653) · [Адаптер LMX: ui.lm2:8375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8375)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_423bf10fd737c163).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5653 (nuklear: nk_style_item_nine_slice)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5653) · [Адаптер LMX: ui.lm2:8375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8375)

- [`ui\nk_sub9slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L1492)

  **Форма вызова [`nk_sub9slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L1492):**

  ```lm2
  ui\nuklear\nk_sub9slice_handle(input_arg1 input_w input_h input_sub_region input_l input_t input_r input_b)
  ```

  **Реализация в заголовке:** [nuklear.h:24788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24788) · [Адаптер LMX: ui.lm2:1477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1477)

  Источник: [nuklear.h:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4041) · [Адаптер LMX: ui.lm2:1477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1477) · [nuklear.h:24788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24788) · [Адаптер LMX: ui.lm2:1477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1477)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_dd63ad3c000448be).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4041 (nuklear: nk_sub9slice_handle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4041) · [Адаптер LMX: ui.lm2:1477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1477)

- [`ui\nk_sub9slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1442)

  **Форма вызова [`nk_sub9slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1442):**

  ```lm2
  ui\nuklear\nk_sub9slice_id(input_arg1 input_w input_h input_sub_region input_l input_t input_r input_b)
  ```

  **Реализация в заголовке:** [nuklear.h:24773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24773) · [Адаптер LMX: ui.lm2:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1427)

  Источник: [nuklear.h:4040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4040) · [Адаптер LMX: ui.lm2:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1427) · [nuklear.h:4040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4040) · [Адаптер LMX: ui.lm2:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1427)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fc834d1e2a520f42).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4040 (nuklear: nk_sub9slice_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4040) · [Адаптер LMX: ui.lm2:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1427)

- [`ui\nk_sub9slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1556)

  **Форма вызова [`nk_sub9slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1556):**

  ```lm2
  ui\nuklear\nk_sub9slice_ptr(input_arg1 input_w input_h input_sub_region input_l input_t input_r input_b)
  ```

  **Реализация в заголовке:** [nuklear.h:24758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24758) · [Адаптер LMX: ui.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1541)

  Источник: [nuklear.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4039) · [Адаптер LMX: ui.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1541) · [nuklear.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4039) · [Адаптер LMX: ui.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1541)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1010430f6eae0792).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4039 (nuklear: nk_sub9slice_ptr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4039) · [Адаптер LMX: ui.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1541)

- [`ui\nk_subimage_handle`](../../docs/core_catalog/bindings/ui.lm2#L1472)

  **Форма вызова [`nk_subimage_handle`](../../docs/core_catalog/bindings/ui.lm2#L1472):**

  ```lm2
  ui\nuklear\nk_subimage_handle(input_arg1 input_w input_h input_sub_region)
  ```

  **Реализация в заголовке:** [nuklear.h:24659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24659) · [Адаптер LMX: ui.lm2:1462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1462)

  Источник: [nuklear.h:4029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4029) · [Адаптер LMX: ui.lm2:1462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1462) · [nuklear.h:24659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24659) · [Адаптер LMX: ui.lm2:1462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1462)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6f01a5fe3f0b7fdb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4029 (nuklear: nk_subimage_handle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4029) · [Адаптер LMX: ui.lm2:1462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1462)

- [`ui\nk_subimage_id`](../../docs/core_catalog/bindings/ui.lm2#L1422)

  **Форма вызова [`nk_subimage_id`](../../docs/core_catalog/bindings/ui.lm2#L1422):**

  ```lm2
  ui\nuklear\nk_subimage_id(input_arg1 input_w input_h input_sub_region)
  ```

  **Реализация в заголовке:** [nuklear.h:24646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24646) · [Адаптер LMX: ui.lm2:1412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1412)

  Источник: [nuklear.h:4028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4028) · [Адаптер LMX: ui.lm2:1412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1412) · [nuklear.h:4028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4028) · [Адаптер LMX: ui.lm2:1412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1412)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_43b53faa7d23ce6f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4028 (nuklear: nk_subimage_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4028) · [Адаптер LMX: ui.lm2:1412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1412)

- [`ui\nk_subimage_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1536)

  **Форма вызова [`nk_subimage_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1536):**

  ```lm2
  ui\nuklear\nk_subimage_ptr(input_arg1 input_w input_h input_sub_region)
  ```

  **Реализация в заголовке:** [nuklear.h:24633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24633) · [Адаптер LMX: ui.lm2:1526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1526)

  Источник: [nuklear.h:4027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4027) · [Адаптер LMX: ui.lm2:1526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1526) · [nuklear.h:4027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4027) · [Адаптер LMX: ui.lm2:1526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1526)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_873069c5c1a6dd91).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4027 (nuklear: nk_subimage_ptr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4027) · [Адаптер LMX: ui.lm2:1526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1526)

### Цвета и преобразования

Цветовые операции задают компоненты и преобразуют их между поддерживаемыми представлениями.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`list`), `rect`, `arg1` (`b`), `arg2` (`rect`) | Список рисования/буфер команд и прямоугольник для градиентной заливки. |
| `left`, `top`, `right`, `bottom` | Четыре цвета вершин: left — верхняя левая, top — верхняя правая, right — нижняя правая, bottom — нижняя левая. Между ними цвет интерполируется. |

- [`ui\nk_draw_list_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L6695)

  **Форма вызова [`nk_draw_list_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L6695):**

  ```lm2
  ui\nuklear\nk_draw_list_fill_rect_multi_color(input_arg1 input_rect input_left input_top input_right input_bottom)
  ```

  **Реализация в заголовке:** [nuklear.h:10834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10834) · [Адаптер LMX: ui.lm2:6683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6683)

  Источник: [nuklear.h:5120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5120) · [Адаптер LMX: ui.lm2:6683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6683) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6683)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5fdb33b1933aa75b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5120 (nuklear: nk_draw_list_fill_rect_multi_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5120) · [Адаптер LMX: ui.lm2:6683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6683)

- [`ui\nk_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L2778)

  **Форма вызова [`nk_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L2778):**

  ```lm2
  ui\nuklear\nk_fill_rect_multi_color(input_arg1 input_arg2 input_left input_top input_right input_bottom)
  ```

  <a id="worked-capi_4a3a9444a318050c"></a>
  **Пример на LMX · `nk_fill_rect_multi_color`**

  Посчитаем вызовы `nk_fill_rect_multi_color` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui\nuklear\nk_fill_rect_multi_color(inputStructNkCommandBuffer1 inputStructNkRect2 left top right bottom)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [nuklear.h:9468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9468) · [Адаптер LMX: ui.lm2:2766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2766)

  Источник: [nuklear.h:4908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4908) · [Адаптер LMX: ui.lm2:2766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2766) · [nuklear.h:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4888) · [Адаптер LMX: ui.lm2:2766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2766)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4a3a9444a318050c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4908 (nuklear: nk_fill_rect_multi_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4908) · [Адаптер LMX: ui.lm2:2766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2766)

### Линии и обводка

Операции задают точки контура и параметры его обводки.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`list`), `arg1` (`b`), `b` | Список пути или буфер команд, в который добавляется геометрия. |
| `center`, `radius`, `cx`, `cy` | Входные центр и радиус окружности/дуги. |
| `a_min`, `a_max` | Угловые границы дуги в радианах. В path_arc_to_fast это целые индексы готовых точек окружности. |
| `segments`, `num_segments`, `segs` | Число отрезков, которыми приближается дуга или кривая. |
| `p2`, `p3`, `p4`, `pos`, `a`, `b`, `p0`, `cp0`, `cp1`, `p1`, `rect`, `c`, `arg2` (`r`), `arg2` (`rect`) | Входные точки, управляющие точки кривой или прямоугольник. У path_curve_to текущая точка пути служит началом, p2/p3 — управляющие точки, p4 — конец. |
| `arg2` (`ax`), `arg3` (`ay`), `arg4` (`ctrl0x`), `arg5` (`ctrl0y`), `arg6` (`ctrl1x`), `arg7` (`ctrl1y`), `arg8` (`bx`), `arg9` (`by`), `x0`, `y0`, `x1`, `y1`, `arg2` (`x0`), `arg3` (`y0`), `arg4` (`x1`), `arg5` (`y1`), `arg6` (`x2`), `arg7` (`y2`) | Скалярная запись координат вершин, концов линии и двух управляющих точек кривой. |
| `pnts` (`points`), `cnt` (`points_count`), `points`, `point_count` | Массив точек и их число; float-массив хранит последовательные пары x/y. |
| `arg2` (`color`), `rounding`, `closed`, `thickness`, `arg4` (`col`), `arg6` (`col`), `arg4` (`color`), `arg5` (`closed`), `arg7` (`aliasing`), `arg3` (`col`), `arg5` (`col`), `arg7` (`c`), `line_thickness`, `arg8` (`c`), `arg4` (`c`), `arg11` (`col`), `col`, `arg5` (`c`), `line_thichness` (`line_thickness`), `arg9` (`c`) | Цвет, толщина обводки, радиус скругления, замыкание контура и сглаживание. Line_thichness — написание поля у stroke_triangle. |
| `arg1` (`ctx`), `title`, `align`, `arg4` (`underline`) | Ссылки label получают контекст, подпись, выравнивание и вид подчёркивания. |

- [`ui\nk_draw_list_path_arc_to`](../../docs/core_catalog/bindings/ui.lm2#L6725)

  **Форма вызова [`nk_draw_list_path_arc_to`](../../docs/core_catalog/bindings/ui.lm2#L6725):**

  ```lm2
  ui\nuklear\nk_draw_list_path_arc_to(input_arg1 input_center input_radius input_a_min input_a_max input_segments)
  ```

  **Реализация в заголовке:** [nuklear.h:10673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10673) · [Адаптер LMX: ui.lm2:6712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6712)

  Источник: [nuklear.h:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5104) · [Адаптер LMX: ui.lm2:6712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6712) · [nuklear.h:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5104) · [Адаптер LMX: ui.lm2:6712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6712)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b2dabd51689e566d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5104 (nuklear: nk_draw_list_path_arc_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5104) · [Адаптер LMX: ui.lm2:6712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6712)

- [`ui\nk_draw_list_path_arc_to_fast`](../../docs/core_catalog/bindings/ui.lm2#L6742)

  **Форма вызова [`nk_draw_list_path_arc_to_fast`](../../docs/core_catalog/bindings/ui.lm2#L6742):**

  ```lm2
  ui\nuklear\nk_draw_list_path_arc_to_fast(input_arg1 input_center input_radius input_a_min input_a_max)
  ```

  **Реализация в заголовке:** [nuklear.h:10657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10657) · [Адаптер LMX: ui.lm2:6730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6730)

  Источник: [nuklear.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5103) · [Адаптер LMX: ui.lm2:6730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6730) · [nuklear.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5103) · [Адаптер LMX: ui.lm2:6730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6730)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1441c396c4e2cd6f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5103 (nuklear: nk_draw_list_path_arc_to_fast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5103) · [Адаптер LMX: ui.lm2:6730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6730)

- [`ui\nk_draw_list_path_clear`](../../docs/core_catalog/bindings/ui.lm2#L8193)

  путь

  **Форма вызова [`nk_draw_list_path_clear`](../../docs/core_catalog/bindings/ui.lm2#L8193):**

  ```lm2
  ui\nuklear\nk_draw_list_path_clear(input_arg1)
  ```

  <a id="worked-capi_5ffcdcdfae5c0a2c"></a>
  **Пример на LMX · `nk_draw_list_path_clear`**

  Вызовем `nk_draw_list_path_clear` только при изменении настроек.

  ```lm2
  if: settingsChanged
      ui\nuklear\nk_draw_list_path_clear(inputStructNkDrawList1)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация в заголовке:** [nuklear.h:10630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10630) · [Адаптер LMX: ui.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8180)

  Источник: [nuklear.h:5100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5100) · [Адаптер LMX: ui.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8180) · [nuklear.h:5101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5101) · [Адаптер LMX: ui.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8180)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5ffcdcdfae5c0a2c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5101 (nuklear: nk_draw_list_path_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5101) · [Адаптер LMX: ui.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8180)

- [`ui\nk_draw_list_path_curve_to`](../../docs/core_catalog/bindings/ui.lm2#L6884)

  **Форма вызова [`nk_draw_list_path_curve_to`](../../docs/core_catalog/bindings/ui.lm2#L6884):**

  ```lm2
  ui\nuklear\nk_draw_list_path_curve_to(input_arg1 input_p2 input_p3 input_p4 input_num_segments)
  ```

  **Реализация в заголовке:** [nuklear.h:10741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10741) · [Адаптер LMX: ui.lm2:6873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6873)

  Источник: [nuklear.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5106) · [Адаптер LMX: ui.lm2:6873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6873) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6873)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5b436af724cbeead).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5106 (nuklear: nk_draw_list_path_curve_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5106) · [Адаптер LMX: ui.lm2:6873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6873)

- [`ui\nk_draw_list_path_fill`](../../docs/core_catalog/bindings/ui.lm2#L6610)

  **Форма вызова [`nk_draw_list_path_fill`](../../docs/core_catalog/bindings/ui.lm2#L6610):**

  ```lm2
  ui\nuklear\nk_draw_list_path_fill(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:10768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10768) · [Адаптер LMX: ui.lm2:6603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6603)

  Источник: [nuklear.h:5107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5107) · [Адаптер LMX: ui.lm2:6603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6603) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6603)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_244679a958cdd273).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5107 (nuklear: nk_draw_list_path_fill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5107) · [Адаптер LMX: ui.lm2:6603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6603)

- [`ui\nk_draw_list_path_line_to`](../../docs/core_catalog/bindings/ui.lm2#L6707)

  **Форма вызова [`nk_draw_list_path_line_to`](../../docs/core_catalog/bindings/ui.lm2#L6707):**

  ```lm2
  ui\nuklear\nk_draw_list_path_line_to(input_arg1 input_pos)
  ```

  **Реализация в заголовке:** [nuklear.h:10639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10639) · [Адаптер LMX: ui.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6700)

  Источник: [nuklear.h:5102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5102) · [Адаптер LMX: ui.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6700) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6700)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_51969d82314c1918).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5102 (nuklear: nk_draw_list_path_line_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5102) · [Адаптер LMX: ui.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6700)

- [`ui\nk_draw_list_path_rect_to`](../../docs/core_catalog/bindings/ui.lm2#L6795)

  **Форма вызова [`nk_draw_list_path_rect_to`](../../docs/core_catalog/bindings/ui.lm2#L6795):**

  ```lm2
  ui\nuklear\nk_draw_list_path_rect_to(input_arg1 input_a input_b input_rounding)
  ```

  **Реализация в заголовке:** [nuklear.h:10718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10718) · [Адаптер LMX: ui.lm2:6785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6785)

  Источник: [nuklear.h:5105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5105) · [Адаптер LMX: ui.lm2:6785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6785) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6785)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_42a852fd937b7663).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5105 (nuklear: nk_draw_list_path_rect_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5105) · [Адаптер LMX: ui.lm2:6785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6785)

- [`ui\nk_draw_list_path_stroke`](../../docs/core_catalog/bindings/ui.lm2#L6626)

  **Форма вызова [`nk_draw_list_path_stroke`](../../docs/core_catalog/bindings/ui.lm2#L6626):**

  ```lm2
  ui\nuklear\nk_draw_list_path_stroke(input_arg1 input_arg2 input_closed input_thickness)
  ```

  **Реализация в заголовке:** [nuklear.h:10778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10778) · [Адаптер LMX: ui.lm2:6615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6615)

  Источник: [nuklear.h:5108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5108) · [Адаптер LMX: ui.lm2:6615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6615) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6615)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4d7ca9c192f3188e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5108 (nuklear: nk_draw_list_path_stroke)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5108) · [Адаптер LMX: ui.lm2:6615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6615)

- [`ui\nk_draw_list_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L6780)

  **Форма вызова [`nk_draw_list_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L6780):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_circle(input_arg1 input_center input_radius input_arg4 input_segs input_thickness)
  ```

  **Реализация в заголовке:** [nuklear.h:10901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10901) · [Адаптер LMX: ui.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6765)

  Источник: [nuklear.h:5114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5114) · [Адаптер LMX: ui.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6765) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6765)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8afd9f7819a233bc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5114 (nuklear: nk_draw_list_stroke_circle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5114) · [Адаптер LMX: ui.lm2:6765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6765)

- [`ui\nk_draw_list_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L6832)

  **Форма вызова [`nk_draw_list_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L6832):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_curve(input_arg1 input_p0 input_cp0 input_cp1 input_p1 input_arg6 input_segments input_thickness)
  ```

  **Реализация в заголовке:** [nuklear.h:10912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10912) · [Адаптер LMX: ui.lm2:6816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6816)

  Источник: [nuklear.h:5115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5115) · [Адаптер LMX: ui.lm2:6816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6816) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6816)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2f1f161555e7ba62).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5115 (nuklear: nk_draw_list_stroke_curve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5115) · [Адаптер LMX: ui.lm2:6816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6816)

- [`ui\nk_draw_list_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L6868)

  инсульт

  **Форма вызова [`nk_draw_list_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L6868):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_line(input_arg1 input_a input_b input_arg4 input_thickness)
  ```

  **Реализация в заголовке:** [nuklear.h:10790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10790) · [Адаптер LMX: ui.lm2:6855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6855)

  Источник: [nuklear.h:5110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5110) · [Адаптер LMX: ui.lm2:6855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6855) · [nuklear.h:5111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5111) · [Адаптер LMX: ui.lm2:6855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6855)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ee4be610d33fd9c6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5111 (nuklear: nk_draw_list_stroke_line)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5111) · [Адаптер LMX: ui.lm2:6855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6855)

- [`ui\nk_draw_list_stroke_poly_line`](../../docs/core_catalog/bindings/ui.lm2#L6598)

  **Форма вызова [`nk_draw_list_stroke_poly_line`](../../docs/core_catalog/bindings/ui.lm2#L6598):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_poly_line(input_arg1 input_pnts input_cnt input_arg4 input_arg5 input_thickness input_arg7)
  ```

  **Реализация в заголовке:** [nuklear.h:10267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10267) · [Адаптер LMX: ui.lm2:6580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6580)

  Источник: [nuklear.h:5116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5116) · [Адаптер LMX: ui.lm2:6580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6580) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6580)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8f2e5e854d9afc3c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5116 (nuklear: nk_draw_list_stroke_poly_line)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5116) · [Адаптер LMX: ui.lm2:6580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6580)

- [`ui\nk_draw_list_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L6678)

  **Форма вызова [`nk_draw_list_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L6678):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_rect(input_arg1 input_rect input_arg3 input_rounding input_thickness)
  ```

  **Реализация в заголовке:** [nuklear.h:10820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10820) · [Адаптер LMX: ui.lm2:6666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6666)

  Источник: [nuklear.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5112) · [Адаптер LMX: ui.lm2:6666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6666) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6666)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e5acf309d69f19cd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5112 (nuklear: nk_draw_list_stroke_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5112) · [Адаптер LMX: ui.lm2:6666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6666)

- [`ui\nk_draw_list_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L6850)

  **Форма вызова [`nk_draw_list_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L6850):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_triangle(input_arg1 input_a input_b input_c input_arg5 input_thickness)
  ```

  **Реализация в заголовке:** [nuklear.h:10879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10879) · [Адаптер LMX: ui.lm2:6837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6837)

  Источник: [nuklear.h:5113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5113) · [Адаптер LMX: ui.lm2:6837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6837) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5065) · [Адаптер LMX: ui.lm2:6837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6837)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7727dc5186dc1583).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5113 (nuklear: nk_draw_list_stroke_triangle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5113) · [Адаптер LMX: ui.lm2:6837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6837)

- [`ui\nk_fill_arc`](../../docs/core_catalog/bindings/ui.lm2#L2596)

  **Фрагмент исходного примера:**

  ```c
  nk_fill_rect(canvas.painter, nk_rect(x + 20, y + 20, 200, 200), 5, nk_rgb(188, 174, 118));
  /* nk_draw_text(canvas.painter, nk_rect(x + 30, y + 30, 150, 20), "Text to draw", 12, &font->handle, nk_rgb(188,174,118), nk_rgb(0,0,0)); */
  nk_fill_rect(canvas.painter, nk_rect(x + 250, y + 20, 100, 100), 0, nk_rgb(0,0,255));
  nk_fill_circle(canvas.painter, nk_rect(x + 20, y + 250, 100, 100), nk_rgb(255,0,0));
  nk_fill_triangle(canvas.painter, x + 250, y + 250, x + 350, y + 250, x + 300, y + 350, nk_rgb(0,255,0));
  nk_fill_arc(canvas.painter, x + 300, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, nk_rgb(255,255,0));

  {
      float points[12];
      points[0]  = x + 200; points[1]  = y + 250;
      points[2]  = x + 250; points[3]  = y + 350;
      points[4]  = x + 225; points[5]  = y + 350;
      points[6]  = x + 200; points[7]  = y + 300;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_fill_arc`](../../docs/core_catalog/bindings/ui.lm2#L2596):**

  ```lm2
  ui\nuklear\nk_fill_arc(input_arg1 input_cx input_cy input_radius input_a_min input_a_max input_arg7)
  ```

  **Реализация в заголовке:** [nuklear.h:9554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9554) · [Адаптер LMX: ui.lm2:2583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2583)

  Источник: [nuklear.h:4910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4910) · [Адаптер LMX: ui.lm2:2583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2583) · [canvas.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=ru#line-63)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7e4d93b599a365c4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4910 (nuklear: nk_fill_arc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4910) · [Адаптер LMX: ui.lm2:2583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2583)

- [`ui\nk_link_label_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L3883)

  **Фрагмент исходного примера:**

  ```c
  if (nk_tree_push(ctx, NK_TREE_NODE, "Link", NK_MINIMIZED))
  {
      nk_layout_row_dynamic(ctx, 20, 1);
      if (nk_link_label(ctx, "Default underlined link", NK_TEXT_LEFT))
          fprintf(stdout, "Link pressed!\n");
      if (nk_link_label_hover_underline(ctx, "Underline on hover", NK_TEXT_LEFT))
          fprintf(stdout, "Hover-underline link pressed!\n");
      if (nk_link_label_no_underline(ctx, "No underline", NK_TEXT_LEFT))
          fprintf(stdout, "No-underline link pressed!\n");
      if (nk_link_label_colored(ctx, "Colored link", NK_TEXT_LEFT, nk_rgb(100,160,255)))
          fprintf(stdout, "Colored link pressed!\n");

      nk_link_label(ctx, "Left aligned link", NK_TEXT_LEFT);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_link_label_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L3883):**

  ```lm2
  ui\nuklear\nk_link_label_hover_underline(input_arg1 input_title input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24572) · [Адаптер LMX: ui.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3865)

  Источник: [nuklear.h:3395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3395) · [Адаптер LMX: ui.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3865) · [overview.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5764aa74f3f74a67).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3395 (nuklear: nk_link_label_hover_underline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3395) · [Адаптер LMX: ui.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3865)

- [`ui\nk_link_label_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L3891)

  **Фрагмент исходного примера:**

  ```c
  nk_layout_row_dynamic(ctx, 20, 1);
  if (nk_link_label(ctx, "Default underlined link", NK_TEXT_LEFT))
      fprintf(stdout, "Link pressed!\n");
  if (nk_link_label_hover_underline(ctx, "Underline on hover", NK_TEXT_LEFT))
      fprintf(stdout, "Hover-underline link pressed!\n");
  if (nk_link_label_no_underline(ctx, "No underline", NK_TEXT_LEFT))
      fprintf(stdout, "No-underline link pressed!\n");
  if (nk_link_label_colored(ctx, "Colored link", NK_TEXT_LEFT, nk_rgb(100,160,255)))
      fprintf(stdout, "Colored link pressed!\n");

  nk_link_label(ctx, "Left aligned link", NK_TEXT_LEFT);
  nk_link_label(ctx, "Centered link", NK_TEXT_CENTERED);
  nk_link_label(ctx, "Right aligned link", NK_TEXT_RIGHT);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_link_label_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L3891):**

  ```lm2
  ui\nuklear\nk_link_label_no_underline(input_arg1 input_title input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24584) · [Адаптер LMX: ui.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3865)

  Источник: [nuklear.h:3397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3397) · [Адаптер LMX: ui.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3865) · [overview.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-201)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d1db771203565e44).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3397 (nuklear: nk_link_label_no_underline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3397) · [Адаптер LMX: ui.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3865)

- [`ui\nk_link_label_underline`](../../docs/core_catalog/bindings/ui.lm2#L3926)

  **Форма вызова [`nk_link_label_underline`](../../docs/core_catalog/bindings/ui.lm2#L3926):**

  ```lm2
  ui\nuklear\nk_link_label_underline(input_arg1 input_title input_align input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24560) · [Адаптер LMX: ui.lm2:3914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3914)

  Источник: [nuklear.h:3393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3393) · [Адаптер LMX: ui.lm2:3914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3914) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3914)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4f7e58ba110b7285).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3393 (nuklear: nk_link_label_underline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3393) · [Адаптер LMX: ui.lm2:3914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3914)

- [`ui\nk_stroke_arc`](../../docs/core_catalog/bindings/ui.lm2#L2560)

  **Фрагмент исходного примера:**

  ```c
              nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
              nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
              nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
              nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
              nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
              nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
          }
          canvas_end(ctx, &canvas);
  }

  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_stroke_arc`](../../docs/core_catalog/bindings/ui.lm2#L2560):**

  ```lm2
  ui\nuklear\nk_stroke_arc(input_arg1 input_cx input_cy input_radius input_a_min input_a_max input_line_thickness input_arg8)
  ```

  **Реализация в заголовке:** [nuklear.h:9537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9537) · [Адаптер LMX: ui.lm2:2546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2546)

  Источник: [nuklear.h:4901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4901) · [Адаптер LMX: ui.lm2:2546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2546) · [canvas.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=ru#line-101)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d3c679e961c12238).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4901 (nuklear: nk_stroke_arc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4901) · [Адаптер LMX: ui.lm2:2546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2546)

- [`ui\nk_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L2681)

  **Фрагмент исходного примера:**

  ```c
              }

              nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
              nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
              nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
              nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
              nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
              nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
          }
          canvas_end(ctx, &canvas);
  }

  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L2681):**

  ```lm2
  ui\nuklear\nk_stroke_circle(input_arg1 input_arg2 input_line_thickness input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:9494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9494) · [Адаптер LMX: ui.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2670)

  Источник: [nuklear.h:4900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4900) · [Адаптер LMX: ui.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2670) · [canvas.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=ru#line-99)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1d111926d79208b5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4900 (nuklear: nk_stroke_circle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4900) · [Адаптер LMX: ui.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2670)

- [`ui\nk_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L2521)

  **Фрагмент исходного примера:**

  ```c
                  nk_stroke_polyline(canvas.painter, points, 4, 2, nk_rgb(255,128,0));
              }

              nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
              nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
              nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
              nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
              nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
              nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
          }
          canvas_end(ctx, &canvas);
  }

  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L2521):**

  ```lm2
  ui\nuklear\nk_stroke_curve(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_line_thickness input_arg11)
  ```

  **Реализация в заголовке:** [nuklear.h:9399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9399) · [Адаптер LMX: ui.lm2:2504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2504)

  Источник: [nuklear.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4898) · [Адаптер LMX: ui.lm2:2504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2504) · [canvas.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=ru#line-98)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fa323dbe1b99d4d3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4898 (nuklear: nk_stroke_curve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4898) · [Адаптер LMX: ui.lm2:2504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2504)

- [`ui\nk_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L2614)

  контуры формы

  **Фрагмент исходного примера:**

  ```c
          points[4]  = x + 325; points[5]  = y + 170;
          points[6]  = x + 350; points[7]  = y + 200;
          nk_stroke_polyline(canvas.painter, points, 4, 2, nk_rgb(255,128,0));
      }

      nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
      nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
      nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
      nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
      nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
      nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
  }
  canvas_end(ctx, &canvas);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L2614):**

  ```lm2
  ui\nuklear\nk_stroke_line(input_b input_x0 input_y0 input_x1 input_y1 input_line_thickness input_arg7)
  ```

  **Реализация в заголовке:** [nuklear.h:9382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9382) · [Адаптер LMX: ui.lm2:2600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2600)

  Источник: [nuklear.h:4896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4896) · [Адаптер LMX: ui.lm2:2600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2600) · [nuklear.h:4897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4897) · [Адаптер LMX: ui.lm2:2600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2600)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_26b2098bee7a2825).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4897 (nuklear: nk_stroke_line)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4897) · [Адаптер LMX: ui.lm2:2600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2600)

- [`ui\nk_stroke_polygon`](../../docs/core_catalog/bindings/ui.lm2#L2466)

  **Фрагмент исходного примера:**

  ```c
      points[2]  = x + 250; points[3]  = y + 470;
      points[4]  = x + 225; points[5]  = y + 470;
      points[6]  = x + 200; points[7]  = y + 420;
      points[8]  = x + 175; points[9]  = y + 470;
      points[10] = x + 150; points[11] = y + 470;
      nk_stroke_polygon(canvas.painter, points, 6, 4, nk_rgb(0,0,0));
  }

  {
      float points[8];
      points[0]  = x + 250; points[1]  = y + 200;
      points[2]  = x + 275; points[3]  = y + 220;
      points[4]  = x + 325; points[5]  = y + 170;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_stroke_polygon`](../../docs/core_catalog/bindings/ui.lm2#L2466):**

  ```lm2
  ui\nuklear\nk_stroke_polygon(input_arg1 input_points input_point_count input_line_thickness input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:9625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9625) · [Адаптер LMX: ui.lm2:2453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2453)

  Источник: [nuklear.h:4904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4904) · [Адаптер LMX: ui.lm2:2453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2453) · [canvas.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=ru#line-84)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_24bddefac7ef9efc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4904 (nuklear: nk_stroke_polygon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4904) · [Адаптер LMX: ui.lm2:2453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2453)

- [`ui\nk_stroke_polyline`](../../docs/core_catalog/bindings/ui.lm2#L2483)

  **Фрагмент исходного примера:**

  ```c
      float points[8];
      points[0]  = x + 250; points[1]  = y + 200;
      points[2]  = x + 275; points[3]  = y + 220;
      points[4]  = x + 325; points[5]  = y + 170;
      points[6]  = x + 350; points[7]  = y + 200;
      nk_stroke_polyline(canvas.painter, points, 4, 2, nk_rgb(255,128,0));
  }

  nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
  nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
  nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
  nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
  nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_stroke_polyline`](../../docs/core_catalog/bindings/ui.lm2#L2483):**

  ```lm2
  ui\nuklear\nk_stroke_polyline(input_arg1 input_points input_point_count input_line_thickness input_col)
  ```

  **Реализация в заголовке:** [nuklear.h:9667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9667) · [Адаптер LMX: ui.lm2:2470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2470)

  Источник: [nuklear.h:4903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4903) · [Адаптер LMX: ui.lm2:2470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2470) · [canvas.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=ru#line-93)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a99f35f7d3c95415).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4903 (nuklear: nk_stroke_polyline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4903) · [Адаптер LMX: ui.lm2:2470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2470)

- [`ui\nk_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L2665)

  **Фрагмент исходного примера:**

  ```c
                  points[6]  = x + 350; points[7]  = y + 200;
                  nk_stroke_polyline(canvas.painter, points, 4, 2, nk_rgb(255,128,0));
              }

              nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
              nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
              nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
              nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
              nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
              nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
          }
          canvas_end(ctx, &canvas);
  }
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L2665):**

  ```lm2
  ui\nuklear\nk_stroke_rect(input_arg1 input_arg2 input_rounding input_line_thickness input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:9422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9422) · [Адаптер LMX: ui.lm2:2653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2653)

  Источник: [nuklear.h:4899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4899) · [Адаптер LMX: ui.lm2:2653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2653) · [canvas.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4a98783847176bc7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4899 (nuklear: nk_stroke_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4899) · [Адаптер LMX: ui.lm2:2653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2653)

- [`ui\nk_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L2541)

  **Фрагмент исходного примера:**

  ```c

              nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
              nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
              nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
              nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
              nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
              nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
          }
          canvas_end(ctx, &canvas);
  }

  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L2541):**

  ```lm2
  ui\nuklear\nk_stroke_triangle(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_line_thichness input_arg9)
  ```

  **Реализация в заголовке:** [nuklear.h:9571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9571) · [Адаптер LMX: ui.lm2:2526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2526)

  Источник: [nuklear.h:4902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4902) · [Адаптер LMX: ui.lm2:2526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2526) · [canvas.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=ru#line-100)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6e16fc3c75d88581).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4902 (nuklear: nk_stroke_triangle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4902) · [Адаптер LMX: ui.lm2:2526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2526)

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
