# Рисование и draw lists

Рисование и draw lists — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Рисование формирует команды для линий, фигур, текста и изображений. Контур можно накапливать по точкам, затем обвести или заполнить; clip ограничивает результат текущей областью. Готовый список команд передают renderer.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L9) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L916) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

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

- [`ui\mu_draw_box`](../../docs/core_catalog/bindings/ui.lm2#L480)

  **Форма вызова [`mu_draw_box`](../../docs/core_catalog/bindings/ui.lm2#L480):**

  ```lm2
  ui\microui\mu_draw_box(input_ctx input_rect input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-477)

  Источник: [microui.h:251](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L251) · [microui.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_ccba02d05aeb0903).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_draw_box](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L251)

- [`ui\mu_draw_rect`](../../docs/core_catalog/bindings/ui.lm2#L487)

  **Форма вызова [`mu_draw_rect`](../../docs/core_catalog/bindings/ui.lm2#L487):**

  ```lm2
  ui\microui\mu_draw_rect(input_ctx input_rect input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-466)

  Источник: [microui.h:250](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L250) · [microui.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_7f31eaa7dc8c1e50).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_draw_rect](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L250)

- [`ui\mu_rect`](../../docs/core_catalog/bindings/ui.lm2#L49)

  **Форма вызова [`mu_rect`](../../docs/core_catalog/bindings/ui.lm2#L49):**

  ```lm2
  ui\microui\mu_rect(input_x input_y input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-83)

  Источник: [microui.h:217](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L217) · [microui.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_6601e60ce9e2b712).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_rect](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L217)

- [`ui\nk_draw_list_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L7437)

  **Форма вызова [`nk_draw_list_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L7437):**

  ```lm2
  ui\nuklear\nk_draw_list_fill_circle(input_arg1 input_center input_radius input_col input_segs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10890)

  Источник: [nuklear.h:5122](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5122) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f472eb137f1936f8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_fill_circle](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5122)

- [`ui\nk_draw_list_fill_poly_convex`](../../docs/core_catalog/bindings/ui.lm2#L7246)

  **Форма вызова [`nk_draw_list_fill_poly_convex`](../../docs/core_catalog/bindings/ui.lm2#L7246):**

  ```lm2
  ui\nuklear\nk_draw_list_fill_poly_convex(input_arg1 input_points input_count input_arg4 input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10506)

  Источник: [nuklear.h:5123](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5123) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cf12bae55bb47461).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_fill_poly_convex](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5123)

- [`ui\nk_draw_list_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L7331)

  заполнить

  **Форма вызова [`nk_draw_list_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L7331):**

  ```lm2
  ui\nuklear\nk_draw_list_fill_rect(input_arg1 input_rect input_arg3 input_rounding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10805)

  Источник: [nuklear.h:5118](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5118) · [nuklear.h:5119](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5119)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_628139bff312d49a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_fill_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5119)

- [`ui\nk_draw_list_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L7491)

  **Форма вызова [`nk_draw_list_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L7491):**

  ```lm2
  ui\nuklear\nk_draw_list_fill_triangle(input_arg1 input_a input_b input_c input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10868)

  Источник: [nuklear.h:5121](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5121) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1b23eae63d02dff6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_fill_triangle](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5121)

- [`ui\nk_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L3357)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L3357):**

  ```lm2
  ui\nuklear\nk_fill_circle(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9516)

  Источник: [nuklear.h:4909](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4909) · [canvas.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e222a6085cb8f729).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_fill_circle](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4909)

- [`ui\nk_fill_polygon`](../../docs/core_catalog/bindings/ui.lm2#L3061)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_fill_polygon`](../../docs/core_catalog/bindings/ui.lm2#L3061):**

  ```lm2
  ui\nuklear\nk_fill_polygon(input_arg1 input_points input_point_count input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9646)

  Источник: [nuklear.h:4912](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4912) · [canvas.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_935a11d991aaa49a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_fill_polygon](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4912)

- [`ui\nk_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L3293)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L3293):**

  ```lm2
  ui\nuklear\nk_fill_rect(input_arg1 input_arg2 input_rounding input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9445)

  Источник: [nuklear.h:4906](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4906) · [nuklear.h:4907](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4907)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_117e44cc097a7762).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_fill_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4907)

- [`ui\nk_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L3164)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L3164):**

  ```lm2
  ui\nuklear\nk_fill_triangle(input_arg1 input_x0 input_y0 input_x1 input_y1 input_x2 input_y2 input_arg8)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9598)

  Источник: [nuklear.h:4911](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4911) · [canvas.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4ef062c4e121d69e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_fill_triangle](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4911)

- [`ui\nk_get_null_rect`](../../docs/core_catalog/bindings/ui.lm2#L8327)

  **Форма вызова [`nk_get_null_rect`](../../docs/core_catalog/bindings/ui.lm2#L8327):**

  ```lm2
  ui\nuklear\nk_get_null_rect()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [nuklear.h:6718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6718)

  Источник: [nuklear.h:4055](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4055)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d36094e3eb4d3fc2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_get_null_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4055)

- [`ui\nk_input_any_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2583)

  **Форма вызова [`nk_input_any_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2583):**

  ```lm2
  ui\nuklear\nk_input_any_mouse_click_in_rect(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18487)

  Источник: [nuklear.h:4966](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4966) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4d56cd26de1674ab).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_any_mouse_click_in_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4966)

- [`ui\nk_input_has_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2527)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_input_has_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2527):**

  ```lm2
  ui\nuklear\nk_input_has_mouse_click_down_in_rect(input_arg1 input_arg2 input_arg3 input_down)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18458)

  Источник: [nuklear.h:4963](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4963) · [node_editor.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_464727fac2af597f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_has_mouse_click_down_in_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4963)

- [`ui\nk_input_has_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2494)

  **Форма вызова [`nk_input_has_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2494):**

  ```lm2
  ui\nuklear\nk_input_has_mouse_click_in_rect(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18431)

  Источник: [nuklear.h:4961](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4961) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_68d43e2cdb6ef8d8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_has_mouse_click_in_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4961)

- [`ui\nk_input_is_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2543)

  **Форма вызова [`nk_input_is_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2543):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_click_down_in_rect(input_i input_id input_b input_down)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18477)

  Источник: [nuklear.h:4965](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4965) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_bd1c6c553d849b36).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_is_mouse_click_down_in_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4965)

- [`ui\nk_input_is_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2502)

  **Форма вызова [`nk_input_is_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2502):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_click_in_rect(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18467)

  Источник: [nuklear.h:4964](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4964) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c772194526f8abd5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_is_mouse_click_in_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4964)

- [`ui\nk_input_is_mouse_hovering_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L2311)

  **Форма вызова [`nk_input_is_mouse_hovering_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L2311):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_hovering_delay_rect(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18528)

  Источник: [nuklear.h:4970](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4970) · [nuklear.h:18520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L18520)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1861e8d57a8ee7d4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_is_mouse_hovering_delay_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4970)

- [`ui\nk_input_is_mouse_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2590)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_input_is_mouse_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2590):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_hovering_rect(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18495)

  Источник: [nuklear.h:4968](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4968) · [node_editor.c:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1039e1176058c92e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_is_mouse_hovering_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4968)

- [`ui\nk_input_is_mouse_hovering_still_delay_clicked_rect`](../../docs/core_catalog/bindings/ui.lm2#L2338)

  **Форма вызова [`nk_input_is_mouse_hovering_still_delay_clicked_rect`](../../docs/core_catalog/bindings/ui.lm2#L2338):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_hovering_still_delay_clicked_rect(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18602)

  Источник: [nuklear.h:4972](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4972) · [nuklear.h:18593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L18593)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c11fdfabd399bc11).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_is_mouse_hovering_still_delay_clicked_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4972)

- [`ui\nk_input_is_mouse_hovering_still_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L2319)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_input_is_mouse_hovering_still_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L2319):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_hovering_still_delay_rect(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18561)

  Источник: [nuklear.h:4971](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4971) · [overview.c:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L891)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_efec70ec48a28bac).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_is_mouse_hovering_still_delay_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4971)

- [`ui\nk_input_is_mouse_hovering_still_rect`](../../docs/core_catalog/bindings/ui.lm2#L2597)

  **Форма вызова [`nk_input_is_mouse_hovering_still_rect`](../../docs/core_catalog/bindings/ui.lm2#L2597):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_hovering_still_rect(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18507)

  Источник: [nuklear.h:4969](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4969) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6f3b94e022234f63).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_is_mouse_hovering_still_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4969)

- [`ui\nk_input_is_mouse_prev_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2604)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_input_is_mouse_prev_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2604):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_prev_hovering_rect(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18634)

  Источник: [nuklear.h:4967](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4967) · [overview.c:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1352)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2cec70e455b1cfb0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_is_mouse_prev_hovering_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4967)

- [`ui\nk_layout_space_rect_to_local`](../../docs/core_catalog/bindings/ui.lm2#L2285)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_layout_space_rect_to_local`](../../docs/core_catalog/bindings/ui.lm2#L2285):**

  ```lm2
  ui\nuklear\nk_layout_space_rect_to_local(input_ctx input_bounds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:22800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22800)

  Источник: [nuklear.h:2768](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2768) · [nuklear.h:2782](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2782)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6f57cc3f1aa15671).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_layout_space_rect_to_local](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2782)

- [`ui\nk_layout_space_rect_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L2295)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_layout_space_rect_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L2295):**

  ```lm2
  ui\nuklear\nk_layout_space_rect_to_screen(input_ctx input_bounds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:22784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22784)

  Источник: [nuklear.h:2752](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2752) · [nuklear.h:2766](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2766)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d925e97217e6fa61).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_layout_space_rect_to_screen](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2766)

- [`ui\nk_rect`](../../docs/core_catalog/bindings/ui.lm2#L1666)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_rect`](../../docs/core_catalog/bindings/ui.lm2#L1666):**

  ```lm2
  ui\nuklear\nk_rect(input_x input_y input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:6723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6723)

  Источник: [nuklear.h:4056](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4056) · [calculator.c:5](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L5)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8f687397fc6da765).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4056)

- [`ui\nk_rect_pos`](../../docs/core_catalog/bindings/ui.lm2#L9382)

  **Форма вызова [`nk_rect_pos`](../../docs/core_catalog/bindings/ui.lm2#L9382):**

  ```lm2
  ui\nuklear\nk_rect_pos(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:6756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6756)

  Источник: [nuklear.h:4061](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4061) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f965509a36425859).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_rect_pos](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4061)

- [`ui\nk_rect_size`](../../docs/core_catalog/bindings/ui.lm2#L9387)

  **Форма вызова [`nk_rect_size`](../../docs/core_catalog/bindings/ui.lm2#L9387):**

  ```lm2
  ui\nuklear\nk_rect_size(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:6763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6763)

  Источник: [nuklear.h:4062](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4062) · [nuklear.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_95bf46e65626fbac).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_rect_size](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4062)

- [`ui\nk_recta`](../../docs/core_catalog/bindings/ui.lm2#L9449)

  **Форма вызова [`nk_recta`](../../docs/core_catalog/bindings/ui.lm2#L9449):**

  ```lm2
  ui\nuklear\nk_recta(input_pos input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:6741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6741)

  Источник: [nuklear.h:4058](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4058)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f6b5b004204bd5a1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_recta](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4058)

- [`ui\nk_recti`](../../docs/core_catalog/bindings/ui.lm2#L1767)

  **Форма вызова [`nk_recti`](../../docs/core_catalog/bindings/ui.lm2#L1767):**

  ```lm2
  ui\nuklear\nk_recti(input_x input_y input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:6731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6731)

  Источник: [nuklear.h:4057](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4057) · [nuklear.h:4057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4057)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_748af6d966dd51c9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_recti](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4057)

- [`ui\nk_rectiv`](../../docs/core_catalog/bindings/ui.lm2#L1099)

  **Форма вызова [`nk_rectiv`](../../docs/core_catalog/bindings/ui.lm2#L1099):**

  ```lm2
  ui\nuklear\nk_rectiv(input_xywh)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:6751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6751)

  Источник: [nuklear.h:4060](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4060) · [nuklear.h:4060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4060)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1dc61381afc91398).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_rectiv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4060)

- [`ui\nk_rectv`](../../docs/core_catalog/bindings/ui.lm2#L1044)

  **Форма вызова [`nk_rectv`](../../docs/core_catalog/bindings/ui.lm2#L1044):**

  ```lm2
  ui\nuklear\nk_rectv(input_xywh)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:6746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6746)

  Источник: [nuklear.h:4059](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4059) · [nuklear.h:4059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4059)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b3518efc05bd7e5e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_rectv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4059)

- [`ui\nk_triangle_from_direction`](../../docs/core_catalog/bindings/ui.lm2#L8122)

  **Форма вызова [`nk_triangle_from_direction`](../../docs/core_catalog/bindings/ui.lm2#L8122):**

  ```lm2
  ui\nuklear\nk_triangle_from_direction(input_result input_r input_pad_x input_pad_y input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:6831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6831)

  Источник: [nuklear.h:4048](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4048) · [nuklear.h:4048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4048)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e9b574c66e59db49).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_triangle_from_direction](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4048)

### Списки команд и выходные буферы

Команды собираются в буфер, который затем читает renderer.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`), `arg1` (`canvas`), `arg3` (`canvas`), `arg3` (`ctx`), `arg1` (`list`), `arg1` (`b`) | Контекст, список рисования или буфер команд для подготовки, перечисления и добавления команд. |
| `arg2` (`buffer`), `arg1` (`cmd`) | Buffer содержит готовые draw commands; begin/end задают границы обхода, next читает текущую cmd и возвращает следующую. |
| `arg2` (`config`), `cmds`, `vertices`, `elements`, `line_aa`, `shape_aa` | Setup получает конфигурацию и заранее созданные выходные буферы команд, вершин и индексов; line_aa/shape_aa задаёт сглаживание линий/фигур. |
| `userdata`, `arg3` (`cb`), `usr` | Push_userdata сохраняет handle в командах списка. Push_custom добавляет обработчик cb, который при отрисовке получает usr. |
| `id`, `rect`, `colorid`, `opt`, `color`, `arg2` (`r`), `rounding` | ID выбирает элемент или значок, rect/r — его область. Colorid выбирает цвет стиля Microui, color задаёт цвет напрямую; opt — параметры, rounding у rule — скругление концов. |

- [`ui\mu_draw_control_frame`](../../docs/core_catalog/bindings/ui.lm2#L415)

  **Форма вызова [`mu_draw_control_frame`](../../docs/core_catalog/bindings/ui.lm2#L415):**

  ```lm2
  ui\microui\mu_draw_control_frame(input_ctx input_id input_rect input_colorid input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-643)

  Источник: [microui.h:263](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L263) · [microui.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_9c527178352816c4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_draw_control_frame](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L263)

- [`ui\mu_draw_icon`](../../docs/core_catalog/bindings/ui.lm2#L353)

  **Форма вызова [`mu_draw_icon`](../../docs/core_catalog/bindings/ui.lm2#L353):**

  ```lm2
  ui\microui\mu_draw_icon(input_ctx input_id input_rect input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-507)

  Источник: [microui.h:253](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L253) · [microui.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_c87d5671af99e7ed).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_draw_icon](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L253)

- [`ui\nk__draw_begin`](../../docs/core_catalog/bindings/ui.lm2#L2229)

  Возвращает iterator command buffer рисования vertex для перебора command buffer рисования vertex.

  **Результат:** pointer команды рисования vertex, указывающий на первую команду внутри command buffer рисования vertex

  **Форма вызова [`nk__draw_begin`](../../docs/core_catalog/bindings/ui.lm2#L2229):**

  ```lm2
  ui\nuklear\nk__draw_begin(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:11173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-11173)

  Источник: [nuklear.h:1301](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1301) · [nuklear.h:1314](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1314)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0a5c906e0133d699).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk__draw_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1314)

- [`ui\nk__draw_end`](../../docs/core_catalog/bindings/ui.lm2#L2242)

  # # nk__draw_end

  **Результат:** команда рисования vertex в конце command buffer рисования vertex


  ```c
  const struct nk_draw_command* nk__draw_end(const struct nk_context *ctx, const struct nk_buffer *buf);
  ```



  parameter | Описание
  ------------|----------------------------------------------------------- pointer команды отрисовки vertex, указывающий на конец последней команды отрисовки vertex внутри command buffer отрисовки vertex

  **Форма вызова [`nk__draw_end`](../../docs/core_catalog/bindings/ui.lm2#L2242):**

  ```lm2
  ui\nuklear\nk__draw_end(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:11179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-11179)

  Источник: [nuklear.h:1316](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1316) · [nuklear.h:1333](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1333)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_090abb47290cb244).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk__draw_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1333)

- [`ui\nk__draw_list_begin`](../../docs/core_catalog/bindings/ui.lm2#L2416)

  рисунок

  **Форма вызова [`nk__draw_list_begin`](../../docs/core_catalog/bindings/ui.lm2#L2416):**

  ```lm2
  ui\nuklear\nk__draw_list_begin(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9903)

  Источник: [nuklear.h:5094](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5094) · [nuklear.h:5096](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5096)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c66e3e7d0f41a2f9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk__draw_list_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5096)

- [`ui\nk__draw_list_end`](../../docs/core_catalog/bindings/ui.lm2#L2424)

  **Форма вызова [`nk__draw_list_end`](../../docs/core_catalog/bindings/ui.lm2#L2424):**

  ```lm2
  ui\nuklear\nk__draw_list_end(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9919)

  Источник: [nuklear.h:5098](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5098) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fe1690feace5f35e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk__draw_list_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5098)

- [`ui\nk__draw_list_next`](../../docs/core_catalog/bindings/ui.lm2#L2401)

  **Форма вызова [`nk__draw_list_next`](../../docs/core_catalog/bindings/ui.lm2#L2401):**

  ```lm2
  ui\nuklear\nk__draw_list_next(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9939)

  Источник: [nuklear.h:5097](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5097) · [nuklear.h:5056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5056)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a4f45640f3264e72).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk__draw_list_next](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5097)

- [`ui\nk__draw_next`](../../docs/core_catalog/bindings/ui.lm2#L2384)

  # # nk__draw_next Увеличивает iterator buffer команды рисования vertex.

  **Результат:** pointer команды рисования vertex, указывающий на конец последней команды рисования vertex внутри command buffer рисования vertex

  **Форма вызова [`nk__draw_next`](../../docs/core_catalog/bindings/ui.lm2#L2384):**

  ```lm2
  ui\nuklear\nk__draw_next(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:11184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-11184)

  Источник: [nuklear.h:1335](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1335) · [nuklear.h:1352](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1352)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3dd132601429835f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk__draw_next](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1352)

- [`ui\nk_draw_list_init`](../../docs/core_catalog/bindings/ui.lm2#L9018)

  нарисовать список

  **Форма вызова [`nk_draw_list_init`](../../docs/core_catalog/bindings/ui.lm2#L9018):**

  ```lm2
  ui\nuklear\nk_draw_list_init(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9862)

  Источник: [nuklear.h:5090](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5090) · [nuklear.h:5091](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5091)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e7e11cfb4d43f71f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_init](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5091)

- [`ui\nk_draw_list_push_userdata`](../../docs/core_catalog/bindings/ui.lm2#L7179)

  **Форма вызова [`nk_draw_list_push_userdata`](../../docs/core_catalog/bindings/ui.lm2#L7179):**

  ```lm2
  ui\nuklear\nk_draw_list_push_userdata(input_arg1 input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10064)

  Источник: [nuklear.h:5129](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5129) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a8bcc23b4616dfcf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_push_userdata](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5129)

- [`ui\nk_draw_list_setup`](../../docs/core_catalog/bindings/ui.lm2#L7205)

  **Форма вызова [`nk_draw_list_setup`](../../docs/core_catalog/bindings/ui.lm2#L7205):**

  ```lm2
  ui\nuklear\nk_draw_list_setup(input_arg1 input_arg2 input_cmds input_vertices input_elements input_line_aa input_shape_aa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9875)

  Источник: [nuklear.h:5092](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5092) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_54b9e1f98a7038cd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_setup](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5092)

- [`ui\nk_push_custom`](../../docs/core_catalog/bindings/ui.lm2#L3309)

  **Форма вызова [`nk_push_custom`](../../docs/core_catalog/bindings/ui.lm2#L3309):**

  ```lm2
  ui\nuklear\nk_push_custom(input_arg1 input_arg2 input_arg3 input_usr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9788)

  Источник: [nuklear.h:4919](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4919) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0c98889bf49eb63f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_push_custom](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4919)

- [`ui\nk_rule_horizontal`](../../docs/core_catalog/bindings/ui.lm2#L6830)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_rule_horizontal`](../../docs/core_catalog/bindings/ui.lm2#L6830):**

  ```lm2
  ui\nuklear\nk_rule_horizontal(input_ctx input_color input_rounding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21450)

  Источник: [nuklear.h:2151](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2151) · [nuklear.h:2164](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2164)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b304b3cdf65b998a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_rule_horizontal](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2164)

- [`ui\nk_window_get_canvas`](../../docs/core_catalog/bindings/ui.lm2#L8534)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_window_get_canvas`](../../docs/core_catalog/bindings/ui.lm2#L8534):**

  ```lm2
  ui\nuklear\nk_window_get_canvas(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21168)

  Источник: [nuklear.h:1816](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1816) · [nuklear.h:1833](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1833)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_11c04f70d2b9ff7c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_get_canvas](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1833)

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

- [`ui\mu_draw_control_text`](../../docs/core_catalog/bindings/ui.lm2#L186)

  **Форма вызова [`mu_draw_control_text`](../../docs/core_catalog/bindings/ui.lm2#L186):**

  ```lm2
  ui\microui\mu_draw_control_text(input_ctx input_str input_rect input_colorid input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-652)

  Источник: [microui.h:264](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L264) · [microui.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_c5d789809e7c95ec).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_draw_control_text](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L264)

- [`ui\mu_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L372)

  **Форма вызова [`mu_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L372):**

  ```lm2
  ui\microui\mu_draw_text(input_ctx input_font input_str input_len input_pos input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-485)

  Источник: [microui.h:252](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L252) · [microui.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_0f5f7940de6338f7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_draw_text](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L252)

- [`ui\nk_contextual_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5456)

  **Форма вызова [`nk_contextual_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5456):**

  ```lm2
  ui\nuklear\nk_contextual_item_symbol_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21898)

  Источник: [nuklear.h:3830](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3830) · [nuklear.h:3830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3830)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d8b71a3df39fb06c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_contextual_item_symbol_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3830)

- [`ui\nk_contextual_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5378)

  **Форма вызова [`nk_contextual_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5378):**

  ```lm2
  ui\nuklear\nk_contextual_item_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21868)

  Источник: [nuklear.h:3831](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3831) · [nuklear.h:3831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3831)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_41b6475d87ad1fc8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_contextual_item_symbol_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3831)

- [`ui\nk_draw_list_add_text`](../../docs/core_catalog/bindings/ui.lm2#L7228)

  **Форма вызова [`nk_draw_list_add_text`](../../docs/core_catalog/bindings/ui.lm2#L7228):**

  ```lm2
  ui\nuklear\nk_draw_list_add_text(input_arg1 input_arg2 input_arg3 input_text input_len input_font_height input_arg7)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10981)

  Источник: [nuklear.h:5127](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5127) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_aa191de0c8f3aed1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_add_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5127)

- [`ui\nk_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L3243)

  **Форма вызова [`nk_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L3243):**

  ```lm2
  ui\nuklear\nk_draw_text(input_arg1 input_arg2 input_text input_len input_arg5 input_arg6 input_arg7)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9811)

  Источник: [nuklear.h:4917](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4917) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5a66c1a1c724fe5b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4917)

- [`ui\nk_link_text_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L4038)

  **Форма вызова [`nk_link_text_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L4038):**

  ```lm2
  ui\nuklear\nk_link_text_hover_underline(input_arg1 input_title input_len input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24566)

  Источник: [nuklear.h:3394](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3394) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1534efba5304cc11).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_link_text_hover_underline](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3394)

- [`ui\nk_link_text_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L4047)

  **Форма вызова [`nk_link_text_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L4047):**

  ```lm2
  ui\nuklear\nk_link_text_no_underline(input_arg1 input_title input_len input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24578)

  Источник: [nuklear.h:3396](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3396) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7c1a3190459d4c0a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_link_text_no_underline](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3396)

- [`ui\nk_link_text_underline`](../../docs/core_catalog/bindings/ui.lm2#L4066)

  **Форма вызова [`nk_link_text_underline`](../../docs/core_catalog/bindings/ui.lm2#L4066):**

  ```lm2
  ui\nuklear\nk_link_text_underline(input_arg1 input_title input_len input_align input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24549)

  Источник: [nuklear.h:3392](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3392) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2ae17296c103b0dc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_link_text_underline](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3392)

### Видимая область и прокрутка

Ограничение области и смещение прокрутки определяют видимую часть содержимого.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx` | Контекст, содержащий стек прямоугольников отсечения. Get читает вершину, pop снимает её. |
| `rect` | Новый входной прямоугольник для push_clip_rect. |

- [`ui\mu_get_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L735)

  **Форма вызова [`mu_get_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L735):**

  ```lm2
  ui\microui\mu_get_clip_rect(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-260)

  Источник: [microui.h:229](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_461d2d4ceb40b242).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_get_clip_rect](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L229)

- [`ui\mu_pop_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L802)

  **Форма вызова [`mu_pop_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L802):**

  ```lm2
  ui\microui\mu_pop_clip_rect(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-255)

  Источник: [microui.h:228](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_e40bc8f105fa114f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_pop_clip_rect](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L228)

- [`ui\mu_push_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L448)

  **Форма вызова [`mu_push_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L448):**

  ```lm2
  ui\microui\mu_push_clip_rect(input_ctx input_rect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-249)

  Источник: [microui.h:227](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L227) · [microui.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_df4e3077e5acb394).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_push_clip_rect](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L227)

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

- [`ui\nk_button_image`](../../docs/core_catalog/bindings/ui.lm2#L6902)

  **Форма вызова [`nk_button_image`](../../docs/core_catalog/bindings/ui.lm2#L6902):**

  ```lm2
  ui\nuklear\nk_button_image(input_arg1 input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:25513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25513)

  Источник: [nuklear.h:3409](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3409) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_669a3ac3f8f755da).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_button_image](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3409)

- [`ui\nk_button_image_label`](../../docs/core_catalog/bindings/ui.lm2#L7070)

  **Форма вызова [`nk_button_image_label`](../../docs/core_catalog/bindings/ui.lm2#L7070):**

  ```lm2
  ui\nuklear\nk_button_image_label(input_arg1 input_img input_arg3 input_text_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:25600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25600)

  Источник: [nuklear.h:3412](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3412) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d2ca9534610702bb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_button_image_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3412)

- [`ui\nk_button_image_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6465)

  **Форма вызова [`nk_button_image_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6465):**

  ```lm2
  ui\nuklear\nk_button_image_label_styled(input_arg1 input_arg2 input_img input_arg4 input_text_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:25605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25605)

  Источник: [nuklear.h:3420](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3420) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a53d326aed207009).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_button_image_label_styled](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3420)

- [`ui\nk_button_image_styled`](../../docs/core_catalog/bindings/ui.lm2#L6505)

  **Форма вызова [`nk_button_image_styled`](../../docs/core_catalog/bindings/ui.lm2#L6505):**

  ```lm2
  ui\nuklear\nk_button_image_styled(input_arg1 input_arg2 input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:25487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25487)

  Источник: [nuklear.h:3417](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3417) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_dd62c03b54494562).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_button_image_styled](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3417)

- [`ui\nk_button_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6971)

  **Форма вызова [`nk_button_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6971):**

  ```lm2
  ui\nuklear\nk_button_image_text(input_arg1 input_img input_arg3 input_arg4 input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:25595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25595)

  Источник: [nuklear.h:3413](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3413) · [nuklear.h:3413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3413)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0a79b53754dffbc6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_button_image_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3413)

- [`ui\nk_button_image_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6488)

  **Форма вызова [`nk_button_image_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6488):**

  ```lm2
  ui\nuklear\nk_button_image_text_styled(input_arg1 input_arg2 input_img input_arg4 input_arg5 input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:25567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25567)

  Источник: [nuklear.h:3421](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3421) · [nuklear.h:3421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3421)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f1ee757b274b5182).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_button_image_text_styled](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3421)

- [`ui\nk_button_symbol`](../../docs/core_catalog/bindings/ui.lm2#L5339)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_button_symbol`](../../docs/core_catalog/bindings/ui.lm2#L5339):**

  ```lm2
  ui\nuklear\nk_button_symbol(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:25480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25480)

  Источник: [nuklear.h:3408](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3408) · [overview.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_190b7df37937f621).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_button_symbol](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3408)

- [`ui\nk_button_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5481)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_button_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5481):**

  ```lm2
  ui\nuklear\nk_button_symbol_label(input_arg1 input_arg2 input_arg3 input_text_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:25555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25555)

  Источник: [nuklear.h:3410](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3410) · [overview.c:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6116f36634073d55).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_button_symbol_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3410)

- [`ui\nk_button_symbol_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6428)

  **Форма вызова [`nk_button_symbol_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6428):**

  ```lm2
  ui\nuklear\nk_button_symbol_label_styled(input_ctx input_style input_symbol input_title input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:25560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25560)

  Источник: [nuklear.h:3419](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3419) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_385de5a965399f1b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_button_symbol_label_styled](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3419)

- [`ui\nk_button_symbol_styled`](../../docs/core_catalog/bindings/ui.lm2#L6444)

  **Форма вызова [`nk_button_symbol_styled`](../../docs/core_catalog/bindings/ui.lm2#L6444):**

  ```lm2
  ui\nuklear\nk_button_symbol_styled(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:25455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25455)

  Источник: [nuklear.h:3416](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3416) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e27ea3ac1b836cde).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_button_symbol_styled](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3416)

- [`ui\nk_button_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5358)

  **Форма вызова [`nk_button_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5358):**

  ```lm2
  ui\nuklear\nk_button_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:25548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25548)

  Источник: [nuklear.h:3411](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3411) · [nuklear.h:3411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3411)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f84ab1d01417d6ac).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_button_symbol_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3411)

- [`ui\nk_button_symbol_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6409)

  **Форма вызова [`nk_button_symbol_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6409):**

  ```lm2
  ui\nuklear\nk_button_symbol_text_styled(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:25520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25520)

  Источник: [nuklear.h:3418](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3418) · [nuklear.h:3418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3418)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ac6fe29bf7bb8123).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_button_symbol_text_styled](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3418)

- [`ui\nk_combo_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L7141)

  **Форма вызова [`nk_combo_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L7141):**

  ```lm2
  ui\nuklear\nk_combo_begin_image(input_arg1 input_img input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:30786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30786)

  Источник: [nuklear.h:3809](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3809) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ea7cea38a829a87b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_combo_begin_image](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3809)

- [`ui\nk_combo_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L4878)

  **Форма вызова [`nk_combo_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L4878):**

  ```lm2
  ui\nuklear\nk_combo_begin_image_label(input_arg1 input_selected input_arg3 input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:30992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30992)

  Источник: [nuklear.h:3810](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3810) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d80b5d5560be332c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_combo_begin_image_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3810)

- [`ui\nk_combo_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L4362)

  **Форма вызова [`nk_combo_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L4362):**

  ```lm2
  ui\nuklear\nk_combo_begin_image_text(input_arg1 input_selected input_arg3 input_arg4 input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:30877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30877)

  Источник: [nuklear.h:3811](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3811) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0b24cd258c5fb79a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_combo_begin_image_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3811)

- [`ui\nk_combo_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L5534)

  **Форма вызова [`nk_combo_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L5534):**

  ```lm2
  ui\nuklear\nk_combo_begin_symbol(input_arg1 input_arg2 input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:30583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30583)

  Источник: [nuklear.h:3806](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3806) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fb415f2398271656).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_combo_begin_symbol](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3806)

- [`ui\nk_combo_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L3674)

  **Форма вызова [`nk_combo_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L3674):**

  ```lm2
  ui\nuklear\nk_combo_begin_symbol_label(input_arg1 input_selected input_arg3 input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:30986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30986)

  Источник: [nuklear.h:3807](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3807) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_674e8a21940c1e43).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_combo_begin_symbol_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3807)

- [`ui\nk_combo_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L3821)

  **Форма вызова [`nk_combo_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L3821):**

  ```lm2
  ui\nuklear\nk_combo_begin_symbol_text(input_arg1 input_selected input_arg3 input_arg4 input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:30679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30679)

  Источник: [nuklear.h:3808](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3808) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_33852513f11ea04c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_combo_begin_symbol_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3808)

- [`ui\nk_combo_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L7033)

  **Форма вызова [`nk_combo_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L7033):**

  ```lm2
  ui\nuklear\nk_combo_item_image_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:31014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31014)

  Источник: [nuklear.h:3814](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3814) · [nuklear.h:3814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3814)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_696855704329b567).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_combo_item_image_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3814)

- [`ui\nk_combo_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6922)

  **Форма вызова [`nk_combo_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6922):**

  ```lm2
  ui\nuklear\nk_combo_item_image_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:31008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31008)

  Источник: [nuklear.h:3815](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3815) · [nuklear.h:3815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3815)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ff7e9f3842714c00).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_combo_item_image_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3815)

- [`ui\nk_combo_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5447)

  **Форма вызова [`nk_combo_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5447):**

  ```lm2
  ui\nuklear\nk_combo_item_symbol_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:31026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31026)

  Источник: [nuklear.h:3816](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3816) · [nuklear.h:3816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3816)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ec0b7c1c7e97e77e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_combo_item_symbol_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3816)

- [`ui\nk_combo_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5368)

  **Форма вызова [`nk_combo_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5368):**

  ```lm2
  ui\nuklear\nk_combo_item_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:31020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31020)

  Источник: [nuklear.h:3817](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3817) · [nuklear.h:3817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3817)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_12e67b14eceeb38b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_combo_item_symbol_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3817)

- [`ui\nk_input_has_mouse_click_in_button_rect`](../../docs/core_catalog/bindings/ui.lm2#L2486)

  **Форма вызова [`nk_input_has_mouse_click_in_button_rect`](../../docs/core_catalog/bindings/ui.lm2#L2486):**

  ```lm2
  ui\nuklear\nk_input_has_mouse_click_in_button_rect(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18442)

  Источник: [nuklear.h:4962](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4962) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d5df41636853b6eb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_has_mouse_click_in_button_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4962)

- [`ui\nk_menu_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L4861)

  **Форма вызова [`nk_menu_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L4861):**

  ```lm2
  ui\nuklear\nk_menu_begin_image(input_arg1 input_arg2 input_arg3 input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:22093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22093)

  Источник: [nuklear.h:3862](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3862) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_28eecd3368adbfe7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_menu_begin_image](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3862)

- [`ui\nk_menu_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L4659)

  **Форма вызова [`nk_menu_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L4659):**

  ```lm2
  ui\nuklear\nk_menu_begin_image_label(input_arg1 input_arg2 input_align input_arg4 input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:22169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22169)

  Источник: [nuklear.h:3864](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3864) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_87e2c9e27229c15e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_menu_begin_image_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3864)

- [`ui\nk_menu_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L4183)

  **Форма вызова [`nk_menu_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L4183):**

  ```lm2
  ui\nuklear\nk_menu_begin_image_text(input_arg1 input_arg2 input_arg3 input_align input_arg5 input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:22143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22143)

  Источник: [nuklear.h:3863](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3863) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_939c584234419add).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_menu_begin_image_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3863)

- [`ui\nk_menu_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L3658)

  **Форма вызова [`nk_menu_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L3658):**

  ```lm2
  ui\nuklear\nk_menu_begin_symbol(input_arg1 input_arg2 input_arg3 input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:22118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22118)

  Источник: [nuklear.h:3865](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3865) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1cd4507be05780e6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_menu_begin_symbol](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3865)

- [`ui\nk_menu_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4573)

  **Форма вызова [`nk_menu_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4573):**

  ```lm2
  ui\nuklear\nk_menu_begin_symbol_label(input_arg1 input_arg2 input_align input_arg4 input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:22201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22201)

  Источник: [nuklear.h:3867](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3867) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_366f9f7bcf3ae631).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_menu_begin_symbol_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3867)

- [`ui\nk_menu_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4087)

  **Форма вызова [`nk_menu_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4087):**

  ```lm2
  ui\nuklear\nk_menu_begin_symbol_text(input_arg1 input_arg2 input_arg3 input_align input_arg5 input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:22175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22175)

  Источник: [nuklear.h:3866](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3866) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4d675b963e750088).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_menu_begin_symbol_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3866)

- [`ui\nk_menu_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L7053)

  **Форма вызова [`nk_menu_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L7053):**

  ```lm2
  ui\nuklear\nk_menu_item_image_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:22217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22217)

  Источник: [nuklear.h:3870](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3870) · [nuklear.h:3870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3870)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f96446b2f3315ba3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_menu_item_image_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3870)

- [`ui\nk_menu_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6952)

  **Форма вызова [`nk_menu_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6952):**

  ```lm2
  ui\nuklear\nk_menu_item_image_text(input_arg1 input_arg2 input_arg3 input_len input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:22223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22223)

  Источник: [nuklear.h:3871](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3871) · [nuklear.h:3871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3871)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_44dc2e0f494c05e5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_menu_item_image_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3871)

- [`ui\nk_menu_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5465)

  **Форма вызова [`nk_menu_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5465):**

  ```lm2
  ui\nuklear\nk_menu_item_symbol_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:22233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22233)

  Источник: [nuklear.h:3873](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3873) · [nuklear.h:3873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3873)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9d077bcb64a9a864).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_menu_item_symbol_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3873)

- [`ui\nk_menu_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5388)

  **Форма вызова [`nk_menu_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5388):**

  ```lm2
  ui\nuklear\nk_menu_item_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:22228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22228)

  Источник: [nuklear.h:3872](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3872) · [nuklear.h:3872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3872)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3307bd533382ecbf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_menu_item_symbol_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3872)

- [`ui\nk_select_image_label`](../../docs/core_catalog/bindings/ui.lm2#L7090)

  **Форма вызова [`nk_select_image_label`](../../docs/core_catalog/bindings/ui.lm2#L7090):**

  ```lm2
  ui\nuklear\nk_select_image_label(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:26362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26362)

  Источник: [nuklear.h:3468](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3468) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_bc7cd47094929870).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_select_image_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3468)

- [`ui\nk_select_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6993)

  **Форма вызова [`nk_select_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6993):**

  ```lm2
  ui\nuklear\nk_select_image_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:26367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26367)

  Источник: [nuklear.h:3469](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3469) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e21860d3cf741265).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_select_image_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3469)

- [`ui\nk_select_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5500)

  **Форма вызова [`nk_select_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5500):**

  ```lm2
  ui\nuklear\nk_select_symbol_label(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:26379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26379)

  Источник: [nuklear.h:3470](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3470) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8acc460ed6ad5bef).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_select_symbol_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3470)

- [`ui\nk_select_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5409)

  **Форма вызова [`nk_select_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5409):**

  ```lm2
  ui\nuklear\nk_select_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:26373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26373)

  Источник: [nuklear.h:3471](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3471) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_124fe27d38804293).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_select_symbol_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3471)

- [`ui\nk_selectable_image_label`](../../docs/core_catalog/bindings/ui.lm2#L7110)

  **Форма вызова [`nk_selectable_image_label`](../../docs/core_catalog/bindings/ui.lm2#L7110):**

  ```lm2
  ui\nuklear\nk_selectable_image_label(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:26353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26353)

  Источник: [nuklear.h:3461](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3461) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_38b4cb85e8ee2d69).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_selectable_image_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3461)

- [`ui\nk_selectable_image_text`](../../docs/core_catalog/bindings/ui.lm2#L7015)

  **Форма вызова [`nk_selectable_image_text`](../../docs/core_catalog/bindings/ui.lm2#L7015):**

  ```lm2
  ui\nuklear\nk_selectable_image_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:26281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26281)

  Источник: [nuklear.h:3462](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3462) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f01d4142f75808a6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_selectable_image_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3462)

- [`ui\nk_selectable_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5519)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_selectable_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5519):**

  ```lm2
  ui\nuklear\nk_selectable_symbol_label(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:26339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26339)

  Источник: [nuklear.h:3463](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3463) · [overview.c:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1122)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_72e0edde69be8ebb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_selectable_symbol_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3463)

- [`ui\nk_selectable_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5430)

  **Форма вызова [`nk_selectable_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5430):**

  ```lm2
  ui\nuklear\nk_selectable_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:26310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26310)

  Источник: [nuklear.h:3464](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3464) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a0a62d2beefa78e7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_selectable_symbol_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3464)

- [`ui\nk_tree_element_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5679)

  **Форма вызова [`nk_tree_element_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5679):**

  ```lm2
  ui\nuklear\nk_tree_element_image_push_hashed(input_arg1 input_arg2 input_arg3 input_title input_initial_state input_selected input_hash input_len input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:23357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23357)

  Источник: [nuklear.h:3285](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3285) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8c873117540aa331).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_tree_element_image_push_hashed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3285)

- [`ui\nk_tree_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5710)

  # # nk_tree_image_push_hashed Запуск свертываемого раздела UI с внутренним управлением состоянием с полным контролем над внутренним уникальным ID, используемым для хранения состояния ```c nk_bool nk_tree_image_push_hashed(struct nk_context*, enum nk_tree_type, struct nk_image, const char *title, enum nk_collapse_states initial_state, const char *hash, int len,int seed); ```.

  **Результат:** `true(1)`, если отображается и заполняется виджетами, или `false(0)` в противном случае.

  **Форма вызова [`nk_tree_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5710):**

  ```lm2
  ui\nuklear\nk_tree_image_push_hashed(input_arg1 input_arg2 input_arg3 input_title input_initial_state input_hash input_len input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:23200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23200)

  Источник: [nuklear.h:3196](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3196) · [nuklear.h:3217](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3217)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_79dac62e85860ae5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_tree_image_push_hashed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3217)

- [`ui\nk_tree_state_image_push`](../../docs/core_catalog/bindings/ui.lm2#L5651)

  # # nk_tree_state_image_push Запустить свертываемый раздел UI с изображением и заголовком метки и внешним управлением состоянием ```c nk_bool nk_tree_state_image_push(struct nk_context*, enum nk_tree_type, struct nk_image, const char *title, enum nk_collapse_states *state); ```

  **Результат:** `true(1)`, если отображается и заполняется виджетами, или `false(0)` в противном случае.

  **Форма вызова [`nk_tree_state_image_push`](../../docs/core_catalog/bindings/ui.lm2#L5651):**

  ```lm2
  ui\nuklear\nk_tree_state_image_push(input_arg1 input_arg2 input_arg3 input_title input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:23168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23168)

  Источник: [nuklear.h:3250](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3250) · [nuklear.h:3267](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3267)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1b34de6b30d66330).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_tree_state_image_push](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3267)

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

- [`ui\nk_contextual_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L7043)

  **Форма вызова [`nk_contextual_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L7043):**

  ```lm2
  ui\nuklear\nk_contextual_item_image_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21862)

  Источник: [nuklear.h:3828](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3828) · [nuklear.h:3828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3828)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d8ad3cca82ac1055).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_contextual_item_image_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3828)

- [`ui\nk_contextual_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6941)

  **Форма вызова [`nk_contextual_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6941):**

  ```lm2
  ui\nuklear\nk_contextual_item_image_text(input_arg1 input_arg2 input_arg3 input_len input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21832)

  Источник: [nuklear.h:3829](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3829) · [nuklear.h:3829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3829)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4c0f1d15c5b96306).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_contextual_item_image_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3829)

- [`ui\nk_draw_image`](../../docs/core_catalog/bindings/ui.lm2#L3343)

  разное

  **Форма вызова [`nk_draw_image`](../../docs/core_catalog/bindings/ui.lm2#L3343):**

  ```lm2
  ui\nuklear\nk_draw_image(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9688)

  Источник: [nuklear.h:4914](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4914) · [nuklear.h:4915](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4915)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b64894638a7f16a5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_image](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4915)

- [`ui\nk_draw_list_add_image`](../../docs/core_catalog/bindings/ui.lm2#L7314)

  разное

  **Форма вызова [`nk_draw_list_add_image`](../../docs/core_catalog/bindings/ui.lm2#L7314):**

  ```lm2
  ui\nuklear\nk_draw_list_add_image(input_arg1 input_texture input_rect input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10960)

  Источник: [nuklear.h:5125](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5125) · [nuklear.h:5126](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5126)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_98ced45ee9bfddb6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_add_image](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5126)

- [`ui\nk_draw_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L3325)

  **Форма вызова [`nk_draw_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L3325):**

  ```lm2
  ui\nuklear\nk_draw_nine_slice(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9711)

  Источник: [nuklear.h:4916](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4916) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_205f2a48aebfe093).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_nine_slice](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4916)

- [`ui\nk_image`](../../docs/core_catalog/bindings/ui.lm2#L6889)

  **Форма вызова [`nk_image`](../../docs/core_catalog/bindings/ui.lm2#L6889):**

  ```lm2
  ui\nuklear\nk_image(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24718)

  Источник: [nuklear.h:3364](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3364) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7e2746b8228d7724).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_image](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3364)

- [`ui\nk_image_color`](../../docs/core_catalog/bindings/ui.lm2#L7125)

  **Форма вызова [`nk_image_color`](../../docs/core_catalog/bindings/ui.lm2#L7125):**

  ```lm2
  ui\nuklear\nk_image_color(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24733)

  Источник: [nuklear.h:3365](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3365) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_27604de57003ef01).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_image_color](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3365)

- [`ui\nk_image_handle`](../../docs/core_catalog/bindings/ui.lm2#L8214)

  **Форма вызова [`nk_image_handle`](../../docs/core_catalog/bindings/ui.lm2#L8214):**

  ```lm2
  ui\nuklear\nk_image_handle(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24672)

  Источник: [nuklear.h:4023](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4023) · [nuklear.h:24672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L24672)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_08caa56742bf1d25).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_image_handle](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4023)

- [`ui\nk_image_id`](../../docs/core_catalog/bindings/ui.lm2#L1685)

  **Форма вызова [`nk_image_id`](../../docs/core_catalog/bindings/ui.lm2#L1685):**

  ```lm2
  ui\nuklear\nk_image_id(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24699)

  Источник: [nuklear.h:4025](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4025) · [nuklear.h:4025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4025)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3271304776b223c3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_image_id](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4025)

- [`ui\nk_image_is_subimage`](../../docs/core_catalog/bindings/ui.lm2#L8641)

  **Форма вызова [`nk_image_is_subimage`](../../docs/core_catalog/bindings/ui.lm2#L8641):**

  ```lm2
  ui\nuklear\nk_image_is_subimage(input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24712)

  Источник: [nuklear.h:4026](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4026) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_17d4d056724d1516).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_image_is_subimage](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4026)

- [`ui\nk_image_ptr`](../../docs/core_catalog/bindings/ui.lm2#L8354)

  **Форма вызова [`nk_image_ptr`](../../docs/core_catalog/bindings/ui.lm2#L8354):**

  ```lm2
  ui\nuklear\nk_image_ptr(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24685)

  Источник: [nuklear.h:4024](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4024) · [nuklear.h:4024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4024)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_06ec17d396adfa6e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_image_ptr](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4024)

- [`ui\nk_nine_slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L1979)

  **Форма вызова [`nk_nine_slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L1979):**

  ```lm2
  ui\nuklear\nk_nine_slice_handle(input_arg1 input_l input_t input_r input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24803)

  Источник: [nuklear.h:4035](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4035) · [nuklear.h:24803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L24803)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8cdbdba79b0aa8e2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_nine_slice_handle](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4035)

- [`ui\nk_nine_slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1921)

  **Форма вызова [`nk_nine_slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1921):**

  ```lm2
  ui\nuklear\nk_nine_slice_id(input_arg1 input_l input_t input_r input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24834)

  Источник: [nuklear.h:4037](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4037) · [nuklear.h:4037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4037)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_25e238c1d0646e3f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_nine_slice_id](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4037)

- [`ui\nk_nine_slice_is_sub9slice`](../../docs/core_catalog/bindings/ui.lm2#L8662)

  **Форма вызова [`nk_nine_slice_is_sub9slice`](../../docs/core_catalog/bindings/ui.lm2#L8662):**

  ```lm2
  ui\nuklear\nk_nine_slice_is_sub9slice(input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24849)

  Источник: [nuklear.h:4038](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4038) · [nuklear.h:4038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4038)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d1ccab77340b6ed6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_nine_slice_is_sub9slice](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4038)

- [`ui\nk_nine_slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L2051)

  **Форма вызова [`nk_nine_slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L2051):**

  ```lm2
  ui\nuklear\nk_nine_slice_ptr(input_arg1 input_l input_t input_r input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24818)

  Источник: [nuklear.h:4036](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4036) · [nuklear.h:4036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4036)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f2a6492509f7c39a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_nine_slice_ptr](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4036)

- [`ui\nk_style_item_image`](../../docs/core_catalog/bindings/ui.lm2#L9312)

  **Форма вызова [`nk_style_item_image`](../../docs/core_catalog/bindings/ui.lm2#L9312):**

  ```lm2
  ui\nuklear\nk_style_item_image(input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18774)

  Источник: [nuklear.h:5652](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5652) · [nuklear.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e719b6fb01b6302d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_style_item_image](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5652)

- [`ui\nk_style_item_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L9352)

  **Форма вызова [`nk_style_item_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L9352):**

  ```lm2
  ui\nuklear\nk_style_item_nine_slice(input_slice)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18782)

  Источник: [nuklear.h:5653](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5653) · [nuklear.h:5653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5653)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_423bf10fd737c163).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_style_item_nine_slice](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5653)

- [`ui\nk_sub9slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L2019)

  **Форма вызова [`nk_sub9slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L2019):**

  ```lm2
  ui\nuklear\nk_sub9slice_handle(input_arg1 input_w input_h input_sub_region input_l input_t input_r input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24788)

  Источник: [nuklear.h:4041](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4041) · [nuklear.h:24788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L24788)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_dd63ad3c000448be).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_sub9slice_handle](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4041)

- [`ui\nk_sub9slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1961)

  **Форма вызова [`nk_sub9slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1961):**

  ```lm2
  ui\nuklear\nk_sub9slice_id(input_arg1 input_w input_h input_sub_region input_l input_t input_r input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24773)

  Источник: [nuklear.h:4040](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4040) · [nuklear.h:4040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4040)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fc834d1e2a520f42).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_sub9slice_id](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4040)

- [`ui\nk_sub9slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L2091)

  **Форма вызова [`nk_sub9slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L2091):**

  ```lm2
  ui\nuklear\nk_sub9slice_ptr(input_arg1 input_w input_h input_sub_region input_l input_t input_r input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24758)

  Источник: [nuklear.h:4039](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4039) · [nuklear.h:4039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1010430f6eae0792).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_sub9slice_ptr](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4039)

- [`ui\nk_subimage_handle`](../../docs/core_catalog/bindings/ui.lm2#L1995)

  **Форма вызова [`nk_subimage_handle`](../../docs/core_catalog/bindings/ui.lm2#L1995):**

  ```lm2
  ui\nuklear\nk_subimage_handle(input_arg1 input_w input_h input_sub_region)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24659)

  Источник: [nuklear.h:4029](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4029) · [nuklear.h:24659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L24659)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6f01a5fe3f0b7fdb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_subimage_handle](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4029)

- [`ui\nk_subimage_id`](../../docs/core_catalog/bindings/ui.lm2#L1937)

  **Форма вызова [`nk_subimage_id`](../../docs/core_catalog/bindings/ui.lm2#L1937):**

  ```lm2
  ui\nuklear\nk_subimage_id(input_arg1 input_w input_h input_sub_region)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24646)

  Источник: [nuklear.h:4028](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4028) · [nuklear.h:4028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4028)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_43b53faa7d23ce6f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_subimage_id](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4028)

- [`ui\nk_subimage_ptr`](../../docs/core_catalog/bindings/ui.lm2#L2067)

  **Форма вызова [`nk_subimage_ptr`](../../docs/core_catalog/bindings/ui.lm2#L2067):**

  ```lm2
  ui\nuklear\nk_subimage_ptr(input_arg1 input_w input_h input_sub_region)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24633)

  Источник: [nuklear.h:4027](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4027) · [nuklear.h:4027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4027)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_873069c5c1a6dd91).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_subimage_ptr](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4027)

### Цвета и преобразования

Цветовые операции задают компоненты и преобразуют их между поддерживаемыми представлениями.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`list`), `rect`, `arg1` (`b`), `arg2` (`rect`) | Список рисования/буфер команд и прямоугольник для градиентной заливки. |
| `left`, `top`, `right`, `bottom` | Четыре цвета вершин: left — верхняя левая, top — верхняя правая, right — нижняя правая, bottom — нижняя левая. Между ними цвет интерполируется. |

- [`ui\nk_draw_list_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L7369)

  **Форма вызова [`nk_draw_list_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L7369):**

  ```lm2
  ui\nuklear\nk_draw_list_fill_rect_multi_color(input_arg1 input_rect input_left input_top input_right input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10834)

  Источник: [nuklear.h:5120](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5120) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5fdb33b1933aa75b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_fill_rect_multi_color](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5120)

- [`ui\nk_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L3377)

  **Форма вызова [`nk_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L3377):**

  ```lm2
  ui\nuklear\nk_fill_rect_multi_color(input_arg1 input_arg2 input_left input_top input_right input_bottom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9468)

  Источник: [nuklear.h:4908](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4908) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4a3a9444a318050c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_fill_rect_multi_color](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4908)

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

- [`ui\nk_draw_list_path_arc_to`](../../docs/core_catalog/bindings/ui.lm2#L7401)

  **Форма вызова [`nk_draw_list_path_arc_to`](../../docs/core_catalog/bindings/ui.lm2#L7401):**

  ```lm2
  ui\nuklear\nk_draw_list_path_arc_to(input_arg1 input_center input_radius input_a_min input_a_max input_segments)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10673)

  Источник: [nuklear.h:5104](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5104) · [nuklear.h:5104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5104)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b2dabd51689e566d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_path_arc_to](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5104)

- [`ui\nk_draw_list_path_arc_to_fast`](../../docs/core_catalog/bindings/ui.lm2#L7419)

  **Форма вызова [`nk_draw_list_path_arc_to_fast`](../../docs/core_catalog/bindings/ui.lm2#L7419):**

  ```lm2
  ui\nuklear\nk_draw_list_path_arc_to_fast(input_arg1 input_center input_radius input_a_min input_a_max)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10657)

  Источник: [nuklear.h:5103](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5103) · [nuklear.h:5103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5103)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1441c396c4e2cd6f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_path_arc_to_fast](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5103)

- [`ui\nk_draw_list_path_clear`](../../docs/core_catalog/bindings/ui.lm2#L9025)

  путь

  **Форма вызова [`nk_draw_list_path_clear`](../../docs/core_catalog/bindings/ui.lm2#L9025):**

  ```lm2
  ui\nuklear\nk_draw_list_path_clear(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10630)

  Источник: [nuklear.h:5100](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5100) · [nuklear.h:5101](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5101)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5ffcdcdfae5c0a2c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_path_clear](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5101)

- [`ui\nk_draw_list_path_curve_to`](../../docs/core_catalog/bindings/ui.lm2#L7572)

  **Форма вызова [`nk_draw_list_path_curve_to`](../../docs/core_catalog/bindings/ui.lm2#L7572):**

  ```lm2
  ui\nuklear\nk_draw_list_path_curve_to(input_arg1 input_p2 input_p3 input_p4 input_num_segments)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10741)

  Источник: [nuklear.h:5106](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5106) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5b436af724cbeead).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_path_curve_to](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5106)

- [`ui\nk_draw_list_path_fill`](../../docs/core_catalog/bindings/ui.lm2#L7280)

  **Форма вызова [`nk_draw_list_path_fill`](../../docs/core_catalog/bindings/ui.lm2#L7280):**

  ```lm2
  ui\nuklear\nk_draw_list_path_fill(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10768)

  Источник: [nuklear.h:5107](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5107) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_244679a958cdd273).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_path_fill](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5107)

- [`ui\nk_draw_list_path_line_to`](../../docs/core_catalog/bindings/ui.lm2#L7381)

  **Форма вызова [`nk_draw_list_path_line_to`](../../docs/core_catalog/bindings/ui.lm2#L7381):**

  ```lm2
  ui\nuklear\nk_draw_list_path_line_to(input_arg1 input_pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10639)

  Источник: [nuklear.h:5102](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5102) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_51969d82314c1918).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_path_line_to](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5102)

- [`ui\nk_draw_list_path_rect_to`](../../docs/core_catalog/bindings/ui.lm2#L7473)

  **Форма вызова [`nk_draw_list_path_rect_to`](../../docs/core_catalog/bindings/ui.lm2#L7473):**

  ```lm2
  ui\nuklear\nk_draw_list_path_rect_to(input_arg1 input_a input_b input_rounding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10718)

  Источник: [nuklear.h:5105](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5105) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_42a852fd937b7663).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_path_rect_to](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5105)

- [`ui\nk_draw_list_path_stroke`](../../docs/core_catalog/bindings/ui.lm2#L7296)

  **Форма вызова [`nk_draw_list_path_stroke`](../../docs/core_catalog/bindings/ui.lm2#L7296):**

  ```lm2
  ui\nuklear\nk_draw_list_path_stroke(input_arg1 input_arg2 input_closed input_thickness)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10778)

  Источник: [nuklear.h:5108](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5108) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4d7ca9c192f3188e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_path_stroke](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5108)

- [`ui\nk_draw_list_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L7457)

  **Форма вызова [`nk_draw_list_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L7457):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_circle(input_arg1 input_center input_radius input_arg4 input_segs input_thickness)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10901)

  Источник: [nuklear.h:5114](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5114) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8afd9f7819a233bc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_stroke_circle](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5114)

- [`ui\nk_draw_list_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L7515)

  **Форма вызова [`nk_draw_list_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L7515):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_curve(input_arg1 input_p0 input_cp0 input_cp1 input_p1 input_arg6 input_segments input_thickness)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10912)

  Источник: [nuklear.h:5115](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5115) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2f1f161555e7ba62).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_stroke_curve](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5115)

- [`ui\nk_draw_list_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L7554)

  инсульт

  **Форма вызова [`nk_draw_list_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L7554):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_line(input_arg1 input_a input_b input_arg4 input_thickness)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10790)

  Источник: [nuklear.h:5110](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5110) · [nuklear.h:5111](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5111)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ee4be610d33fd9c6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_stroke_line](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5111)

- [`ui\nk_draw_list_stroke_poly_line`](../../docs/core_catalog/bindings/ui.lm2#L7268)

  **Форма вызова [`nk_draw_list_stroke_poly_line`](../../docs/core_catalog/bindings/ui.lm2#L7268):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_poly_line(input_arg1 input_pnts input_cnt input_arg4 input_arg5 input_thickness input_arg7)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10267)

  Источник: [nuklear.h:5116](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5116) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8f2e5e854d9afc3c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_stroke_poly_line](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5116)

- [`ui\nk_draw_list_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L7349)

  **Форма вызова [`nk_draw_list_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L7349):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_rect(input_arg1 input_rect input_arg3 input_rounding input_thickness)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10820)

  Источник: [nuklear.h:5112](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5112) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e5acf309d69f19cd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_stroke_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5112)

- [`ui\nk_draw_list_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L7535)

  **Форма вызова [`nk_draw_list_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L7535):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_triangle(input_arg1 input_a input_b input_c input_arg5 input_thickness)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:10879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-10879)

  Источник: [nuklear.h:5113](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5113) · [nuklear.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7727dc5186dc1583).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_draw_list_stroke_triangle](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5113)

- [`ui\nk_fill_arc`](../../docs/core_catalog/bindings/ui.lm2#L3186)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_fill_arc`](../../docs/core_catalog/bindings/ui.lm2#L3186):**

  ```lm2
  ui\nuklear\nk_fill_arc(input_arg1 input_cx input_cy input_radius input_a_min input_a_max input_arg7)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9554)

  Источник: [nuklear.h:4910](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4910) · [canvas.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7e4d93b599a365c4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_fill_arc](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4910)

- [`ui\nk_link_label_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L4511)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_link_label_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L4511):**

  ```lm2
  ui\nuklear\nk_link_label_hover_underline(input_arg1 input_title input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24572)

  Источник: [nuklear.h:3395](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3395) · [overview.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5764aa74f3f74a67).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_link_label_hover_underline](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3395)

- [`ui\nk_link_label_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L4519)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_link_label_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L4519):**

  ```lm2
  ui\nuklear\nk_link_label_no_underline(input_arg1 input_title input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24584)

  Источник: [nuklear.h:3397](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3397) · [overview.c:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d1db771203565e44).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_link_label_no_underline](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3397)

- [`ui\nk_link_label_underline`](../../docs/core_catalog/bindings/ui.lm2#L4554)

  **Форма вызова [`nk_link_label_underline`](../../docs/core_catalog/bindings/ui.lm2#L4554):**

  ```lm2
  ui\nuklear\nk_link_label_underline(input_arg1 input_title input_align input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24560)

  Источник: [nuklear.h:3393](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3393) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4f7e58ba110b7285).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_link_label_underline](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3393)

- [`ui\nk_stroke_arc`](../../docs/core_catalog/bindings/ui.lm2#L3141)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_stroke_arc`](../../docs/core_catalog/bindings/ui.lm2#L3141):**

  ```lm2
  ui\nuklear\nk_stroke_arc(input_arg1 input_cx input_cy input_radius input_a_min input_a_max input_line_thickness input_arg8)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9537)

  Источник: [nuklear.h:4901](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4901) · [canvas.c:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d3c679e961c12238).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_stroke_arc](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4901)

- [`ui\nk_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L3277)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L3277):**

  ```lm2
  ui\nuklear\nk_stroke_circle(input_arg1 input_arg2 input_line_thickness input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9494)

  Источник: [nuklear.h:4900](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4900) · [canvas.c:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1d111926d79208b5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_stroke_circle](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4900)

- [`ui\nk_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L3091)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L3091):**

  ```lm2
  ui\nuklear\nk_stroke_curve(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_line_thickness input_arg11)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9399)

  Источник: [nuklear.h:4898](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4898) · [canvas.c:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fa323dbe1b99d4d3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_stroke_curve](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4898)

- [`ui\nk_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L3208)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L3208):**

  ```lm2
  ui\nuklear\nk_stroke_line(input_b input_x0 input_y0 input_x1 input_y1 input_line_thickness input_arg7)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9382)

  Источник: [nuklear.h:4896](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4896) · [nuklear.h:4897](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4897)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_26b2098bee7a2825).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_stroke_line](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4897)

- [`ui\nk_stroke_polygon`](../../docs/core_catalog/bindings/ui.lm2#L3028)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_stroke_polygon`](../../docs/core_catalog/bindings/ui.lm2#L3028):**

  ```lm2
  ui\nuklear\nk_stroke_polygon(input_arg1 input_points input_point_count input_line_thickness input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9625)

  Источник: [nuklear.h:4904](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4904) · [canvas.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_24bddefac7ef9efc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_stroke_polygon](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4904)

- [`ui\nk_stroke_polyline`](../../docs/core_catalog/bindings/ui.lm2#L3045)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_stroke_polyline`](../../docs/core_catalog/bindings/ui.lm2#L3045):**

  ```lm2
  ui\nuklear\nk_stroke_polyline(input_arg1 input_points input_point_count input_line_thickness input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9667)

  Источник: [nuklear.h:4903](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4903) · [canvas.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a99f35f7d3c95415).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_stroke_polyline](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4903)

- [`ui\nk_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L3261)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L3261):**

  ```lm2
  ui\nuklear\nk_stroke_rect(input_arg1 input_arg2 input_rounding input_line_thickness input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9422)

  Источник: [nuklear.h:4899](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4899) · [canvas.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4a98783847176bc7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_stroke_rect](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4899)

- [`ui\nk_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L3117)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L3117):**

  ```lm2
  ui\nuklear\nk_stroke_triangle(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_line_thichness input_arg9)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:9571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9571)

  Источник: [nuklear.h:4902](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4902) · [canvas.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6e16fc3c75d88581).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_stroke_triangle](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4902)

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
