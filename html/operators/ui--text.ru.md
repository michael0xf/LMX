# Текст, шрифты и редактирование

Текст, шрифты и редактирование — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Вывод текста использует выбранный шрифт и его метрики, а редактирование хранит ещё позицию курсора, выделение и историю изменений. UTF-8-функции переводят байты в символы и обратно; измерение текста определяет место для его вывода.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L9) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L925) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

<a id="purpose-text"></a>
## Текст, шрифты и редактирование

### Редактирование и выделение

Состояние редактора удерживает текст, позицию курсора, выделение и действия изменения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст, в который передаётся текстовый ввод или в котором размещается редактор. |
| `text`, `regexp` | Mu_input_text получает входной текст; nk_strfilter сопоставляет text с шаблоном regexp. |
| `buf`, `bufsz`, `opt`, `id`, `r` | Microui читает и обновляет buf ёмкостью bufsz байтов; id/r задают редактор и его прямоугольник, opt — параметры. |
| `arg2` (`flags`), `arg3` (`edit`), `arg4` (`filter`), `flags`, `arg6` (`filter`), `arg5` (`filter`) | Flags задаёт режим редактора; filter допускает или отклоняет вводимые кодовые точки. Edit — сохраняемое состояние редактора. |
| `buffer` (`memory`), `len`, `max`, `buffer` | Edit_string читает и обновляет текстовый буфер: len — текущая длина в байтах через указатель, max — ёмкость. Zero_terminated использует завершающий NUL вместо отдельного len. |
| `arg1` (`box`), `unicode` | Filter-функции читают состояние редактора box и проверяемую кодовую точку unicode. |
| `arg1` (`state`), `arg2` (`alloc`), `size`, `memory` | State хранит текст, выделение и историю отмены изменений. Init получает средство выделения памяти и начальную ёмкость size в байтах; init_fixed использует внешнюю memory этой ёмкости. |
| `where`, `len` | Textedit_delete удаляет len кодовых точек начиная с позиции where. |
| `arg2` (`ctext`), `len` | Paste заменяет выделение текстом ctext. В поставляемой реализации len используется и как число байтов при nk_utf_len, и как число кодовых точек при вставке; для ASCII эти величины совпадают. Для произвольного UTF-8 эту функцию нельзя считать имеющей согласованный договор длины. |
| `arg2` (`text`), `total_len` | Textedit_text принимает UTF-8 текст длиной total_len байтов и пропускает его через установленный фильтр. |

- [`ui\mu_input_text`](../../docs/core_catalog/bindings/ui.lm2#L85)

  **Форма вызова [`mu_input_text`](../../docs/core_catalog/bindings/ui.lm2#L85):**

  ```lm2
  ui\microui\mu_input_text(input_ctx input_text)
  ```

  **Реализация C:** [microui.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-415)

  Источник: [microui.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-245) · [Адаптер LMX: ui.lm2:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_9337684adb90e6e7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:245 (microui: mu_input_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-245) · [Адаптер LMX: ui.lm2:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-79)

- [`ui\mu_textbox_ex`](../../docs/core_catalog/bindings/ui.lm2#L488)

  **Форма вызова [`mu_textbox_ex`](../../docs/core_catalog/bindings/ui.lm2#L488):**

  ```lm2
  ui\microui\mu_textbox_ex(input_ctx input_buf input_bufsz input_opt)
  ```

  **Реализация C:** [microui.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-845)

  Источник: [microui.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-282) · [Адаптер LMX: ui.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-478) · [microui.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-282) · [Адаптер LMX: ui.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-478)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_e01993f4208da50f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:282 (microui: mu_textbox_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-282) · [Адаптер LMX: ui.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-478)

- [`ui\mu_textbox_raw`](../../docs/core_catalog/bindings/ui.lm2#L508)

  **Форма вызова [`mu_textbox_raw`](../../docs/core_catalog/bindings/ui.lm2#L508):**

  ```lm2
  ui\microui\mu_textbox_raw(input_ctx input_buf input_bufsz input_id input_r input_opt)
  ```

  **Реализация C:** [microui.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-772)

  Источник: [microui.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-281) · [Адаптер LMX: ui.lm2:493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-493) · [microui.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-281) · [Адаптер LMX: ui.lm2:493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-493)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_0a03f7d932efd4b6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:281 (microui: mu_textbox_raw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-281) · [Адаптер LMX: ui.lm2:493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-493)

- [`ui\nk_edit_buffer`](../../docs/core_catalog/bindings/ui.lm2#L5761)

  **Форма вызова [`nk_edit_buffer`](../../docs/core_catalog/bindings/ui.lm2#L5761):**

  ```lm2
  ui\nuklear\nk_edit_buffer(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:29167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29167) · [Адаптер LMX: ui.lm2:5748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5748)

  Источник: [nuklear.h:3758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3758) · [Адаптер LMX: ui.lm2:5748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5748) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5748)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d2ba97851c86a56d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3758 (nuklear: nk_edit_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3758) · [Адаптер LMX: ui.lm2:5748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5748)

- [`ui\nk_edit_focus`](../../docs/core_catalog/bindings/ui.lm2#L5687)

  **Форма вызова [`nk_edit_focus`](../../docs/core_catalog/bindings/ui.lm2#L5687):**

  ```lm2
  ui\nuklear\nk_edit_focus(input_arg1 input_flags)
  ```

  **Реализация в заголовке:** [nuklear.h:29082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29082) · [Адаптер LMX: ui.lm2:5680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5680)

  Источник: [nuklear.h:3759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3759) · [Адаптер LMX: ui.lm2:5680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5680) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5680)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a9757643aafe22a2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3759 (nuklear: nk_edit_focus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3759) · [Адаптер LMX: ui.lm2:5680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5680)

- [`ui\nk_edit_string`](../../docs/core_catalog/bindings/ui.lm2#L5743)

  **Фрагмент исходного примера:**

  ```c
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
      if (i >= 12 && i < 15) {
          if (i > 12) continue;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_edit_string`](../../docs/core_catalog/bindings/ui.lm2#L5743):**

  ```lm2
  ui\nuklear\nk_edit_string(input_arg1 input_arg2 input_buffer input_len input_max input_arg6)
  ```

  **Реализация в заголовке:** [nuklear.h:29111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29111) · [Адаптер LMX: ui.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5727)

  Источник: [nuklear.h:3756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3756) · [Адаптер LMX: ui.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5727) · [calculator.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcalculator.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_26512761ebaef3bb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3756 (nuklear: nk_edit_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3756) · [Адаптер LMX: ui.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5727)

- [`ui\nk_edit_string_zero_terminated`](../../docs/core_catalog/bindings/ui.lm2#L5722)

  **Фрагмент исходного примера:**

  ```c
  }
  nk_layout_row_dynamic(ctx, 1, 1);
  nk_rule_horizontal(ctx, nk_white, nk_true);
  nk_layout_row_dynamic(ctx, 30, 2);
  nk_label(ctx, "custom tooltip text:", NK_TEXT_LEFT);
  nk_edit_string_zero_terminated(ctx, NK_EDIT_SIMPLE, text_buf, sizeof(text_buf), nk_filter_default);
  nk_layout_row_dynamic(ctx, 30, 1);
  cur_pos = nk_combo(ctx, tooltip_positions, NK_LEN(tooltip_positions), cur_pos, 25, nk_vec2(200, 200));


  nk_layout_row_dynamic(ctx, 30, 2);
  nk_label(ctx, "custom tooltip offset", NK_TEXT_LEFT);
  nk_property_float(ctx, "#x", -100.0f, &offset.x, 100.0f, 5.0f, 0.5f);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_edit_string_zero_terminated`](../../docs/core_catalog/bindings/ui.lm2#L5722):**

  ```lm2
  ui\nuklear\nk_edit_string_zero_terminated(input_arg1 input_arg2 input_buffer input_max input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:29230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29230) · [Адаптер LMX: ui.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5708)

  Источник: [nuklear.h:3757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3757) · [Адаптер LMX: ui.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5708) · [overview.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-962)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5a2d24e97efbe45b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3757 (nuklear: nk_edit_string_zero_terminated)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3757) · [Адаптер LMX: ui.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5708)

- [`ui\nk_edit_unfocus`](../../docs/core_catalog/bindings/ui.lm2#L8451)

  **Форма вызова [`nk_edit_unfocus`](../../docs/core_catalog/bindings/ui.lm2#L8451):**

  ```lm2
  ui\nuklear\nk_edit_unfocus(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:29099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29099) · [Адаптер LMX: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8410)

  Источник: [nuklear.h:3760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3760) · [Адаптер LMX: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8410) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8410)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6ec0df1ca23506cd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3760 (nuklear: nk_edit_unfocus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3760) · [Адаптер LMX: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8410)

- [`ui\nk_filter_ascii`](../../docs/core_catalog/bindings/ui.lm2#L2400)

  **Форма вызова [`nk_filter_ascii`](../../docs/core_catalog/bindings/ui.lm2#L2400):**

  ```lm2
  ui\nuklear\nk_filter_ascii(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28420) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

  Источник: [nuklear.h:4623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4623) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_35acb85a2aa07290).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4623 (nuklear: nk_filter_ascii)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4623) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

- [`ui\nk_filter_binary`](../../docs/core_catalog/bindings/ui.lm2#L2407)

  **Форма вызова [`nk_filter_binary`](../../docs/core_catalog/bindings/ui.lm2#L2407):**

  ```lm2
  ui\nuklear\nk_filter_binary(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28461) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

  Источник: [nuklear.h:4628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4628) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ffcd70ada3b45eba).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4628 (nuklear: nk_filter_binary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4628) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

- [`ui\nk_filter_decimal`](../../docs/core_catalog/bindings/ui.lm2#L2414)

  **Форма вызова [`nk_filter_decimal`](../../docs/core_catalog/bindings/ui.lm2#L2414):**

  ```lm2
  ui\nuklear\nk_filter_decimal(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28435) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

  Источник: [nuklear.h:4625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4625) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8820e8d8ced66def).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4625 (nuklear: nk_filter_decimal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4625) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

- [`ui\nk_filter_default`](../../docs/core_catalog/bindings/ui.lm2#L2422)

  function фильтра

  **Форма вызова [`nk_filter_default`](../../docs/core_catalog/bindings/ui.lm2#L2422):**

  ```lm2
  ui\nuklear\nk_filter_default(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28413) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

  Источник: [nuklear.h:4621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4621) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392) · [nuklear.h:4622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4622) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1da694699efe3bde).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4622 (nuklear: nk_filter_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4622) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

- [`ui\nk_filter_float`](../../docs/core_catalog/bindings/ui.lm2#L2429)

  **Форма вызова [`nk_filter_float`](../../docs/core_catalog/bindings/ui.lm2#L2429):**

  ```lm2
  ui\nuklear\nk_filter_float(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28427) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

  Источник: [nuklear.h:4624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4624) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b5f6b15bd2ddf281).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4624 (nuklear: nk_filter_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4624) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

- [`ui\nk_filter_hex`](../../docs/core_catalog/bindings/ui.lm2#L2436)

  **Форма вызова [`nk_filter_hex`](../../docs/core_catalog/bindings/ui.lm2#L2436):**

  ```lm2
  ui\nuklear\nk_filter_hex(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28443) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

  Источник: [nuklear.h:4626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4626) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_97472ab0156ec510).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4626 (nuklear: nk_filter_hex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4626) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

- [`ui\nk_filter_oct`](../../docs/core_catalog/bindings/ui.lm2#L2443)

  **Форма вызова [`nk_filter_oct`](../../docs/core_catalog/bindings/ui.lm2#L2443):**

  ```lm2
  ui\nuklear\nk_filter_oct(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28453) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

  Источник: [nuklear.h:4627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4627) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d96ecb81144363cc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4627 (nuklear: nk_filter_oct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4627) · [Адаптер LMX: ui.lm2:2392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2392)

- [`ui\nk_strfilter`](../../docs/core_catalog/bindings/ui.lm2#L979)

  **Форма вызова [`nk_strfilter`](../../docs/core_catalog/bindings/ui.lm2#L979):**

  ```lm2
  ui\nuklear\nk_strfilter(input_text input_regexp)
  ```

  **Реализация в заголовке:** [nuklear.h:7170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7170) · [Адаптер LMX: ui.lm2:973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-973)

  Источник: [nuklear.h:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4078) · [Адаптер LMX: ui.lm2:973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-973) · [nuklear.h:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4078) · [Адаптер LMX: ui.lm2:973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-973)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8f8423aaa10bef36).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4078 (nuklear: nk_strfilter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4078) · [Адаптер LMX: ui.lm2:973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-973)

- [`ui\nk_textedit_cut`](../../docs/core_catalog/bindings/ui.lm2#L8734)

  **Форма вызова [`nk_textedit_cut`](../../docs/core_catalog/bindings/ui.lm2#L8734):**

  ```lm2
  ui\nuklear\nk_textedit_cut(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:27697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27697) · [Адаптер LMX: ui.lm2:8728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8728)

  Источник: [nuklear.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4641) · [Адаптер LMX: ui.lm2:8728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8728) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:8728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8728)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7459266e6222238e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4641 (nuklear: nk_textedit_cut)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4641) · [Адаптер LMX: ui.lm2:8728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8728)

- [`ui\nk_textedit_delete`](../../docs/core_catalog/bindings/ui.lm2#L7663)

  **Форма вызова [`nk_textedit_delete`](../../docs/core_catalog/bindings/ui.lm2#L7663):**

  ```lm2
  ui\nuklear\nk_textedit_delete(input_arg1 input_where input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:27584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27584) · [Адаптер LMX: ui.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7655)

  Источник: [nuklear.h:4638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4638) · [Адаптер LMX: ui.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7655) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7655)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_27c184e6037e4752).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4638 (nuklear: nk_textedit_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4638) · [Адаптер LMX: ui.lm2:7655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7655)

- [`ui\nk_textedit_delete_selection`](../../docs/core_catalog/bindings/ui.lm2#L8743)

  **Форма вызова [`nk_textedit_delete_selection`](../../docs/core_catalog/bindings/ui.lm2#L8743):**

  ```lm2
  ui\nuklear\nk_textedit_delete_selection(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:27592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27592) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

  Источник: [nuklear.h:4639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4639) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6a3c12cecb190f31).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4639 (nuklear: nk_textedit_delete_selection)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4639) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

- [`ui\nk_textedit_free`](../../docs/core_catalog/bindings/ui.lm2#L8749)

  **Форма вызова [`nk_textedit_free`](../../docs/core_catalog/bindings/ui.lm2#L8749):**

  ```lm2
  ui\nuklear\nk_textedit_free(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:28396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28396) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

  Источник: [nuklear.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4636) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_291d19503322b363).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4636 (nuklear: nk_textedit_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4636) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

- [`ui\nk_textedit_init`](../../docs/core_catalog/bindings/ui.lm2#L7692)

  **Форма вызова [`nk_textedit_init`](../../docs/core_catalog/bindings/ui.lm2#L7692):**

  ```lm2
  ui\nuklear\nk_textedit_init(input_arg1 input_arg2 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:28368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28368) · [Адаптер LMX: ui.lm2:7682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7682)

  Источник: [nuklear.h:4634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4634) · [Адаптер LMX: ui.lm2:7682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7682) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:7682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7682)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ce9959ff7819d8ef).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4634 (nuklear: nk_textedit_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4634) · [Адаптер LMX: ui.lm2:7682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7682)

- [`ui\nk_textedit_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8756)

  текстовый редактор

  **Форма вызова [`nk_textedit_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8756):**

  ```lm2
  ui\nuklear\nk_textedit_init_default(input_arg1)
  ```

  <a id="worked-capi_7cf94e8ea44d964d"></a>
  **Пример на LMX · `nk_textedit_init_default`**

  Вызовем `nk_textedit_init_default` только при изменении настроек.

  ```lm2
  if: settingsChanged
      ui\nuklear\nk_textedit_init_default(inputStructNkTextEdit1)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация в заголовке:** [nuklear.h:28379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28379) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

  Источник: [nuklear.h:4630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4630) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738) · [nuklear.h:4632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4632) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7cf94e8ea44d964d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4632 (nuklear: nk_textedit_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4632) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

- [`ui\nk_textedit_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7677)

  **Форма вызова [`nk_textedit_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7677):**

  ```lm2
  ui\nuklear\nk_textedit_init_fixed(input_arg1 input_memory input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:28358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28358) · [Адаптер LMX: ui.lm2:7668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7668)

  Источник: [nuklear.h:4635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4635) · [Адаптер LMX: ui.lm2:7668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7668) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:7668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7668)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f7938f3c7cf151cb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4635 (nuklear: nk_textedit_init_fixed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4635) · [Адаптер LMX: ui.lm2:7668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7668)

- [`ui\nk_textedit_paste`](../../docs/core_catalog/bindings/ui.lm2#L7637)

  **Форма вызова [`nk_textedit_paste`](../../docs/core_catalog/bindings/ui.lm2#L7637):**

  ```lm2
  ui\nuklear\nk_textedit_paste(input_arg1 input_arg2 input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:27710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27710) · [Адаптер LMX: ui.lm2:7627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7627)

  Источник: [nuklear.h:4642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4642) · [Адаптер LMX: ui.lm2:7627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7627) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:7627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7627)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a87f1069cd500e57).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4642 (nuklear: nk_textedit_paste)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4642) · [Адаптер LMX: ui.lm2:7627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7627)

- [`ui\nk_textedit_redo`](../../docs/core_catalog/bindings/ui.lm2#L8762)

  **Форма вызова [`nk_textedit_redo`](../../docs/core_catalog/bindings/ui.lm2#L8762):**

  ```lm2
  ui\nuklear\nk_textedit_redo(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:28263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28263) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

  Источник: [nuklear.h:4644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4644) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_96817f3ca103294e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4644 (nuklear: nk_textedit_redo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4644) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

- [`ui\nk_textedit_select_all`](../../docs/core_catalog/bindings/ui.lm2#L8768)

  **Форма вызова [`nk_textedit_select_all`](../../docs/core_catalog/bindings/ui.lm2#L8768):**

  ```lm2
  ui\nuklear\nk_textedit_select_all(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:28389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28389) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

  Источник: [nuklear.h:4640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4640) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_701196cbfd3ace0e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4640 (nuklear: nk_textedit_select_all)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4640) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

- [`ui\nk_textedit_text`](../../docs/core_catalog/bindings/ui.lm2#L7650)

  **Форма вызова [`nk_textedit_text`](../../docs/core_catalog/bindings/ui.lm2#L7650):**

  ```lm2
  ui\nuklear\nk_textedit_text(input_arg1 input_arg2 input_total_len)
  ```

  **Реализация в заголовке:** [nuklear.h:27735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27735) · [Адаптер LMX: ui.lm2:7641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7641)

  Источник: [nuklear.h:4637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4637) · [Адаптер LMX: ui.lm2:7641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7641) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:7641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7641)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0c53efc7a041b69c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4637 (nuklear: nk_textedit_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4637) · [Адаптер LMX: ui.lm2:7641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7641)

- [`ui\nk_textedit_undo`](../../docs/core_catalog/bindings/ui.lm2#L8774)

  **Форма вызова [`nk_textedit_undo`](../../docs/core_catalog/bindings/ui.lm2#L8774):**

  ```lm2
  ui\nuklear\nk_textedit_undo(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:28196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28196) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

  Источник: [nuklear.h:4643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4643) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c56a09053f5761ed).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4643 (nuklear: nk_textedit_undo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4643) · [Адаптер LMX: ui.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8738)

### Подписи и вывод текста

Текст передаётся вместе с областью вывода и выбранным оформлением.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст, в котором выводится подпись, текст или ссылка. |
| `text`, `arg2` (`str`), `title`, `len`, `arg3` (`len`) | Входной текст. Label-формы читают строку до NUL; text-формы получают явную длину len в байтах. |
| `align` (`alignment`), `align`, `arg4` (`color`), `arg3` (`color`), `arg2` (`flags`), `arg2` (`color`), `arg2` (`style`), `arg5` (`color`), `arg4` (`alignment`) | Выравнивание, цвет либо описание стиля ссылки задают её внешний вид. Wrap переносит текст по доступной ширине. |
| `arg3` (`fmt`), `arg4` (`args`), `arg4` (`fmt`), `arg5` (`args`), `arg2` (`fmt`), `arg3` (`args`) | V-формы форматирования получают строку fmt и готовый список аргументов args. |
| `arg1`, `arg2`, `arg3`, `varargs` | Nk_labelf: arg1 — контекст, arg2 — выравнивание, arg3 — формат; varargs содержит значения для него. |
| `arg1`, `arg2`, `arg3`, `arg4`, `varargs` | Nk_labelf_colored: arg1 — контекст, arg2 — выравнивание, arg3 — цвет, arg4 — формат, varargs — значения. |
| `arg1`, `arg2`, `arg3`, `varargs` | Nk_labelf_colored_wrap: arg1 — контекст, arg2 — цвет, arg3 — формат, varargs — значения. |
| `arg1`, `arg2`, `varargs` | Nk_labelf_wrap: arg1 — контекст, arg2 — формат, varargs — значения. |

- [`ui\mu_label`](../../docs/core_catalog/bindings/ui.lm2#L91)

  **Форма вызова [`mu_label`](../../docs/core_catalog/bindings/ui.lm2#L91):**

  ```lm2
  ui\microui\mu_label(input_ctx input_text)
  ```

  **Реализация C:** [microui.c:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-727)

  Источник: [microui.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-278) · [Адаптер LMX: ui.lm2:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_7d8e27ce63444cab).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:278 (microui: mu_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-278) · [Адаптер LMX: ui.lm2:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-79)

- [`ui\mu_text`](../../docs/core_catalog/bindings/ui.lm2#L97)

  **Форма вызова [`mu_text`](../../docs/core_catalog/bindings/ui.lm2#L97):**

  ```lm2
  ui\microui\mu_text(input_ctx input_text)
  ```

  <a id="worked-capi_e5782e156d4eac67"></a>
  **Пример на LMX · `mu_text`**

  Посчитаем вызовы `mu_text` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui\microui\mu_text(ctx text)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [microui.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-701)

  Источник: [microui.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-277) · [Адаптер LMX: ui.lm2:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_e5782e156d4eac67).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:277 (microui: mu_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-277) · [Адаптер LMX: ui.lm2:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-79)

- [`ui\nk_label`](../../docs/core_catalog/bindings/ui.lm2#L4117)

  **Фрагмент исходного примера:**

  ```c
              /* about popup */
              static struct nk_rect s = {20, 100, 300, 190};
              if (nk_popup_begin(ctx, NK_POPUP_STATIC, "About", NK_WINDOW_CLOSABLE, s))
              {
                  nk_layout_row_dynamic(ctx, 20, 1);
                  nk_label(ctx, "Nuklear", NK_TEXT_LEFT);
                  nk_label(ctx, "By Micha Mettke", NK_TEXT_LEFT);
                  nk_label(ctx, "nuklear is licensed under the public domain License.",  NK_TEXT_LEFT);
                  nk_popup_end(ctx);
              } else show_app_about = nk_false;
          }

  #ifdef INCLUDE_STYLE
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_label`](../../docs/core_catalog/bindings/ui.lm2#L4117):**

  ```lm2
  ui\nuklear\nk_label(input_arg1 input_arg2 input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24333) · [Адаптер LMX: ui.lm2:4108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4108)

  Источник: [nuklear.h:3360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3360) · [Адаптер LMX: ui.lm2:4108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4108) · [overview.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-128)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cf9b8cffa70c7e72).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3360 (nuklear: nk_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3360) · [Адаптер LMX: ui.lm2:4108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4108)

- [`ui\nk_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L4273)

  **Фрагмент исходного примера:**

  ```c
  /* Text Widgets */
  nk_layout_row_dynamic(ctx, 20, 1);
  nk_label(ctx, "Label aligned left", NK_TEXT_LEFT);
  nk_label(ctx, "Label aligned centered", NK_TEXT_CENTERED);
  nk_label(ctx, "Label aligned right", NK_TEXT_RIGHT);
  nk_label_colored(ctx, "Blue text", NK_TEXT_LEFT, nk_rgb(0,0,255));
  nk_label_colored(ctx, "Yellow text", NK_TEXT_LEFT, nk_rgb(255,255,0));
  nk_text(ctx, "Text without /0", 15, NK_TEXT_RIGHT);

  nk_layout_row_static(ctx, 100, 200, 1);
  nk_label_wrap(ctx, "This is a very long line to hopefully get this text to be wrapped into multiple lines to show line wrapping");
  nk_layout_row_dynamic(ctx, 100, 1);
  nk_label_wrap(ctx, "This is another long text to show dynamic window changes on multiline text");
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L4273):**

  ```lm2
  ui\nuklear\nk_label_colored(input_arg1 input_arg2 input_align input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24338) · [Адаптер LMX: ui.lm2:4262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4262)

  Источник: [nuklear.h:3361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3361) · [Адаптер LMX: ui.lm2:4262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4262) · [overview.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-183)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3a2555cb527745af).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3361 (nuklear: nk_label_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3361) · [Адаптер LMX: ui.lm2:4262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4262)

- [`ui\nk_label_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L4460)

  **Форма вызова [`nk_label_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L4460):**

  ```lm2
  ui\nuklear\nk_label_colored_wrap(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24349) · [Адаптер LMX: ui.lm2:4451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4451)

  Источник: [nuklear.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3363) · [Адаптер LMX: ui.lm2:4451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4451) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4451)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a896947815831ed7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3363 (nuklear: nk_label_colored_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3363) · [Адаптер LMX: ui.lm2:4451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4451)

- [`ui\nk_label_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3080)

  **Фрагмент исходного примера:**

  ```c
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
  {
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_label_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3080):**

  ```lm2
  ui\nuklear\nk_label_wrap(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:24344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24344) · [Адаптер LMX: ui.lm2:3073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3073)

  Источник: [nuklear.h:3362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3362) · [Адаптер LMX: ui.lm2:3073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3073) · [overview.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-188)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_07e12c9c4381649b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3362 (nuklear: nk_label_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3362) · [Адаптер LMX: ui.lm2:3073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3073)

- [`ui\nk_labelf`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_45c7b63a64550282)

  **Форма вызова `nk_labelf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Фрагмент исходного примера:**

  ```c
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

  **Реализация в заголовке:** [nuklear.h:24228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24228) · [Описание LMX: graphics_nuklear.lmx:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-630)

  Источник: [nuklear.h:3367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3367) · [Описание LMX: graphics_nuklear.lmx:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-630) · [overview.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-296)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_45c7b63a64550282).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3367 (nuklear: nk_labelf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3367) · [Описание LMX: graphics_nuklear.lmx:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-630)

- [`ui\nk_labelf_colored`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_57ace5f7d5ee8060)

  **Форма вызова `nk_labelf_colored`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [nuklear.h:24210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24210) · [Описание LMX: graphics_nuklear.lmx:631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-631)

  Источник: [nuklear.h:3368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3368) · [Описание LMX: graphics_nuklear.lmx:631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-631) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Описание LMX: graphics_nuklear.lmx:631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-631)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_57ace5f7d5ee8060).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3368 (nuklear: nk_labelf_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3368) · [Описание LMX: graphics_nuklear.lmx:631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-631)

- [`ui\nk_labelf_colored_wrap`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_76391607b4a98198)

  **Форма вызова `nk_labelf_colored_wrap`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [nuklear.h:24219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24219) · [Описание LMX: graphics_nuklear.lmx:632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-632)

  Источник: [nuklear.h:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3370) · [Описание LMX: graphics_nuklear.lmx:632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-632) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Описание LMX: graphics_nuklear.lmx:632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-632)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_76391607b4a98198).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3370 (nuklear: nk_labelf_colored_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3370) · [Описание LMX: graphics_nuklear.lmx:632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-632)

- [`ui\nk_labelf_wrap`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_63eaa9e53fa9bfee)

  **Форма вызова `nk_labelf_wrap`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [nuklear.h:24236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24236) · [Описание LMX: graphics_nuklear.lmx:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-633)

  Источник: [nuklear.h:3369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3369) · [Описание LMX: graphics_nuklear.lmx:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-633) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Описание LMX: graphics_nuklear.lmx:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-633)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_63eaa9e53fa9bfee).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3369 (nuklear: nk_labelf_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3369) · [Описание LMX: graphics_nuklear.lmx:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-633)

- [`ui\nk_labelfv`](../../docs/core_catalog/bindings/ui.lm2#L5703)

  **Форма вызова [`nk_labelfv`](../../docs/core_catalog/bindings/ui.lm2#L5703):**

  ```lm2
  ui\nuklear\nk_labelfv(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24262) · [Адаптер LMX: ui.lm2:5692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5692)

  Источник: [nuklear.h:3371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3371) · [Адаптер LMX: ui.lm2:5692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5692) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5692)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1ca64723801b2bc0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3371 (nuklear: nk_labelfv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3371) · [Адаптер LMX: ui.lm2:5692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5692)

- [`ui\nk_labelfv_colored`](../../docs/core_catalog/bindings/ui.lm2#L5779)

  **Форма вызова [`nk_labelfv_colored`](../../docs/core_catalog/bindings/ui.lm2#L5779):**

  ```lm2
  ui\nuklear\nk_labelfv_colored(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:24244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24244) · [Адаптер LMX: ui.lm2:5766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5766)

  Источник: [nuklear.h:3372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3372) · [Адаптер LMX: ui.lm2:5766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5766) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5766)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9543c4f00706c5f4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3372 (nuklear: nk_labelfv_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3372) · [Адаптер LMX: ui.lm2:5766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5766)

- [`ui\nk_labelfv_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L6455)

  **Форма вызова [`nk_labelfv_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L6455):**

  ```lm2
  ui\nuklear\nk_labelfv_colored_wrap(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24253) · [Адаптер LMX: ui.lm2:6444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6444)

  Источник: [nuklear.h:3374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3374) · [Адаптер LMX: ui.lm2:6444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6444) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6444)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3d2d53c19fab1b17).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3374 (nuklear: nk_labelfv_colored_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3374) · [Адаптер LMX: ui.lm2:6444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6444)

- [`ui\nk_labelfv_wrap`](../../docs/core_catalog/bindings/ui.lm2#L5877)

  **Форма вызова [`nk_labelfv_wrap`](../../docs/core_catalog/bindings/ui.lm2#L5877):**

  ```lm2
  ui\nuklear\nk_labelfv_wrap(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24270) · [Адаптер LMX: ui.lm2:5868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5868)

  Источник: [nuklear.h:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3373) · [Адаптер LMX: ui.lm2:5868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5868) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5868)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8afa410dc11140a2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3373 (nuklear: nk_labelfv_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3373) · [Адаптер LMX: ui.lm2:5868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5868)

- [`ui\nk_link_label`](../../docs/core_catalog/bindings/ui.lm2#L4153)

  **Фрагмент исходного примера:**

  ```c
  }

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
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_link_label`](../../docs/core_catalog/bindings/ui.lm2#L4153):**

  ```lm2
  ui\nuklear\nk_link_label(input_arg1 input_title input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24544) · [Адаптер LMX: ui.lm2:4143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4143)

  Источник: [nuklear.h:3389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3389) · [Адаптер LMX: ui.lm2:4143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4143) · [overview.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-197)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_568dfb5b2c633ded).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3389 (nuklear: nk_link_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3389) · [Адаптер LMX: ui.lm2:4143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4143)

- [`ui\nk_link_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L4289)

  **Фрагмент исходного примера:**

  ```c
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

  nk_widget_disable_begin(ctx);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_link_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L4289):**

  ```lm2
  ui\nuklear\nk_link_label_colored(input_arg1 input_title input_align input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24603) · [Адаптер LMX: ui.lm2:4277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4277)

  Источник: [nuklear.h:3399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3399) · [Адаптер LMX: ui.lm2:4277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4277) · [overview.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-203)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7ec7098709a3eb58).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3399 (nuklear: nk_link_label_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3399) · [Адаптер LMX: ui.lm2:4277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4277)

- [`ui\nk_link_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6155)

  **Форма вызова [`nk_link_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6155):**

  ```lm2
  ui\nuklear\nk_link_label_styled(input_arg1 input_arg2 input_title input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24538) · [Адаптер LMX: ui.lm2:6143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6143)

  Источник: [nuklear.h:3391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3391) · [Адаптер LMX: ui.lm2:6143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6143) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6143)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fe74c865ea6def95).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3391 (nuklear: nk_link_label_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3391) · [Адаптер LMX: ui.lm2:6143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6143)

- [`ui\nk_link_text`](../../docs/core_catalog/bindings/ui.lm2#L3684)

  **Форма вызова [`nk_link_text`](../../docs/core_catalog/bindings/ui.lm2#L3684):**

  ```lm2
  ui\nuklear\nk_link_text(input_arg1 input_title input_len input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24531) · [Адаптер LMX: ui.lm2:3672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3672)

  Источник: [nuklear.h:3388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3388) · [Адаптер LMX: ui.lm2:3672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3672) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3672)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_94c50a73d82209bf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3388 (nuklear: nk_link_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3388) · [Адаптер LMX: ui.lm2:3672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3672)

- [`ui\nk_link_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L3816)

  **Форма вызова [`nk_link_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L3816):**

  ```lm2
  ui\nuklear\nk_link_text_colored(input_arg1 input_title input_len input_align input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:24590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24590) · [Адаптер LMX: ui.lm2:3802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3802)

  Источник: [nuklear.h:3398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3398) · [Адаптер LMX: ui.lm2:3802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3802) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3802)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5344749a54a2ff5e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3398 (nuklear: nk_link_text_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3398) · [Адаптер LMX: ui.lm2:3802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3802)

- [`ui\nk_link_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6138)

  **Форма вызова [`nk_link_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6138):**

  ```lm2
  ui\nuklear\nk_link_text_styled(input_arg1 input_arg2 input_title input_len input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24505) · [Адаптер LMX: ui.lm2:6124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6124)

  Источник: [nuklear.h:3390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3390) · [Адаптер LMX: ui.lm2:6124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6124) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6124)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1be9400aaee9ee4c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3390 (nuklear: nk_link_text_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3390) · [Адаптер LMX: ui.lm2:6124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6124)

- [`ui\nk_text`](../../docs/core_catalog/bindings/ui.lm2#L3668)

  **Фрагмент исходного примера:**

  ```c
      nk_label(ctx, "Label aligned left", NK_TEXT_LEFT);
      nk_label(ctx, "Label aligned centered", NK_TEXT_CENTERED);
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
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_text`](../../docs/core_catalog/bindings/ui.lm2#L3668):**

  ```lm2
  ui\nuklear\nk_text(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24319) · [Адаптер LMX: ui.lm2:3657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3657)

  Источник: [nuklear.h:3356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3356) · [Адаптер LMX: ui.lm2:3657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3657) · [overview.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e17645f86d713037).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3356 (nuklear: nk_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3356) · [Адаптер LMX: ui.lm2:3657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3657)

- [`ui\nk_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L3798)

  **Форма вызова [`nk_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L3798):**

  ```lm2
  ui\nuklear\nk_text_colored(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:24155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24155) · [Адаптер LMX: ui.lm2:3785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3785)

  Источник: [nuklear.h:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3357) · [Адаптер LMX: ui.lm2:3785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3785) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3785)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fd7a20de933e7e34).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3357 (nuklear: nk_text_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3357) · [Адаптер LMX: ui.lm2:3785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3785)

- [`ui\nk_text_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3432)

  **Форма вызова [`nk_text_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3432):**

  ```lm2
  ui\nuklear\nk_text_wrap(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24326) · [Адаптер LMX: ui.lm2:3423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3423)

  Источник: [nuklear.h:3358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3358) · [Адаптер LMX: ui.lm2:3423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3423) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3423)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_14949e21f7607f62).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3358 (nuklear: nk_text_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3358) · [Адаптер LMX: ui.lm2:3423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3423)

- [`ui\nk_text_wrap_colored`](../../docs/core_catalog/bindings/ui.lm2#L3994)

  **Форма вызова [`nk_text_wrap_colored`](../../docs/core_catalog/bindings/ui.lm2#L3994):**

  ```lm2
  ui\nuklear\nk_text_wrap_colored(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24182) · [Адаптер LMX: ui.lm2:3983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3983)

  Источник: [nuklear.h:3359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3359) · [Адаптер LMX: ui.lm2:3983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3983) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3983)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d696245e1dd2d5bd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3359 (nuklear: nk_text_wrap_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3359) · [Адаптер LMX: ui.lm2:3983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3983)

### Кнопки и переключатели

Кнопка сообщает об активации, а переключатель редактирует состояние выбора.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`), `ctx` | Контекст текущего интерфейса. |
| `title`, `len`, `arg2` (`label`), `arg2` (`text`), `arg3` (`len`), `label`, `text`, `arg2` (`str`) | Текст кнопки/переключателя; text-формы получают len байтов, label-формы — строку до NUL. |
| `arg2` (`style`), `widget_alignment`, `text_alignment`, `align` | Описание стиля и отдельное выравнивание элемента и его подписи. |
| `flags`, `value`, `active`, `active` (`is_active`), `is_active` | Check/option/select принимает текущее состояние значением и возвращает результат. Checkbox/radio/selectable получает указатель и обновляет состояние на месте. У *_flags flags — набор флагов, value — изменяемая маска. |

- [`ui\nk_button_label`](../../docs/core_catalog/bindings/ui.lm2#L3099)

  **Фрагмент исходного примера:**

  ```c

  nk_layout_row_dynamic(ctx, 35, 4);
  for (i = 0; i < 16; ++i) {
      if (i >= 12 && i < 15) {
          if (i > 12) continue;
          if (nk_button_label(ctx, "C")) {
              a = b = op = 0; current = &a; set = 0;
          } if (nk_button_label(ctx, "0")) {
              *current = *current*10.0f; set = 0;
          } if (nk_button_label(ctx, "=")) {
              solve = 1; prev = op; op = 0;
          }
      } else if (((i+1) % 4)) {
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_button_label`](../../docs/core_catalog/bindings/ui.lm2#L3099):**

  ```lm2
  ui\nuklear\nk_button_label(input_arg1 input_title)
  ```

  **Реализация в заголовке:** [nuklear.h:25415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25415) · [Адаптер LMX: ui.lm2:3091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3091)

  Источник: [nuklear.h:3406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3406) · [Адаптер LMX: ui.lm2:3091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3091) · [calculator.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcalculator.c&lang=ru#line-27)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5540182530b783ad).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3406 (nuklear: nk_button_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3406) · [Адаптер LMX: ui.lm2:3091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3091)

- [`ui\nk_button_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5983)

  **Форма вызова [`nk_button_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5983):**

  ```lm2
  ui\nuklear\nk_button_label_styled(input_arg1 input_arg2 input_title)
  ```

  **Реализация в заголовке:** [nuklear.h:25410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25410) · [Адаптер LMX: ui.lm2:5972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5972)

  Источник: [nuklear.h:3415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3415) · [Адаптер LMX: ui.lm2:5972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5972) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5972)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8a49bda552f27b8d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3415 (nuklear: nk_button_label_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3415) · [Адаптер LMX: ui.lm2:5972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5972)

- [`ui\nk_button_text`](../../docs/core_catalog/bindings/ui.lm2#L3467)

  **Фрагмент исходного примера:**

  ```c
          *current = *current*10.0f; set = 0;
      } if (nk_button_label(ctx, "=")) {
          solve = 1; prev = op; op = 0;
      }
  } else if (((i+1) % 4)) {
      if (nk_button_text(ctx, &numbers[(i/4)*3+i%4], 1)) {
          *current = *current * 10.0f + numbers[(i/4)*3+i%4] - '0';
          set = 0;
      }
  } else if (nk_button_text(ctx, &ops[i/4], 1)) {
      if (!set) {
          if (current != &b) {
              current = &b;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_button_text`](../../docs/core_catalog/bindings/ui.lm2#L3467):**

  ```lm2
  ui\nuklear\nk_button_text(input_arg1 input_title input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:25404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25404) · [Адаптер LMX: ui.lm2:3457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3457)

  Источник: [nuklear.h:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3405) · [Адаптер LMX: ui.lm2:3457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3457) · [calculator.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcalculator.c&lang=ru#line-35)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2d0fbf4f5f440f9f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3405 (nuklear: nk_button_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3405) · [Адаптер LMX: ui.lm2:3457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3457)

- [`ui\nk_button_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6001)

  **Форма вызова [`nk_button_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6001):**

  ```lm2
  ui\nuklear\nk_button_text_styled(input_arg1 input_arg2 input_title input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:25377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25377) · [Адаптер LMX: ui.lm2:5988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5988)

  Источник: [nuklear.h:3414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3414) · [Адаптер LMX: ui.lm2:5988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5988) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5988)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d097665d9fa6207d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3414 (nuklear: nk_button_text_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3414) · [Адаптер LMX: ui.lm2:5988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5988)

- [`ui\nk_check_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4682)

  **Форма вызова [`nk_check_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4682):**

  ```lm2
  ui\nuklear\nk_check_flags_label(input_arg1 input_arg2 input_flags input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:25928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25928) · [Адаптер LMX: ui.lm2:4671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4671)

  Источник: [nuklear.h:3433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3433) · [Адаптер LMX: ui.lm2:4671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4671) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4671)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2e0764138e52335d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3433 (nuklear: nk_check_flags_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3433) · [Адаптер LMX: ui.lm2:4671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4671)

- [`ui\nk_check_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L4049)

  **Форма вызова [`nk_check_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L4049):**

  ```lm2
  ui\nuklear\nk_check_flags_text(input_arg1 input_arg2 input_arg3 input_flags input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:25869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25869) · [Адаптер LMX: ui.lm2:4036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4036)

  Источник: [nuklear.h:3434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3434) · [Адаптер LMX: ui.lm2:4036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4036) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4036)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5033fc37e8d775d8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3434 (nuklear: nk_check_flags_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3434) · [Адаптер LMX: ui.lm2:4036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4036)

- [`ui\nk_check_label`](../../docs/core_catalog/bindings/ui.lm2#L4064)

  **Форма вызова [`nk_check_label`](../../docs/core_catalog/bindings/ui.lm2#L4064):**

  ```lm2
  ui\nuklear\nk_check_label(input_arg1 input_arg2 input_active)
  ```

  <a id="worked-capi_b6445d88bd15ac1c"></a>
  **Пример на LMX · `nk_check_label`**

  Сохраним ответ `nk_check_label` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  ui\nuklear\nk_bool: flag := ui\nuklear\nk_check_label(inputStructNkContext1 inputCharPtr2 active)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [nuklear.h:25924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25924) · [Адаптер LMX: ui.lm2:4054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4054)

  Источник: [nuklear.h:3430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3430) · [Адаптер LMX: ui.lm2:4054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4054) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4054)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b6445d88bd15ac1c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3430 (nuklear: nk_check_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3430) · [Адаптер LMX: ui.lm2:4054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4054)

- [`ui\nk_check_text`](../../docs/core_catalog/bindings/ui.lm2#L3564)

  **Форма вызова [`nk_check_text`](../../docs/core_catalog/bindings/ui.lm2#L3564):**

  ```lm2
  ui\nuklear\nk_check_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:25813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25813) · [Адаптер LMX: ui.lm2:3552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3552)

  Источник: [nuklear.h:3431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3431) · [Адаптер LMX: ui.lm2:3552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3552) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3552)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_93f7f980e8f45c5d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3431 (nuklear: nk_check_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3431) · [Адаптер LMX: ui.lm2:3552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3552)

- [`ui\nk_check_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3593)

  **Форма вызова [`nk_check_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3593):**

  ```lm2
  ui\nuklear\nk_check_text_align(input_arg1 input_arg2 input_arg3 input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25841) · [Адаптер LMX: ui.lm2:3578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3578)

  Источник: [nuklear.h:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3432) · [Адаптер LMX: ui.lm2:3578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3578) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3578)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0805e5b5f48be561).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3432 (nuklear: nk_check_text_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3432) · [Адаптер LMX: ui.lm2:3578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3578)

- [`ui\nk_checkbox_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4446)

  **Фрагмент исходного примера:**

  ```c

  /* window flags */
  if (nk_tree_push(ctx, NK_TREE_TAB, "Window", NK_MINIMIZED)) {
      nk_layout_row_dynamic(ctx, 30, 2);
      nk_checkbox_label(ctx, "Menu", &show_menu);
      nk_checkbox_flags_label(ctx, "Titlebar", &window_flags, NK_WINDOW_TITLE);
      nk_checkbox_flags_label(ctx, "Border", &window_flags, NK_WINDOW_BORDER);
      nk_checkbox_flags_label(ctx, "Resizable", &window_flags, NK_WINDOW_SCALABLE);
      nk_checkbox_flags_label(ctx, "Movable", &window_flags, NK_WINDOW_MOVABLE);
      nk_checkbox_flags_label(ctx, "No Scrollbar", &window_flags, NK_WINDOW_NO_SCROLLBAR);
      nk_checkbox_flags_label(ctx, "Minimizable", &window_flags, NK_WINDOW_MINIMIZABLE);
      nk_checkbox_flags_label(ctx, "Scale Left", &window_flags, NK_WINDOW_SCALE_LEFT);
      nk_checkbox_label(ctx, "Disable widgets", &disable_widgets);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_checkbox_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4446):**

  ```lm2
  ui\nuklear\nk_checkbox_flags_label(input_arg1 input_arg2 input_flags input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:25941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25941) · [Адаптер LMX: ui.lm2:4434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4434)

  Источник: [nuklear.h:3439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3439) · [Адаптер LMX: ui.lm2:4434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4434) · [overview.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-153)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_18f1794e22b038e3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3439 (nuklear: nk_checkbox_flags_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3439) · [Адаптер LMX: ui.lm2:4434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4434)

- [`ui\nk_checkbox_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L3978)

  **Форма вызова [`nk_checkbox_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L3978):**

  ```lm2
  ui\nuklear\nk_checkbox_flags_text(input_arg1 input_arg2 input_arg3 input_flags input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:25907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25907) · [Адаптер LMX: ui.lm2:3964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3964)

  Источник: [nuklear.h:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3440) · [Адаптер LMX: ui.lm2:3964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3964) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3964)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ee71eed95c34f7af).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3440 (nuklear: nk_checkbox_flags_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3440) · [Адаптер LMX: ui.lm2:3964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3964)

- [`ui\nk_checkbox_label`](../../docs/core_catalog/bindings/ui.lm2#L4378)

  **Фрагмент исходного примера:**

  ```c
          show_menu = nk_false;
      if (nk_menu_item_label(ctx, "About", NK_TEXT_LEFT))
          show_app_about = nk_true;
      nk_progress(ctx, &prog, 100, NK_MODIFIABLE);
      nk_slider_int(ctx, 0, &slider, 16, 1);
      nk_checkbox_label(ctx, "check", &check);
      nk_menu_end(ctx);
  }
  /* menu #2 */
  nk_layout_row_push(ctx, 60);
  if (nk_menu_begin_label(ctx, "ADVANCED", NK_TEXT_LEFT, nk_vec2(200, 600)))
  {
      enum menu_state {MENU_NONE,MENU_FILE, MENU_EDIT,MENU_VIEW,MENU_CHART};
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_checkbox_label`](../../docs/core_catalog/bindings/ui.lm2#L4378):**

  ```lm2
  ui\nuklear\nk_checkbox_label(input_arg1 input_arg2 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:25933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25933) · [Адаптер LMX: ui.lm2:4368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4368)

  Источник: [nuklear.h:3435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3435) · [Адаптер LMX: ui.lm2:4368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4368) · [overview.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-58)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e2b46fb10d451634).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3435 (nuklear: nk_checkbox_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3435) · [Адаптер LMX: ui.lm2:4368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4368)

- [`ui\nk_checkbox_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4403)

  **Фрагмент исходного примера:**

  ```c
  static const float ratio[] = {120, 150};
  static int range_int_value_hidden = 2048;

  nk_layout_row_dynamic(ctx, 0, 1);
  nk_checkbox_label(ctx, "CheckLeft TextLeft", &checkbox_left_text_left);
  nk_checkbox_label_align(ctx, "CheckCenter TextRight", &checkbox_centered_text_right, NK_WIDGET_ALIGN_CENTERED | NK_WIDGET_ALIGN_MIDDLE, NK_TEXT_RIGHT);
  nk_checkbox_label_align(ctx, "CheckRight TextRight", &checkbox_right_text_right, NK_WIDGET_LEFT, NK_TEXT_RIGHT);
  nk_checkbox_label_align(ctx, "CheckRight TextLeft", &checkbox_right_text_left, NK_WIDGET_RIGHT, NK_TEXT_LEFT);

  nk_layout_row_static(ctx, 30, 80, 3);
  option_left = nk_option_label(ctx, "optionA", option_left == A) ? A : option_left;
  option_left = nk_option_label(ctx, "optionB", option_left == B) ? B : option_left;
  option_left = nk_option_label(ctx, "optionC", option_left == C) ? C : option_left;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_checkbox_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4403):**

  ```lm2
  ui\nuklear\nk_checkbox_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25937) · [Адаптер LMX: ui.lm2:4391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4391)

  Источник: [nuklear.h:3436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3436) · [Адаптер LMX: ui.lm2:4391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4391) · [overview.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-281)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b5907a8a2eddd3d4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3436 (nuklear: nk_checkbox_label_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3436) · [Адаптер LMX: ui.lm2:4391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4391)

- [`ui\nk_checkbox_text`](../../docs/core_catalog/bindings/ui.lm2#L3921)

  **Форма вызова [`nk_checkbox_text`](../../docs/core_catalog/bindings/ui.lm2#L3921):**

  ```lm2
  ui\nuklear\nk_checkbox_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:25883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25883) · [Адаптер LMX: ui.lm2:3909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3909)

  Источник: [nuklear.h:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3437) · [Адаптер LMX: ui.lm2:3909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3909) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3909)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_294c93c0a03b23e7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3437 (nuklear: nk_checkbox_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3437) · [Адаптер LMX: ui.lm2:3909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3909)

- [`ui\nk_checkbox_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3949)

  **Форма вызова [`nk_checkbox_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3949):**

  ```lm2
  ui\nuklear\nk_checkbox_text_align(input_ctx input_text input_len input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25895) · [Адаптер LMX: ui.lm2:3935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3935)

  Источник: [nuklear.h:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3438) · [Адаптер LMX: ui.lm2:3935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3935) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3935)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_49ece4d902450412).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3438 (nuklear: nk_checkbox_text_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3438) · [Адаптер LMX: ui.lm2:3935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3935)

- [`ui\nk_option_label`](../../docs/core_catalog/bindings/ui.lm2#L4072)

  **Фрагмент исходного примера:**

  ```c
  nk_checkbox_label_align(ctx, "CheckCenter TextRight", &checkbox_centered_text_right, NK_WIDGET_ALIGN_CENTERED | NK_WIDGET_ALIGN_MIDDLE, NK_TEXT_RIGHT);
  nk_checkbox_label_align(ctx, "CheckRight TextRight", &checkbox_right_text_right, NK_WIDGET_LEFT, NK_TEXT_RIGHT);
  nk_checkbox_label_align(ctx, "CheckRight TextLeft", &checkbox_right_text_left, NK_WIDGET_RIGHT, NK_TEXT_LEFT);

  nk_layout_row_static(ctx, 30, 80, 3);
  option_left = nk_option_label(ctx, "optionA", option_left == A) ? A : option_left;
  option_left = nk_option_label(ctx, "optionB", option_left == B) ? B : option_left;
  option_left = nk_option_label(ctx, "optionC", option_left == C) ? C : option_left;

  nk_layout_row_static(ctx, 30, 80, 3);
  option_right = nk_option_label_align(ctx, "optionA", option_right == A, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? A : option_right;
  option_right = nk_option_label_align(ctx, "optionB", option_right == B, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? B : option_right;
  option_right = nk_option_label_align(ctx, "optionC", option_right == C, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? C : option_right;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_option_label`](../../docs/core_catalog/bindings/ui.lm2#L4072):**

  ```lm2
  ui\nuklear\nk_option_label(input_arg1 input_arg2 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:26032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26032) · [Адаптер LMX: ui.lm2:4054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4054)

  Источник: [nuklear.h:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3450) · [Адаптер LMX: ui.lm2:4054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4054) · [overview.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-286)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_dd3a8455263e0a03).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3450 (nuklear: nk_option_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3450) · [Адаптер LMX: ui.lm2:4054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4054)

- [`ui\nk_option_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4089)

  **Фрагмент исходного примера:**

  ```c
  option_left = nk_option_label(ctx, "optionA", option_left == A) ? A : option_left;
  option_left = nk_option_label(ctx, "optionB", option_left == B) ? B : option_left;
  option_left = nk_option_label(ctx, "optionC", option_left == C) ? C : option_left;

  nk_layout_row_static(ctx, 30, 80, 3);
  option_right = nk_option_label_align(ctx, "optionA", option_right == A, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? A : option_right;
  option_right = nk_option_label_align(ctx, "optionB", option_right == B, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? B : option_right;
  option_right = nk_option_label_align(ctx, "optionC", option_right == C, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? C : option_right;

  nk_layout_row(ctx, NK_STATIC, 30, 2, ratio);
  nk_labelf(ctx, NK_TEXT_LEFT, "Slider int");
  nk_slider_int(ctx, 0, &int_slider, 10, 1);

  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_option_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4089):**

  ```lm2
  ui\nuklear\nk_option_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:26037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26037) · [Адаптер LMX: ui.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4077)

  Источник: [nuklear.h:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3451) · [Адаптер LMX: ui.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4077) · [overview.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-291)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_131e5afb640fe035).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3451 (nuklear: nk_option_label_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3451) · [Адаптер LMX: ui.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4077)

- [`ui\nk_option_text`](../../docs/core_catalog/bindings/ui.lm2#L3573)

  **Форма вызова [`nk_option_text`](../../docs/core_catalog/bindings/ui.lm2#L3573):**

  ```lm2
  ui\nuklear\nk_option_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:25952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25952) · [Адаптер LMX: ui.lm2:3552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3552)

  Источник: [nuklear.h:3452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3452) · [Адаптер LMX: ui.lm2:3552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3552) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3552)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6664d30f4a28e96e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3452 (nuklear: nk_option_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3452) · [Адаптер LMX: ui.lm2:3552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3552)

- [`ui\nk_option_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3611)

  **Форма вызова [`nk_option_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3611):**

  ```lm2
  ui\nuklear\nk_option_text_align(input_ctx input_text input_len input_is_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25980) · [Адаптер LMX: ui.lm2:3597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3597)

  Источник: [nuklear.h:3453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3453) · [Адаптер LMX: ui.lm2:3597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3597) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7ddaa50ab77d856a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3453 (nuklear: nk_option_text_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3453) · [Адаптер LMX: ui.lm2:3597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3597)

- [`ui\nk_radio_label`](../../docs/core_catalog/bindings/ui.lm2#L4386)

  **Форма вызова [`nk_radio_label`](../../docs/core_catalog/bindings/ui.lm2#L4386):**

  ```lm2
  ui\nuklear\nk_radio_label(input_arg1 input_arg2 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:26042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26042) · [Адаптер LMX: ui.lm2:4368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4368)

  Источник: [nuklear.h:3446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3446) · [Адаптер LMX: ui.lm2:4368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4368) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4368)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_24dc51396ac1ec6f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3446 (nuklear: nk_radio_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3446) · [Адаптер LMX: ui.lm2:4368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4368)

- [`ui\nk_radio_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4412)

  **Форма вызова [`nk_radio_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4412):**

  ```lm2
  ui\nuklear\nk_radio_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:26047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26047) · [Адаптер LMX: ui.lm2:4391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4391)

  Источник: [nuklear.h:3447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3447) · [Адаптер LMX: ui.lm2:4391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4391) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4391)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e56820687cfa7b30).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3447 (nuklear: nk_radio_label_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3447) · [Адаптер LMX: ui.lm2:4391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4391)

- [`ui\nk_radio_text`](../../docs/core_catalog/bindings/ui.lm2#L3930)

  **Форма вызова [`nk_radio_text`](../../docs/core_catalog/bindings/ui.lm2#L3930):**

  ```lm2
  ui\nuklear\nk_radio_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:26008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26008) · [Адаптер LMX: ui.lm2:3909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3909)

  Источник: [nuklear.h:3448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3448) · [Адаптер LMX: ui.lm2:3909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3909) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3909)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1fbbdaafed5aafc4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3448 (nuklear: nk_radio_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3448) · [Адаптер LMX: ui.lm2:3909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3909)

- [`ui\nk_radio_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3959)

  **Форма вызова [`nk_radio_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3959):**

  ```lm2
  ui\nuklear\nk_radio_text_align(input_ctx input_text input_len input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:26020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26020) · [Адаптер LMX: ui.lm2:3935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3935)

  Источник: [nuklear.h:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3449) · [Адаптер LMX: ui.lm2:3935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3935) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3935)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1e80fe78526c0410).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3449 (nuklear: nk_radio_text_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3449) · [Адаптер LMX: ui.lm2:3935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3935)

- [`ui\nk_select_label`](../../docs/core_catalog/bindings/ui.lm2#L4240)

  **Форма вызова [`nk_select_label`](../../docs/core_catalog/bindings/ui.lm2#L4240):**

  ```lm2
  ui\nuklear\nk_select_label(input_arg1 input_arg2 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26358) · [Адаптер LMX: ui.lm2:4228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4228)

  Источник: [nuklear.h:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3466) · [Адаптер LMX: ui.lm2:4228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4228) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4228)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_26eaeb97705499dc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3466 (nuklear: nk_select_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3466) · [Адаптер LMX: ui.lm2:4228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4228)

- [`ui\nk_select_text`](../../docs/core_catalog/bindings/ui.lm2#L3761)

  **Форма вызова [`nk_select_text`](../../docs/core_catalog/bindings/ui.lm2#L3761):**

  ```lm2
  ui\nuklear\nk_select_text(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26344) · [Адаптер LMX: ui.lm2:3747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3747)

  Источник: [nuklear.h:3467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3467) · [Адаптер LMX: ui.lm2:3747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3747) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3747)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2af1cb34b1eae6de).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3467 (nuklear: nk_select_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3467) · [Адаптер LMX: ui.lm2:3747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3747)

- [`ui\nk_selectable_label`](../../docs/core_catalog/bindings/ui.lm2#L4257)

  **Фрагмент исходного примера:**

  ```c
  {
      if (nk_tree_push(ctx, NK_TREE_NODE, "List", NK_MINIMIZED))
      {
          static nk_bool selected[4] = {nk_false, nk_false, nk_true, nk_false};
          nk_layout_row_static(ctx, 18, 100, 1);
          nk_selectable_label(ctx, "Selectable", NK_TEXT_LEFT, &selected[0]);
          nk_selectable_label(ctx, "Selectable", NK_TEXT_LEFT, &selected[1]);
          nk_label(ctx, "Not Selectable", NK_TEXT_LEFT);
          nk_selectable_label(ctx, "Selectable", NK_TEXT_LEFT, &selected[2]);
          nk_selectable_label(ctx, "Selectable", NK_TEXT_LEFT, &selected[3]);
          nk_tree_pop(ctx);
      }
      if (nk_tree_push(ctx, NK_TREE_NODE, "Grid", NK_MINIMIZED))
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_selectable_label`](../../docs/core_catalog/bindings/ui.lm2#L4257):**

  ```lm2
  ui\nuklear\nk_selectable_label(input_arg1 input_arg2 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26349) · [Адаптер LMX: ui.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4245)

  Источник: [nuklear.h:3459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3459) · [Адаптер LMX: ui.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4245) · [overview.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-361)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_21a72346b4434d3f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3459 (nuklear: nk_selectable_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3459) · [Адаптер LMX: ui.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4245)

- [`ui\nk_selectable_text`](../../docs/core_catalog/bindings/ui.lm2#L3780)

  **Форма вызова [`nk_selectable_text`](../../docs/core_catalog/bindings/ui.lm2#L3780):**

  ```lm2
  ui\nuklear\nk_selectable_text(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26252) · [Адаптер LMX: ui.lm2:3766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3766)

  Источник: [nuklear.h:3460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3460) · [Адаптер LMX: ui.lm2:3766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3766) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3766)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d06786296caa69b4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3460 (nuklear: nk_selectable_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3460) · [Адаптер LMX: ui.lm2:3766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3766)

### Меню, popup и списки

Контейнер открывает область выбора и связывает её с текущим элементом интерфейса.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`) | Контекст меню, списка или всплывающей области. |
| `selected`, `arg3` (`len`), `arg2` (`label`), `arg2` (`text`), `title`, `title_len` (`len`), `arg2` (`title`) | Подпись выбранного значения либо пункта. Text-формы получают её длину в байтах. |
| `items_separated_by_zeros`, `selected`, `count` | Входные строки разделены NUL, count задаёт число пунктов. Combo_string получает выбранный индекс значением и возвращает новый; combobox_string обновляет selected через указатель. |
| `size`, `item_height`, `arg3` (`size`) | Высота строки и размер раскрываемого списка/меню. |
| `alignment` (`align`), `arg2` (`flags`), `trigger_bounds`, `align`, `align` (`alignment`) | Align задаёт выравнивание текста. Contextual_begin получает flags и прямоугольник trigger_bounds, в котором открывается контекстное меню. |

- [`ui\nk_combo_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4624)

  **Фрагмент исходного примера:**

  ```c
      nk_combo_end(ctx);
  }
  /* progressbar combobox */
  sum = prog_a + prog_b + prog_c + prog_d;
  sprintf(buffer, "%lu", sum);
  if (nk_combo_begin_label(ctx, buffer, nk_vec2(200,200))) {
      nk_layout_row_dynamic(ctx, 30, 1);
      nk_progress(ctx, &prog_a, 100, NK_MODIFIABLE);
      nk_progress(ctx, &prog_b, 100, NK_MODIFIABLE);
      nk_progress(ctx, &prog_c, 100, NK_MODIFIABLE);
      nk_progress(ctx, &prog_d, 100, NK_MODIFIABLE);
      nk_combo_end(ctx);
  }
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_combo_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4624):**

  ```lm2
  ui\nuklear\nk_combo_begin_label(input_arg1 input_selected input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:30487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30487) · [Адаптер LMX: ui.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4614)

  Источник: [nuklear.h:3804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3804) · [Адаптер LMX: ui.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4614) · [overview.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-479)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_53c0c62f9f7503bf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3804 (nuklear: nk_combo_begin_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3804) · [Адаптер LMX: ui.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4614)

- [`ui\nk_combo_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L4031)

  **Форма вызова [`nk_combo_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L4031):**

  ```lm2
  ui\nuklear\nk_combo_begin_text(input_arg1 input_selected input_arg3 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:30379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30379) · [Адаптер LMX: ui.lm2:4019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4019)

  Источник: [nuklear.h:3803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3803) · [Адаптер LMX: ui.lm2:4019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4019) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4019)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_40fdf2d488d4cbbe).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3803 (nuklear: nk_combo_begin_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3803) · [Адаптер LMX: ui.lm2:4019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4019)

- [`ui\nk_combo_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4131)

  **Форма вызова [`nk_combo_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4131):**

  ```lm2
  ui\nuklear\nk_combo_item_label(input_arg1 input_arg2 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:31003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31003) · [Адаптер LMX: ui.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4121)

  Источник: [nuklear.h:3812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3812) · [Адаптер LMX: ui.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4121) · [nuklear.h:3812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3812) · [Адаптер LMX: ui.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4121)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_76cf8b2d1f4ce806).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3812 (nuklear: nk_combo_item_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3812) · [Адаптер LMX: ui.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4121)

- [`ui\nk_combo_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3653)

  **Форма вызова [`nk_combo_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3653):**

  ```lm2
  ui\nuklear\nk_combo_item_text(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:30998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30998) · [Адаптер LMX: ui.lm2:3641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3641)

  Источник: [nuklear.h:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3813) · [Адаптер LMX: ui.lm2:3641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3641) · [nuklear.h:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3813) · [Адаптер LMX: ui.lm2:3641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3641)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d645d04a0d9b83d3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3813 (nuklear: nk_combo_item_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3813) · [Адаптер LMX: ui.lm2:3641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3641)

- [`ui\nk_combo_string`](../../docs/core_catalog/bindings/ui.lm2#L3547)

  **Форма вызова [`nk_combo_string`](../../docs/core_catalog/bindings/ui.lm2#L3547):**

  ```lm2
  ui\nuklear\nk_combo_string(input_arg1 input_items_separated_by_zeros input_selected input_count input_item_height input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:31108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31108) · [Адаптер LMX: ui.lm2:3533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3533)

  Источник: [nuklear.h:3792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3792) · [Адаптер LMX: ui.lm2:3533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3533) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3533)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ae9e7c1c7cc22229).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3792 (nuklear: nk_combo_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3792) · [Адаптер LMX: ui.lm2:3533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3533)

- [`ui\nk_combobox_string`](../../docs/core_catalog/bindings/ui.lm2#L4363)

  **Форма вызова [`nk_combobox_string`](../../docs/core_catalog/bindings/ui.lm2#L4363):**

  ```lm2
  ui\nuklear\nk_combobox_string(input_arg1 input_items_separated_by_zeros input_selected input_count input_item_height input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:31149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31149) · [Адаптер LMX: ui.lm2:4348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4348)

  Источник: [nuklear.h:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3795) · [Адаптер LMX: ui.lm2:4348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4348) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4348)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1652549cdc73b70c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3795 (nuklear: nk_combobox_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3795) · [Адаптер LMX: ui.lm2:4348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4348)

- [`ui\nk_contextual_begin`](../../docs/core_catalog/bindings/ui.lm2#L5797)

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

  **Форма вызова [`nk_contextual_begin`](../../docs/core_catalog/bindings/ui.lm2#L5797):**

  ```lm2
  ui\nuklear\nk_contextual_begin(input_arg1 input_arg2 input_arg3 input_trigger_bounds)
  ```

  **Реализация в заголовке:** [nuklear.h:21733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21733) · [Адаптер LMX: ui.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5784)

  Источник: [nuklear.h:3825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3825) · [Адаптер LMX: ui.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5784) · [node_editor.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-320)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4cb6b045dfb82907).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3825 (nuklear: nk_contextual_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3825) · [Адаптер LMX: ui.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5784)

- [`ui\nk_contextual_close`](../../docs/core_catalog/bindings/ui.lm2#L8439)

  **Форма вызова [`nk_contextual_close`](../../docs/core_catalog/bindings/ui.lm2#L8439):**

  ```lm2
  ui\nuklear\nk_contextual_close(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:21904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21904) · [Адаптер LMX: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8410)

  Источник: [nuklear.h:3832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3832) · [Адаптер LMX: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8410) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8410)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8b1de52ddfbd8943).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3832 (nuklear: nk_contextual_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3832) · [Адаптер LMX: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8410)

- [`ui\nk_contextual_end`](../../docs/core_catalog/bindings/ui.lm2#L8445)

  **Фрагмент исходного примера:**

  ```c
          if (nk_contextual_item_label(ctx, "New", NK_TEXT_CENTERED))
              node_editor_add(nodedit, "New", nk_rect(400, 260, 180, 220),
                      nk_rgb(255, 255, 255), 1, 2);
          if (nk_contextual_item_label(ctx, grid_option[nodedit->show_grid],NK_TEXT_CENTERED))
              nodedit->show_grid = !nodedit->show_grid;
          nk_contextual_end(ctx);
      }
  }
  nk_layout_space_end(ctx);

  /* window content scrolling */
  if (nk_input_is_mouse_hovering_rect(in, nk_window_get_bounds(ctx)) &&
      nk_input_is_mouse_down(in, NK_BUTTON_MIDDLE)) {
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_contextual_end`](../../docs/core_catalog/bindings/ui.lm2#L8445):**

  ```lm2
  ui\nuklear\nk_contextual_end(input_arg1)
  ```

  <a id="worked-capi_de30ae870a43683a"></a>
  **Пример на LMX · `nk_contextual_end`**

  Посчитаем вызовы `nk_contextual_end` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui\nuklear\nk_contextual_end(inputStructNkContext1)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [nuklear.h:21913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21913) · [Адаптер LMX: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8410)

  Источник: [nuklear.h:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3833) · [Адаптер LMX: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8410) · [node_editor.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-328)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_de30ae870a43683a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3833 (nuklear: nk_contextual_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3833) · [Адаптер LMX: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8410)

- [`ui\nk_contextual_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4104)

  **Фрагмент исходного примера:**

  ```c

      /* contextual menu */
      if (nk_contextual_begin(ctx, 0, nk_vec2(100, 220), nk_window_get_bounds(ctx))) {
          const char *grid_option[] = {"Show Grid", "Hide Grid"};
          nk_layout_row_dynamic(ctx, 25, 1);
          if (nk_contextual_item_label(ctx, "New", NK_TEXT_CENTERED))
              node_editor_add(nodedit, "New", nk_rect(400, 260, 180, 220),
                      nk_rgb(255, 255, 255), 1, 2);
          if (nk_contextual_item_label(ctx, grid_option[nodedit->show_grid],NK_TEXT_CENTERED))
              nodedit->show_grid = !nodedit->show_grid;
          nk_contextual_end(ctx);
      }
  }
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_contextual_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4104):**

  ```lm2
  ui\nuklear\nk_contextual_item_label(input_arg1 input_arg2 input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:21827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21827) · [Адаптер LMX: ui.lm2:4094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4094)

  Источник: [nuklear.h:3827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3827) · [Адаптер LMX: ui.lm2:4094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4094) · [node_editor.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-323)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6c98fba67cb75096).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3827 (nuklear: nk_contextual_item_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3827) · [Адаптер LMX: ui.lm2:4094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4094)

- [`ui\nk_contextual_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3628)

  **Форма вызова [`nk_contextual_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3628):**

  ```lm2
  ui\nuklear\nk_contextual_item_text(input_arg1 input_arg2 input_arg3 input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:21797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21797) · [Адаптер LMX: ui.lm2:3616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3616)

  Источник: [nuklear.h:3826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3826) · [Адаптер LMX: ui.lm2:3616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3616) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3616)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_106788335b145aba).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3826 (nuklear: nk_contextual_item_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3826) · [Адаптер LMX: ui.lm2:3616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3616)

- [`ui\nk_menu_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4326)

  **Фрагмент исходного примера:**

  ```c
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
          show_menu = nk_false;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_menu_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4326):**

  ```lm2
  ui\nuklear\nk_menu_begin_label(input_arg1 input_arg2 input_align input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:22087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22087) · [Адаптер LMX: ui.lm2:4314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4314)

  Источник: [nuklear.h:3861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3861) · [Адаптер LMX: ui.lm2:4314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4314) · [overview.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f5bf541e7b95f252).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3861 (nuklear: nk_menu_begin_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3861) · [Адаптер LMX: ui.lm2:4314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4314)

- [`ui\nk_menu_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L3857)

  **Форма вызова [`nk_menu_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L3857):**

  ```lm2
  ui\nuklear\nk_menu_begin_text(input_arg1 input_title input_title_len input_align input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:22063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22063) · [Адаптер LMX: ui.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3843)

  Источник: [nuklear.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3860) · [Адаптер LMX: ui.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3843) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3843)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c15071c9433d579c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3860 (nuklear: nk_menu_begin_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3860) · [Адаптер LMX: ui.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3843)

- [`ui\nk_menu_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4139)

  **Фрагмент исходного примера:**

  ```c
  {
      static size_t prog = 40;
      static int slider = 10;
      static nk_bool check = nk_true;
      nk_layout_row_dynamic(ctx, 25, 1);
      if (nk_menu_item_label(ctx, "Hide", NK_TEXT_LEFT))
          show_menu = nk_false;
      if (nk_menu_item_label(ctx, "About", NK_TEXT_LEFT))
          show_app_about = nk_true;
      nk_progress(ctx, &prog, 100, NK_MODIFIABLE);
      nk_slider_int(ctx, 0, &slider, 16, 1);
      nk_checkbox_label(ctx, "check", &check);
      nk_menu_end(ctx);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_menu_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4139):**

  ```lm2
  ui\nuklear\nk_menu_item_label(input_arg1 input_arg2 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:22212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22212) · [Адаптер LMX: ui.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4121)

  Источник: [nuklear.h:3869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3869) · [Адаптер LMX: ui.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4121) · [overview.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-52)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_47d4f413bbbf5faa).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3869 (nuklear: nk_menu_item_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3869) · [Адаптер LMX: ui.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4121)

- [`ui\nk_menu_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3637)

  **Форма вызова [`nk_menu_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3637):**

  ```lm2
  ui\nuklear\nk_menu_item_text(input_arg1 input_arg2 input_arg3 input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:22207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22207) · [Адаптер LMX: ui.lm2:3616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3616)

  Источник: [nuklear.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3868) · [Адаптер LMX: ui.lm2:3616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3616) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3616)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_57450877b75547a0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3868 (nuklear: nk_menu_item_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3868) · [Адаптер LMX: ui.lm2:3616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3616)

### Шрифты и их метрики

Шрифт задаёт изображение и размеры глифов, используемые при размещении текста.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`atlas`), `atlas` | Сохраняемый atlas: init → begin → add → bake → end; cleanup освобождает временные данные, clear — ресурсы atlas. |
| `arg2` (`alloc`), `persistent` (`permanent`), `transient` (`temporary`) | Общее средство выделения памяти либо отдельные средства для постоянных и временных данных atlas. |
| `arg2` (`config`), `height`, `arg5` (`config`), `config`, `height` (`pixel_height`), `arg3` (`config`), `arg4` (`config`), `pixel_height` | Конфигурация шрифта и высота глифов в пикселях при добавлении. |
| `memory` (`compressed_data`), `size` (`compressed_size`), `data` (`data_base85`), `file_path`, `memory`, `size` | Входные данные шрифта и размер в байтах, Base85-строка либо путь к файлу. |
| `width`, `height`, `arg4` (`fmt`) | Bake возвращает пиксели atlas и записывает width/height через выходные указатели; fmt выбирает формат пикселей. |
| `tex` (`texture`), `arg3` (`tex_null`) | End получает handle загруженной текстуры; tex_null принимает описание белого пикселя для отрисовки примитивов. |
| `arg1` (`font`), `unicode`, `arg2` (`font`) | Find_glyph ищет кодовую точку unicode в font. Style_set/push_font получает описание шрифта интерфейса. |
| `arg1` (`ctx`), `arg2` (`glyph`) | Контекст для выбора шрифта или ввода одного UTF-8 глифа glyph. |

- [`ui\nk_font_atlas_add`](../../docs/core_catalog/bindings/ui.lm2#L7309)

  **Форма вызова [`nk_font_atlas_add`](../../docs/core_catalog/bindings/ui.lm2#L7309):**

  ```lm2
  ui\nuklear\nk_font_atlas_add(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:17830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17830) · [Адаптер LMX: ui.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7300)

  Источник: [nuklear.h:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4365) · [Адаптер LMX: ui.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7300) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7300)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ae0ce3f9f8bff94a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4365 (nuklear: nk_font_atlas_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4365) · [Адаптер LMX: ui.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7300)

- [`ui\nk_font_atlas_add_compressed`](../../docs/core_catalog/bindings/ui.lm2#L7248)

  **Форма вызова [`nk_font_atlas_add_compressed`](../../docs/core_catalog/bindings/ui.lm2#L7248):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_compressed(input_arg1 input_memory input_size input_height input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:17968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17968) · [Адаптер LMX: ui.lm2:7233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7233)

  Источник: [nuklear.h:4373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4373) · [Адаптер LMX: ui.lm2:7233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7233) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7233)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_588b4bd87727164c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4373 (nuklear: nk_font_atlas_add_compressed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4373) · [Адаптер LMX: ui.lm2:7233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7233)

- [`ui\nk_font_atlas_add_compressed_base85`](../../docs/core_catalog/bindings/ui.lm2#L7180)

  **Форма вызова [`nk_font_atlas_add_compressed_base85`](../../docs/core_catalog/bindings/ui.lm2#L7180):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_compressed_base85(input_arg1 input_data input_height input_config)
  ```

  **Реализация в заголовке:** [nuklear.h:18003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18003) · [Адаптер LMX: ui.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7167)

  Источник: [nuklear.h:4374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4374) · [Адаптер LMX: ui.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7167) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7167)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5e3941c507a1c551).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4374 (nuklear: nk_font_atlas_add_compressed_base85)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4374) · [Адаптер LMX: ui.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7167)

- [`ui\nk_font_atlas_add_default`](../../docs/core_catalog/bindings/ui.lm2#L7213)

  **Форма вызова [`nk_font_atlas_add_default`](../../docs/core_catalog/bindings/ui.lm2#L7213):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_default(input_arg1 input_height input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:18034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18034) · [Адаптер LMX: ui.lm2:7202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7202)

  Источник: [nuklear.h:4367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4367) · [Адаптер LMX: ui.lm2:7202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7202) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7202)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2ee2e31dace481c9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4367 (nuklear: nk_font_atlas_add_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4367) · [Адаптер LMX: ui.lm2:7202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7202)

- [`ui\nk_font_atlas_add_from_file`](../../docs/core_catalog/bindings/ui.lm2#L7197)

  **Форма вызова [`nk_font_atlas_add_from_file`](../../docs/core_catalog/bindings/ui.lm2#L7197):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_from_file(input_atlas input_file_path input_height input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:17942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17942) · [Адаптер LMX: ui.lm2:7184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7184)

  Источник: [nuklear.h:4371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4371) · [Адаптер LMX: ui.lm2:7184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7184) · [nuklear.h:4288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4288) · [Адаптер LMX: ui.lm2:7184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7184)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b5b652c2b1f975c7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4371 (nuklear: nk_font_atlas_add_from_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4371) · [Адаптер LMX: ui.lm2:7184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7184)

- [`ui\nk_font_atlas_add_from_memory`](../../docs/core_catalog/bindings/ui.lm2#L7267)

  **Форма вызова [`nk_font_atlas_add_from_memory`](../../docs/core_catalog/bindings/ui.lm2#L7267):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_from_memory(input_atlas input_memory input_size input_height input_config)
  ```

  **Реализация в заголовке:** [nuklear.h:17917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17917) · [Адаптер LMX: ui.lm2:7252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7252)

  Источник: [nuklear.h:4369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4369) · [Адаптер LMX: ui.lm2:7252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7252) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7252)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_bff94ae6b120038b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4369 (nuklear: nk_font_atlas_add_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4369) · [Адаптер LMX: ui.lm2:7252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7252)

- [`ui\nk_font_atlas_bake`](../../docs/core_catalog/bindings/ui.lm2#L7325)

  **Форма вызова [`nk_font_atlas_bake`](../../docs/core_catalog/bindings/ui.lm2#L7325):**

  ```lm2
  ui\nuklear\nk_font_atlas_bake(input_arg1 input_width input_height input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:18047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18047) · [Адаптер LMX: ui.lm2:7314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7314)

  Источник: [nuklear.h:4375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4375) · [Адаптер LMX: ui.lm2:7314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7314) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7314)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_528070c148d3b8d9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4375 (nuklear: nk_font_atlas_bake)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4375) · [Адаптер LMX: ui.lm2:7314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7314)

- [`ui\nk_font_atlas_begin`](../../docs/core_catalog/bindings/ui.lm2#L8661)

  **Форма вызова [`nk_font_atlas_begin`](../../docs/core_catalog/bindings/ui.lm2#L8661):**

  ```lm2
  ui\nuklear\nk_font_atlas_begin(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:17813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17813) · [Адаптер LMX: ui.lm2:8656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8656)

  Источник: [nuklear.h:4363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4363) · [Адаптер LMX: ui.lm2:8656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8656) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:8656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8656)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3ff98ecb6b62586e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4363 (nuklear: nk_font_atlas_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4363) · [Адаптер LMX: ui.lm2:8656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8656)

- [`ui\nk_font_atlas_cleanup`](../../docs/core_catalog/bindings/ui.lm2#L8682)

  **Форма вызова [`nk_font_atlas_cleanup`](../../docs/core_catalog/bindings/ui.lm2#L8682):**

  ```lm2
  ui\nuklear\nk_font_atlas_cleanup(input_atlas)
  ```

  **Реализация в заголовке:** [nuklear.h:18219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18219) · [Адаптер LMX: ui.lm2:8677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8677)

  Источник: [nuklear.h:4378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4378) · [Адаптер LMX: ui.lm2:8677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8677) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:8677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8677)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_225195f93b9f65a6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4378 (nuklear: nk_font_atlas_cleanup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4378) · [Адаптер LMX: ui.lm2:8677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8677)

- [`ui\nk_font_atlas_clear`](../../docs/core_catalog/bindings/ui.lm2#L8667)

  **Форма вызова [`nk_font_atlas_clear`](../../docs/core_catalog/bindings/ui.lm2#L8667):**

  ```lm2
  ui\nuklear\nk_font_atlas_clear(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:18241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18241) · [Адаптер LMX: ui.lm2:8656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8656)

  Источник: [nuklear.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4379) · [Адаптер LMX: ui.lm2:8656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8656) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:8656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8656)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a5d1eb8b17162fdf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4379 (nuklear: nk_font_atlas_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4379) · [Адаптер LMX: ui.lm2:8656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8656)

- [`ui\nk_font_atlas_end`](../../docs/core_catalog/bindings/ui.lm2#L7228)

  **Форма вызова [`nk_font_atlas_end`](../../docs/core_catalog/bindings/ui.lm2#L7228):**

  ```lm2
  ui\nuklear\nk_font_atlas_end(input_arg1 input_tex input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:18184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18184) · [Адаптер LMX: ui.lm2:7218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7218)

  Источник: [nuklear.h:4376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4376) · [Адаптер LMX: ui.lm2:7218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7218) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7218)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_961bd8f842e69dda).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4376 (nuklear: nk_font_atlas_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4376) · [Адаптер LMX: ui.lm2:7218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7218)

- [`ui\nk_font_atlas_init`](../../docs/core_catalog/bindings/ui.lm2#L7280)

  **Форма вызова [`nk_font_atlas_init`](../../docs/core_catalog/bindings/ui.lm2#L7280):**

  ```lm2
  ui\nuklear\nk_font_atlas_init(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:17791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17791) · [Адаптер LMX: ui.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7272)

  Источник: [nuklear.h:4361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4361) · [Адаптер LMX: ui.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7272) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7272)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_465a9237e88e7986).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4361 (nuklear: nk_font_atlas_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4361) · [Адаптер LMX: ui.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7272)

- [`ui\nk_font_atlas_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L7295)

  **Форма вызова [`nk_font_atlas_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L7295):**

  ```lm2
  ui\nuklear\nk_font_atlas_init_custom(input_arg1 input_persistent input_transient)
  ```

  **Реализация в заголовке:** [nuklear.h:17801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17801) · [Адаптер LMX: ui.lm2:7285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7285)

  Источник: [nuklear.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4362) · [Адаптер LMX: ui.lm2:7285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7285) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7285)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d3986a1d2121be9b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4362 (nuklear: nk_font_atlas_init_custom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4362) · [Адаптер LMX: ui.lm2:7285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7285)

- [`ui\nk_font_atlas_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8673)

  **Форма вызова [`nk_font_atlas_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8673):**

  ```lm2
  ui\nuklear\nk_font_atlas_init_default(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:17777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17777) · [Адаптер LMX: ui.lm2:8656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8656)

  Источник: [nuklear.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4359) · [Адаптер LMX: ui.lm2:8656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8656) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:8656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8656)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3133e2c8868ab7fd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4359 (nuklear: nk_font_atlas_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4359) · [Адаптер LMX: ui.lm2:8656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8656)

- [`ui\nk_font_chinese_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7929)

  **Форма вызова [`nk_font_chinese_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7929):**

  ```lm2
  ui\nuklear\nk_font_chinese_glyph_ranges()
  ```

  **Реализация в заголовке:** [nuklear.h:16974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-16974) · [Адаптер LMX: ui.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7924)

  Источник: [nuklear.h:4354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4354) · [Адаптер LMX: ui.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7924)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a0d61ec036cfb78d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4354 (nuklear: nk_font_chinese_glyph_ranges)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4354) · [Адаптер LMX: ui.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7924)

- [`ui\nk_font_config`](../../docs/core_catalog/bindings/ui.lm2#L1405)

  **Форма вызова [`nk_font_config`](../../docs/core_catalog/bindings/ui.lm2#L1405):**

  ```lm2
  ui\nuklear\nk_font_config(input_pixel_height)
  ```

  **Реализация в заголовке:** [nuklear.h:17755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17755) · [Адаптер LMX: ui.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1400)

  Источник: [nuklear.h:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4364) · [Адаптер LMX: ui.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1400) · [nuklear.h:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4364) · [Адаптер LMX: ui.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1400)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c55e0a5ecff3945d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4364 (nuklear: nk_font_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4364) · [Адаптер LMX: ui.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1400)

- [`ui\nk_font_cyrillic_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7934)

  **Форма вызова [`nk_font_cyrillic_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7934):**

  ```lm2
  ui\nuklear\nk_font_cyrillic_glyph_ranges()
  ```

  **Реализация в заголовке:** [nuklear.h:16987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-16987) · [Адаптер LMX: ui.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7924)

  Источник: [nuklear.h:4355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4355) · [Адаптер LMX: ui.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7924)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_42965cd47e7fdef5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4355 (nuklear: nk_font_cyrillic_glyph_ranges)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4355) · [Адаптер LMX: ui.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7924)

- [`ui\nk_font_default_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7940)

  некоторые диапазоны кодов языковых глифов

  **Форма вызова [`nk_font_default_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7940):**

  ```lm2
  ui\nuklear\nk_font_default_glyph_ranges()
  ```

  <a id="worked-capi_14eb968b7c6df019"></a>
  **Пример на LMX · `nk_font_default_glyph_ranges`**

  Сохраним адрес, возвращённый `nk_font_default_glyph_ranges`, и проверим его перед обращением к данным.

  ```lm2
  const: @ui\nuklear\nk_rune: address := ui\nuklear\nk_font_default_glyph_ranges()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [nuklear.h:16968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-16968) · [Адаптер LMX: ui.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7924)

  Источник: [nuklear.h:4352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4352) · [Адаптер LMX: ui.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7924) · [nuklear.h:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4353) · [Адаптер LMX: ui.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7924)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_14eb968b7c6df019).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4353 (nuklear: nk_font_default_glyph_ranges)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4353) · [Адаптер LMX: ui.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7924)

- [`ui\nk_font_find_glyph`](../../docs/core_catalog/bindings/ui.lm2#L2178)

  **Форма вызова [`nk_font_find_glyph`](../../docs/core_catalog/bindings/ui.lm2#L2178):**

  ```lm2
  ui\nuklear\nk_font_find_glyph(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:17400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17400) · [Адаптер LMX: ui.lm2:2170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2170)

  Источник: [nuklear.h:4377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4377) · [Адаптер LMX: ui.lm2:2170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2170) · [nuklear.h:4316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4316) · [Адаптер LMX: ui.lm2:2170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2170)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5500517c5e5ea639).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4377 (nuklear: nk_font_find_glyph)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4377) · [Адаптер LMX: ui.lm2:2170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2170)

- [`ui\nk_font_korean_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7945)

  **Форма вызова [`nk_font_korean_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7945):**

  ```lm2
  ui\nuklear\nk_font_korean_glyph_ranges()
  ```

  **Реализация в заголовке:** [nuklear.h:16999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-16999) · [Адаптер LMX: ui.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7924)

  Источник: [nuklear.h:4356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4356) · [Адаптер LMX: ui.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7924)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5bb1001f66b73c18).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4356 (nuklear: nk_font_korean_glyph_ranges)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4356) · [Адаптер LMX: ui.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7924)

- [`ui\nk_input_glyph`](../../docs/core_catalog/bindings/ui.lm2#L4729)

  Преобразует закодированную руну Юникода в UTF-8  и копирует результат во внутренний текстовый buffer.

  **Форма вызова [`nk_input_glyph`](../../docs/core_catalog/bindings/ui.lm2#L4729):**

  ```lm2
  ui\nuklear\nk_input_glyph(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: сохраняет до NK_INPUT_MAX byte между `nk_input_begin` и `nk_input_end`.

  ```c
  void nk_input_glyph(struct nk_context *ctx, const nk_glyph g);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:18387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18387) · [Адаптер LMX: ui.lm2:4722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4722)

  Источник: [nuklear.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-926) · [Адаптер LMX: ui.lm2:4722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4722) · [nuklear.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-939) · [Адаптер LMX: ui.lm2:4722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4722)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7a7545ccb702493b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:939 (nuklear: nk_input_glyph)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-939) · [Адаптер LMX: ui.lm2:4722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4722)

- [`ui\nk_style_pop_font`](../../docs/core_catalog/bindings/ui.lm2#L8382)

  **Форма вызова [`nk_style_pop_font`](../../docs/core_catalog/bindings/ui.lm2#L8382):**

  ```lm2
  ui\nuklear\nk_style_pop_font(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:19486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19486) · [Адаптер LMX: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8352)

  Источник: [nuklear.h:3946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3946) · [Адаптер LMX: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8352) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8352)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6b6b41f47e14c91a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3946 (nuklear: nk_style_pop_font)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3946) · [Адаптер LMX: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8352)

- [`ui\nk_style_push_font`](../../docs/core_catalog/bindings/ui.lm2#L6179)

  **Форма вызова [`nk_style_push_font`](../../docs/core_catalog/bindings/ui.lm2#L6179):**

  ```lm2
  ui\nuklear\nk_style_push_font(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:19466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19466) · [Адаптер LMX: ui.lm2:6160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6160)

  Источник: [nuklear.h:3939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3939) · [Адаптер LMX: ui.lm2:6160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6160) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6160)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4a0a2f6e00d6f60c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3939 (nuklear: nk_style_push_font)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3939) · [Адаптер LMX: ui.lm2:6160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6160)

- [`ui\nk_style_set_font`](../../docs/core_catalog/bindings/ui.lm2#L6191)

  **Форма вызова [`nk_style_set_font`](../../docs/core_catalog/bindings/ui.lm2#L6191):**

  ```lm2
  ui\nuklear\nk_style_set_font(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:19453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19453) · [Адаптер LMX: ui.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6183)

  Источник: [nuklear.h:3934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3934) · [Адаптер LMX: ui.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6183) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6183)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9690dc8b64844b99).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3934 (nuklear: nk_style_set_font)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3934) · [Адаптер LMX: ui.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6183)

### Текстовые буферы и преобразования

Буфер удерживает изменяемый текст; операции вставляют, удаляют и читают его части.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`s`), `arg1` (`str`) | Сохраняемый объект nk_str для изменения, чтения или освобождения. |
| `arg2` (`alloc`), `size`, `memory` | Init получает средство выделения памяти и начальную ёмкость в байтах; init_fixed использует переданную memory на size байтов. |
| `arg2` (`str`), `arg3` (`len`), `arg3` (`str`), `arg4` (`len`), `arg3` (`text`) | Append_text_char и insert_at_char читают len байтов входного текста; str-формы читают строку до NUL. Insert_text_char использует len как число кодовых точек UTF-8. |
| `pos`, `len` | At_char/insert_at_char/delete_chars адресуют байты; remove_chars удаляет len байтов с конца. Insert_text_char/insert_str_char выбирает pos по кодовым точкам. |
| `pos`, `unicode`, `len` | At_const выбирает кодовую точку по pos и записывает её в unicode, а длину UTF-8 последовательности в байтах — в len. |
| `s1`, `s2`, `n` | Входные строки для сравнения без учёта регистра; n ограничивает число сравниваемых байтов. |
| `str`, `pattern`, `out_score`, `txt`, `txt_len` | Входной текст и шаблон нечёткого поиска; txt_len задаёт байты текста, out_score принимает оценку совпадения. |
| `str`, `endptr` | Входная числовая строка; endptr принимает адрес первого нераспознанного символа. Strlen возвращает длину входной строки в байтах. |

Nk_str_len возвращает число кодовых точек, nk_str_len_char — число байтов.

- [`ui\nk_str_append_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7363)

  **Форма вызова [`nk_str_append_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7363):**

  ```lm2
  ui\nuklear\nk_str_append_str_char(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:8892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8892) · [Адаптер LMX: ui.lm2:7355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7355)

  Источник: [nuklear.h:4496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4496) · [Адаптер LMX: ui.lm2:7355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7355) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7355)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c5ca31253640f840).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4496 (nuklear: nk_str_append_str_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4496) · [Адаптер LMX: ui.lm2:7355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7355)

- [`ui\nk_str_append_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7385)

  **Форма вызова [`nk_str_append_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7385):**

  ```lm2
  ui\nuklear\nk_str_append_text_char(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:8879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8879) · [Адаптер LMX: ui.lm2:7375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7375)

  Источник: [nuklear.h:4495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4495) · [Адаптер LMX: ui.lm2:7375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7375) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7375)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b08bcf42e0780803).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4495 (nuklear: nk_str_append_text_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4495) · [Адаптер LMX: ui.lm2:7375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7375)

- [`ui\nk_str_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7417)

  **Форма вызова [`nk_str_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7417):**

  ```lm2
  ui\nuklear\nk_str_at_char(input_arg1 input_pos)
  ```

  **Реализация в заголовке:** [nuklear.h:9158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9158) · [Адаптер LMX: ui.lm2:7409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7409)

  Источник: [nuklear.h:4517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4517) · [Адаптер LMX: ui.lm2:7409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7409) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7409)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0aa659f5434cfad8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4517 (nuklear: nk_str_at_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4517) · [Адаптер LMX: ui.lm2:7409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7409)

- [`ui\nk_str_at_char_const`](../../docs/core_catalog/bindings/ui.lm2#L2358)

  **Форма вызова [`nk_str_at_char_const`](../../docs/core_catalog/bindings/ui.lm2#L2358):**

  ```lm2
  ui\nuklear\nk_str_at_char_const(input_arg1 input_pos)
  ```

  **Реализация в заголовке:** [nuklear.h:9201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9201) · [Адаптер LMX: ui.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2350)

  Источник: [nuklear.h:4520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4520) · [Адаптер LMX: ui.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2350) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2350)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_009d8c5143397d56).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4520 (nuklear: nk_str_at_char_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4520) · [Адаптер LMX: ui.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2350)

- [`ui\nk_str_at_const`](../../docs/core_catalog/bindings/ui.lm2#L2387)

  **Форма вызова [`nk_str_at_const`](../../docs/core_catalog/bindings/ui.lm2#L2387):**

  ```lm2
  ui\nuklear\nk_str_at_const(input_arg1 input_pos input_unicode input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9208) · [Адаптер LMX: ui.lm2:2375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2375)

  Источник: [nuklear.h:4521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4521) · [Адаптер LMX: ui.lm2:2375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2375) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:2375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2375)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8ef7f14653648a81).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4521 (nuklear: nk_str_at_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4521) · [Адаптер LMX: ui.lm2:2375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2375)

- [`ui\nk_str_clear`](../../docs/core_catalog/bindings/ui.lm2#L8711)

  **Форма вызова [`nk_str_clear`](../../docs/core_catalog/bindings/ui.lm2#L8711):**

  ```lm2
  ui\nuklear\nk_str_clear(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:9280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9280) · [Адаптер LMX: ui.lm2:8706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8706)

  Источник: [nuklear.h:4492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4492) · [Адаптер LMX: ui.lm2:8706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8706) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:8706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8706)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fe0c7ac3c626f6ef).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4492 (nuklear: nk_str_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4492) · [Адаптер LMX: ui.lm2:8706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8706)

- [`ui\nk_str_delete_chars`](../../docs/core_catalog/bindings/ui.lm2#L7508)

  **Форма вызова [`nk_str_delete_chars`](../../docs/core_catalog/bindings/ui.lm2#L7508):**

  ```lm2
  ui\nuklear\nk_str_delete_chars(input_arg1 input_pos input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9117) · [Адаптер LMX: ui.lm2:7500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7500)

  Источник: [nuklear.h:4514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4514) · [Адаптер LMX: ui.lm2:7500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7500) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7500)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_71d9501b68fa36b2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4514 (nuklear: nk_str_delete_chars)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4514) · [Адаптер LMX: ui.lm2:7500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7500)

- [`ui\nk_str_free`](../../docs/core_catalog/bindings/ui.lm2#L8717)

  **Форма вызова [`nk_str_free`](../../docs/core_catalog/bindings/ui.lm2#L8717):**

  ```lm2
  ui\nuklear\nk_str_free(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:9287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9287) · [Адаптер LMX: ui.lm2:8706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8706)

  Источник: [nuklear.h:4493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4493) · [Адаптер LMX: ui.lm2:8706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8706) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:8706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8706)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b9bac94579067d58).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4493 (nuklear: nk_str_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4493) · [Адаптер LMX: ui.lm2:8706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8706)

- [`ui\nk_str_get`](../../docs/core_catalog/bindings/ui.lm2#L8702)

  **Форма вызова [`nk_str_get`](../../docs/core_catalog/bindings/ui.lm2#L8702):**

  ```lm2
  ui\nuklear\nk_str_get(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:9252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9252) · [Адаптер LMX: ui.lm2:8696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8696)

  Источник: [nuklear.h:4523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4523) · [Адаптер LMX: ui.lm2:8696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8696) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:8696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8696)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_221c7ae77b2a0d45).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4523 (nuklear: nk_str_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4523) · [Адаптер LMX: ui.lm2:8696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8696)

- [`ui\nk_str_get_const`](../../docs/core_catalog/bindings/ui.lm2#L8299)

  **Форма вызова [`nk_str_get_const`](../../docs/core_catalog/bindings/ui.lm2#L8299):**

  ```lm2
  ui\nuklear\nk_str_get_const(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:9259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9259) · [Адаптер LMX: ui.lm2:8293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8293)

  Источник: [nuklear.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4524) · [Адаптер LMX: ui.lm2:8293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8293) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:8293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8293)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8c5438742e7f03ec).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4524 (nuklear: nk_str_get_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4524) · [Адаптер LMX: ui.lm2:8293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8293)

- [`ui\nk_str_init`](../../docs/core_catalog/bindings/ui.lm2#L7622)

  **Форма вызова [`nk_str_init`](../../docs/core_catalog/bindings/ui.lm2#L7622):**

  ```lm2
  ui\nuklear\nk_str_init(input_arg1 input_arg2 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:8867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8867) · [Адаптер LMX: ui.lm2:7612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7612)

  Источник: [nuklear.h:4490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4490) · [Адаптер LMX: ui.lm2:7612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7612) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7612)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5648aa1b78e6d76e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4490 (nuklear: nk_str_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4490) · [Адаптер LMX: ui.lm2:7612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7612)

- [`ui\nk_str_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8723)

  **Форма вызова [`nk_str_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8723):**

  ```lm2
  ui\nuklear\nk_str_init_default(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:8855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8855) · [Адаптер LMX: ui.lm2:8706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8706)

  Источник: [nuklear.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4488) · [Адаптер LMX: ui.lm2:8706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8706) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:8706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8706)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8c7d9a8b063cae77).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4488 (nuklear: nk_str_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4488) · [Адаптер LMX: ui.lm2:8706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8706)

- [`ui\nk_str_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7579)

  **Форма вызова [`nk_str_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7579):**

  ```lm2
  ui\nuklear\nk_str_init_fixed(input_arg1 input_memory input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:8873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8873) · [Адаптер LMX: ui.lm2:7570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7570)

  Источник: [nuklear.h:4491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4491) · [Адаптер LMX: ui.lm2:7570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7570) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7570)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b447b950c2ca3d52).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4491 (nuklear: nk_str_init_fixed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4491) · [Адаптер LMX: ui.lm2:7570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7570)

  <a id="scenario-more_systems_nuklear_utf8_edit"></a>
  **Удалить символ UTF-8 из редакторского буфера**

  Поместим строку «AéB» в строковый буфер Nuklear. В ней три символа, но четыре байта UTF-8: буква é занимает два байта.

  ```lm3
  include: "../bindings/ui.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsNuklearUtf8Edit:
      return: int
      run:
          [32]char: memory
          ui\nuklear\struct_nk_str: text
          ui\nuklear\nk_str_init_fixed(@text @memory[0] 32)
          Standard\assert(ui\nuklear\nk_str_append_text_utf8(@text "AéB" 3) = 3)
          Standard\assert(ui\nuklear\nk_str_len(@text) = 3 && ui\nuklear\nk_str_len_char(@text) = 4)
          ui\nuklear\nk_str_delete_runes(@text 1 1)
          Standard\assert(ui\nuklear\nk_str_len(@text) = 2 && ui\nuklear\nk_str_len_char(@text) = 2)
          Standard\assert(Standard\memcmp(ui\nuklear\nk_str_get_const(@text) "AB" 2) = 0)
          ui\nuklear\nk_str_free(@text)
          Standard\puts("Nuklear UTF-8 edit: A\u00e9B -> AB")
          return: 0
  ```

  Удаление символа с индексом 1 даёт «AB». Счётчики символов и байтов после удаления равны двум.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_nuklear_utf8_edit.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_nuklear_utf8_edit.lm3&lang=ru&ref=main#line-1)

- [`ui\nk_str_insert_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7468)

  **Форма вызова [`nk_str_insert_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7468):**

  ```lm2
  ui\nuklear\nk_str_insert_at_char(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:8958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8958) · [Адаптер LMX: ui.lm2:7456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7456)

  Источник: [nuklear.h:4502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4502) · [Адаптер LMX: ui.lm2:7456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7456) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7456)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d5dd134eaff9f054).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4502 (nuklear: nk_str_insert_at_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4502) · [Адаптер LMX: ui.lm2:7456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7456)

- [`ui\nk_str_insert_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7443)

  **Форма вызова [`nk_str_insert_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7443):**

  ```lm2
  ui\nuklear\nk_str_insert_str_char(input_arg1 input_pos input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:9017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9017) · [Адаптер LMX: ui.lm2:7433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7433)

  Источник: [nuklear.h:4506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4506) · [Адаптер LMX: ui.lm2:7433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7433) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7433)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6300bdbab0fb0972).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4506 (nuklear: nk_str_insert_str_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4506) · [Адаптер LMX: ui.lm2:7433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7433)

- [`ui\nk_str_insert_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7486)

  **Форма вызова [`nk_str_insert_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7486):**

  ```lm2
  ui\nuklear\nk_str_insert_text_char(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:9012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9012) · [Адаптер LMX: ui.lm2:7456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7456)

  Источник: [nuklear.h:4505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4505) · [Адаптер LMX: ui.lm2:7456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7456) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7456)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7019699817a0121f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4505 (nuklear: nk_str_insert_text_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4505) · [Адаптер LMX: ui.lm2:7456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7456)

- [`ui\nk_str_len`](../../docs/core_catalog/bindings/ui.lm2#L8309)

  **Форма вызова [`nk_str_len`](../../docs/core_catalog/bindings/ui.lm2#L8309):**

  ```lm2
  ui\nuklear\nk_str_len(input_arg1)
  ```

  <a id="worked-capi_0d50edddd812c115"></a>
  **Пример на LMX · `nk_str_len`**

  Сравним результат `nk_str_len` с порогом 16, включая саму границу.

  ```lm2
  int: measured := ui\nuklear\nk_str_len(inputStructNkStr1), atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [nuklear.h:9266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9266) · [Адаптер LMX: ui.lm2:8303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8303)

  Источник: [nuklear.h:4525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4525) · [Адаптер LMX: ui.lm2:8303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8303) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:8303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8303)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0d50edddd812c115).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4525 (nuklear: nk_str_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4525) · [Адаптер LMX: ui.lm2:8303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8303)

- [`ui\nk_str_len_char`](../../docs/core_catalog/bindings/ui.lm2#L8315)

  **Форма вызова [`nk_str_len_char`](../../docs/core_catalog/bindings/ui.lm2#L8315):**

  ```lm2
  ui\nuklear\nk_str_len_char(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:9273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9273) · [Адаптер LMX: ui.lm2:8303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8303)

  Источник: [nuklear.h:4526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4526) · [Адаптер LMX: ui.lm2:8303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8303) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:8303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8303)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6d099b19ea273bb1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4526 (nuklear: nk_str_len_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4526) · [Адаптер LMX: ui.lm2:8303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8303)

- [`ui\nk_str_remove_chars`](../../docs/core_catalog/bindings/ui.lm2#L7405)

  **Форма вызова [`nk_str_remove_chars`](../../docs/core_catalog/bindings/ui.lm2#L7405):**

  ```lm2
  ui\nuklear\nk_str_remove_chars(input_arg1 input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9086) · [Адаптер LMX: ui.lm2:7398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7398)

  Источник: [nuklear.h:4512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4512) · [Адаптер LMX: ui.lm2:7398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7398) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7398)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_41ded7d6bd659bac).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4512 (nuklear: nk_str_remove_chars)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4512) · [Адаптер LMX: ui.lm2:7398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7398)

- [`ui\nk_stricmp`](../../docs/core_catalog/bindings/ui.lm2#L960)

  **Форма вызова [`nk_stricmp`](../../docs/core_catalog/bindings/ui.lm2#L960):**

  ```lm2
  ui\nuklear\nk_stricmp(input_s1 input_s2)
  ```

  **Реализация в заголовке:** [nuklear.h:7101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7101) · [Адаптер LMX: ui.lm2:954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-954)

  Источник: [nuklear.h:4069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4069) · [Адаптер LMX: ui.lm2:954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-954) · [nuklear.h:4069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4069) · [Адаптер LMX: ui.lm2:954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-954)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_528ac2690a93368c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4069 (nuklear: nk_stricmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4069) · [Адаптер LMX: ui.lm2:954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-954)

- [`ui\nk_stricmpn`](../../docs/core_catalog/bindings/ui.lm2#L1550)

  **Форма вызова [`nk_stricmpn`](../../docs/core_catalog/bindings/ui.lm2#L1550):**

  ```lm2
  ui\nuklear\nk_stricmpn(input_s1 input_s2 input_n)
  ```

  **Реализация в заголовке:** [nuklear.h:7123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7123) · [Адаптер LMX: ui.lm2:1542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1542)

  Источник: [nuklear.h:4070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4070) · [Адаптер LMX: ui.lm2:1542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1542) · [nuklear.h:4070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4070) · [Адаптер LMX: ui.lm2:1542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1542)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_41dd82314cc43c2f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4070 (nuklear: nk_stricmpn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4070) · [Адаптер LMX: ui.lm2:1542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1542)

- [`ui\nk_strlen`](../../docs/core_catalog/bindings/ui.lm2#L969)

  **Фрагмент исходного примера:**

  ```c
  nk_style_push_float(ctx, &ctx->style.button.rounding, 0);
  nk_layout_row_begin(ctx, NK_STATIC, 20, 3);
  for (i = 0; i < 3; ++i) {
      /* make sure button perfectly fits text */
      const struct nk_user_font *f = ctx->style.font;
      float text_width = f->width(f->userdata, f->height, names[i], nk_strlen(names[i]));
      float widget_width = text_width + 3 * ctx->style.button.padding.x;
      nk_layout_row_push(ctx, widget_width);
      if (current_tab == i) {
          /* active tab gets highlighted */
          struct nk_style_item button_color = ctx->style.button.normal;
          ctx->style.button.normal = ctx->style.button.active;
          current_tab = nk_button_label(ctx, names[i]) ? i: current_tab;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_strlen`](../../docs/core_catalog/bindings/ui.lm2#L969):**

  ```lm2
  ui\nuklear\nk_strlen(input_str)
  ```

  **Реализация в заголовке:** [nuklear.h:7001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7001) · [Адаптер LMX: ui.lm2:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-964)

  Источник: [nuklear.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4068) · [Адаптер LMX: ui.lm2:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-964) · [overview.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-1148)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_de420af4d5515780).

  **По теме:** [DevDocs: strlen (связанная операция C)](https://devdocs.io/c/string/byte/strlen) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4068 (nuklear: nk_strlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4068) · [Адаптер LMX: ui.lm2:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-964)

- [`ui\nk_strmatch_fuzzy_string`](../../docs/core_catalog/bindings/ui.lm2#L1563)

  **Форма вызова [`nk_strmatch_fuzzy_string`](../../docs/core_catalog/bindings/ui.lm2#L1563):**

  ```lm2
  ui\nuklear\nk_strmatch_fuzzy_string(input_str input_pattern input_out_score)
  ```

  **Реализация в заголовке:** [nuklear.h:7308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7308) · [Адаптер LMX: ui.lm2:1555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1555)

  Источник: [nuklear.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4079) · [Адаптер LMX: ui.lm2:1555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1555) · [nuklear.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4079) · [Адаптер LMX: ui.lm2:1555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1555)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4d1435ccfb2d161b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4079 (nuklear: nk_strmatch_fuzzy_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4079) · [Адаптер LMX: ui.lm2:1555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1555)

- [`ui\nk_strmatch_fuzzy_text`](../../docs/core_catalog/bindings/ui.lm2#L1591)

  **Форма вызова [`nk_strmatch_fuzzy_text`](../../docs/core_catalog/bindings/ui.lm2#L1591):**

  ```lm2
  ui\nuklear\nk_strmatch_fuzzy_text(input_txt input_txt_len input_pattern input_out_score)
  ```

  **Реализация в заголовке:** [nuklear.h:7187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7187) · [Адаптер LMX: ui.lm2:1580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1580)

  Источник: [nuklear.h:4080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4080) · [Адаптер LMX: ui.lm2:1580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1580) · [nuklear.h:4080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4080) · [Адаптер LMX: ui.lm2:1580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1580)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_303abd7fd70b68e9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4080 (nuklear: nk_strmatch_fuzzy_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4080) · [Адаптер LMX: ui.lm2:1580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1580)

- [`ui\nk_strtod`](../../docs/core_catalog/bindings/ui.lm2#L1634)

  **Форма вызова [`nk_strtod`](../../docs/core_catalog/bindings/ui.lm2#L1634):**

  ```lm2
  ui\nuklear\nk_strtod(input_str input_endptr)
  ```

  **Реализация в заголовке:** [nuklear.h:7034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7034) · [Адаптер LMX: ui.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1627)

  Источник: [nuklear.h:4076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4076) · [Адаптер LMX: ui.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1627) · [nuklear.h:4076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4076) · [Адаптер LMX: ui.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1627)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_15c7c28291af5bbc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4076 (nuklear: nk_strtod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4076) · [Адаптер LMX: ui.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1627)

- [`ui\nk_strtof`](../../docs/core_catalog/bindings/ui.lm2#L1645)

  **Форма вызова [`nk_strtof`](../../docs/core_catalog/bindings/ui.lm2#L1645):**

  ```lm2
  ui\nuklear\nk_strtof(input_str input_endptr)
  ```

  **Реализация в заголовке:** [nuklear.h:7092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7092) · [Адаптер LMX: ui.lm2:1638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1638)

  Источник: [nuklear.h:4072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4072) · [Адаптер LMX: ui.lm2:1638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1638) · [nuklear.h:4072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4072) · [Адаптер LMX: ui.lm2:1638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1638)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a99b60b3fa344e95).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4072 (nuklear: nk_strtof)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4072) · [Адаптер LMX: ui.lm2:1638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1638)

- [`ui\nk_strtoi`](../../docs/core_catalog/bindings/ui.lm2#L1656)

  **Форма вызова [`nk_strtoi`](../../docs/core_catalog/bindings/ui.lm2#L1656):**

  ```lm2
  ui\nuklear\nk_strtoi(input_str input_endptr)
  ```

  **Реализация в заголовке:** [nuklear.h:7009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7009) · [Адаптер LMX: ui.lm2:1649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1649)

  Источник: [nuklear.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4071) · [Адаптер LMX: ui.lm2:1649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1649) · [nuklear.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4071) · [Адаптер LMX: ui.lm2:1649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1649)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3beaea7a9d583664).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4071 (nuklear: nk_strtoi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4071) · [Адаптер LMX: ui.lm2:1649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1649)

<a id="example-capi_de420af4d5515780"></a>
#### Пример на LMX · `nk_strlen`

Для подписи `LMX` в виде строки C найдём размер буфера копии с завершающим нулём.

```lm2
CaptionStorage:
    const: @char: text
    return: int
    run:
        int: length := ui\nuklear\nk_strlen(text)
        return: length + 1
```

Длина текста равна 3 байтам. Для копии нужен ещё один байт, всего 4.

[`nk_strlen`](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_de420af4d5515780) · [Исходные данные](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2#L52) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2#L66)

**Практические примеры**

- [Удалить символ UTF-8 из редакторского буфера](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#scenario-more_systems_nuklear_utf8_edit)

### UTF-8 и символы

Кодирование и декодирование связывают последовательность байтов с кодовой точкой символа.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`str`), `arg1` (`s`), `str` | Сохраняемый объект nk_str, содержащий UTF-8 текст. |
| `arg2` (`runes`), `arg2` (`text`), `arg3` (`cstr`), `arg3` (`runes`), `arg3` (`text`) | Входной UTF-8 текст либо массив кодовых точек nk_rune. Str-формы завершаются нулём. |
| `arg3` (`len`), `pos`, `len`, `arg4` (`len`) | Позиции и длины операций *_runes и *_text_utf8 считаются в кодовых точках. Исключение insert_at_rune: pos — кодовые точки, len вставляемого cstr — байты. |
| `pos`, `unicode`, `len` | At_rune выбирает кодовую точку по pos, записывает unicode и её длину в байтах через len. |
| `buffer`, `length`, `index`, `unicode`, `len` | Utf_at читает buffer длиной length байтов; index выбирает кодовую точку, выходы unicode/len получают её значение и число байтов. |
| `arg1` (`c`), `arg2` (`u`), `arg3` (`clen`), `arg1` (`u`), `arg2` (`c`) | Utf_decode читает до clen байтов c и записывает кодовую точку u; utf_encode получает u значением и записывает UTF-8 в c ёмкостью clen байтов. |
| `arg1` (`str`), `byte_len` (`len`) | Utf_len читает byte_len байтов входного UTF-8 текста и возвращает число кодовых точек. |

- [`ui\nk_str_append_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7592)

  **Форма вызова [`nk_str_append_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7592):**

  ```lm2
  ui\nuklear\nk_str_append_str_runes(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:8943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8943) · [Адаптер LMX: ui.lm2:7584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7584)

  Источник: [nuklear.h:4500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4500) · [Адаптер LMX: ui.lm2:7584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7584) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7584)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_67f3750148e9ab0d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4500 (nuklear: nk_str_append_str_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4500) · [Адаптер LMX: ui.lm2:7584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7584)

- [`ui\nk_str_append_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7370)

  **Форма вызова [`nk_str_append_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7370):**

  ```lm2
  ui\nuklear\nk_str_append_str_utf8(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:8909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8909) · [Адаптер LMX: ui.lm2:7355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7355)

  Источник: [nuklear.h:4498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4498) · [Адаптер LMX: ui.lm2:7355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7355) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7355)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ab44dee372834552).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4498 (nuklear: nk_str_append_str_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4498) · [Адаптер LMX: ui.lm2:7355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7355)

- [`ui\nk_str_append_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7607)

  **Форма вызова [`nk_str_append_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7607):**

  ```lm2
  ui\nuklear\nk_str_append_text_runes(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:8927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8927) · [Адаптер LMX: ui.lm2:7597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7597)

  Источник: [nuklear.h:4499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4499) · [Адаптер LMX: ui.lm2:7597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7597) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d18ecd9a1ba2b650).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4499 (nuklear: nk_str_append_text_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4499) · [Адаптер LMX: ui.lm2:7597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7597)

- [`ui\nk_str_append_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7393)

  **Форма вызова [`nk_str_append_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7393):**

  ```lm2
  ui\nuklear\nk_str_append_text_utf8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:8897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8897) · [Адаптер LMX: ui.lm2:7375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7375)

  Источник: [nuklear.h:4497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4497) · [Адаптер LMX: ui.lm2:7375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7375) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7375)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b944ea843a35d78a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4497 (nuklear: nk_str_append_text_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4497) · [Адаптер LMX: ui.lm2:7375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7375)

- [`ui\nk_str_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7565)

  **Форма вызова [`nk_str_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7565):**

  ```lm2
  ui\nuklear\nk_str_at_rune(input_arg1 input_pos input_unicode input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9165) · [Адаптер LMX: ui.lm2:7553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7553)

  Источник: [nuklear.h:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4518) · [Адаптер LMX: ui.lm2:7553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7553) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7553)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b0efcf5327eee886).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4518 (nuklear: nk_str_at_rune)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4518) · [Адаптер LMX: ui.lm2:7553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7553)

- [`ui\nk_str_delete_runes`](../../docs/core_catalog/bindings/ui.lm2#L7516)

  **Форма вызова [`nk_str_delete_runes`](../../docs/core_catalog/bindings/ui.lm2#L7516):**

  ```lm2
  ui\nuklear\nk_str_delete_runes(input_arg1 input_pos input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9134) · [Адаптер LMX: ui.lm2:7500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7500)

  Источник: [nuklear.h:4515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4515) · [Адаптер LMX: ui.lm2:7500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7500) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7500)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d03bf49accdd465c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4515 (nuklear: nk_str_delete_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4515) · [Адаптер LMX: ui.lm2:7500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7500)

- [`ui\nk_str_insert_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7477)

  **Форма вызова [`nk_str_insert_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7477):**

  ```lm2
  ui\nuklear\nk_str_insert_at_rune(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:8993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8993) · [Адаптер LMX: ui.lm2:7456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7456)

  Источник: [nuklear.h:4503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4503) · [Адаптер LMX: ui.lm2:7456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7456) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7456)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b50effded4a6df5f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4503 (nuklear: nk_str_insert_at_rune)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4503) · [Адаптер LMX: ui.lm2:7456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7456)

- [`ui\nk_str_insert_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7531)

  **Форма вызова [`nk_str_insert_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7531):**

  ```lm2
  ui\nuklear\nk_str_insert_str_runes(input_arg1 input_pos input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:9071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9071) · [Адаптер LMX: ui.lm2:7521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7521)

  Источник: [nuklear.h:4510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4510) · [Адаптер LMX: ui.lm2:7521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7521) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7521)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_bf437a01d4c32765).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4510 (nuklear: nk_str_insert_str_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4510) · [Адаптер LMX: ui.lm2:7521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7521)

- [`ui\nk_str_insert_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7451)

  **Форма вызова [`nk_str_insert_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7451):**

  ```lm2
  ui\nuklear\nk_str_insert_str_utf8(input_arg1 input_pos input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:9037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9037) · [Адаптер LMX: ui.lm2:7433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7433)

  Источник: [nuklear.h:4508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4508) · [Адаптер LMX: ui.lm2:7433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7433) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7433)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cfba6f4d0a574645).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4508 (nuklear: nk_str_insert_str_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4508) · [Адаптер LMX: ui.lm2:7433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7433)

- [`ui\nk_str_insert_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7548)

  **Форма вызова [`nk_str_insert_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7548):**

  ```lm2
  ui\nuklear\nk_str_insert_text_runes(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:9055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9055) · [Адаптер LMX: ui.lm2:7536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7536)

  Источник: [nuklear.h:4509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4509) · [Адаптер LMX: ui.lm2:7536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7536) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7536)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_55515f68e834d37b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4509 (nuklear: nk_str_insert_text_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4509) · [Адаптер LMX: ui.lm2:7536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7536)

- [`ui\nk_str_insert_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7495)

  **Форма вызова [`nk_str_insert_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7495):**

  ```lm2
  ui\nuklear\nk_str_insert_text_utf8(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:9022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9022) · [Адаптер LMX: ui.lm2:7456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7456)

  Источник: [nuklear.h:4507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4507) · [Адаптер LMX: ui.lm2:7456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7456) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7456)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d4ae6936700f7362).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4507 (nuklear: nk_str_insert_text_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4507) · [Адаптер LMX: ui.lm2:7456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7456)

- [`ui\nk_str_remove_runes`](../../docs/core_catalog/bindings/ui.lm2#L7428)

  **Форма вызова [`nk_str_remove_runes`](../../docs/core_catalog/bindings/ui.lm2#L7428):**

  ```lm2
  ui\nuklear\nk_str_remove_runes(input_str input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9096) · [Адаптер LMX: ui.lm2:7421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7421)

  Источник: [nuklear.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4513) · [Адаптер LMX: ui.lm2:7421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7421) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7421)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_84984517c89e8617).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4513 (nuklear: nk_str_remove_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4513) · [Адаптер LMX: ui.lm2:7421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7421)

- [`ui\nk_str_rune_at`](../../docs/core_catalog/bindings/ui.lm2#L2370)

  **Форма вызова [`nk_str_rune_at`](../../docs/core_catalog/bindings/ui.lm2#L2370):**

  ```lm2
  ui\nuklear\nk_str_rune_at(input_arg1 input_pos)
  ```

  **Реализация в заголовке:** [nuklear.h:9244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9244) · [Адаптер LMX: ui.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2362)

  Источник: [nuklear.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4519) · [Адаптер LMX: ui.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2362) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2362)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c799a8f91cfdb4be).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4519 (nuklear: nk_str_rune_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4519) · [Адаптер LMX: ui.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2362)

- [`ui\nk_utf_at`](../../docs/core_catalog/bindings/ui.lm2#L1608)

  **Форма вызова [`nk_utf_at`](../../docs/core_catalog/bindings/ui.lm2#L1608):**

  ```lm2
  ui\nuklear\nk_utf_at(input_buffer input_length input_index input_unicode input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:8530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8530) · [Адаптер LMX: ui.lm2:1596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1596)

  Источник: [nuklear.h:4089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4089) · [Адаптер LMX: ui.lm2:1596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1596) · [nuklear.h:4089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4089) · [Адаптер LMX: ui.lm2:1596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1596)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ccef0908ebf2c811).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4089 (nuklear: nk_utf_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4089) · [Адаптер LMX: ui.lm2:1596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1596)

- [`ui\nk_utf_decode`](../../docs/core_catalog/bindings/ui.lm2#L1622)

  **Форма вызова [`nk_utf_decode`](../../docs/core_catalog/bindings/ui.lm2#L1622):**

  ```lm2
  ui\nuklear\nk_utf_decode(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:8459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8459) · [Адаптер LMX: ui.lm2:1613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1613)

  Источник: [nuklear.h:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4086) · [Адаптер LMX: ui.lm2:1613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1613) · [nuklear.h:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4086) · [Адаптер LMX: ui.lm2:1613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1613)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_27724940f9cd028a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4086 (nuklear: nk_utf_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4086) · [Адаптер LMX: ui.lm2:1613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1613)

- [`ui\nk_utf_encode`](../../docs/core_catalog/bindings/ui.lm2#L1784)

  **Форма вызова [`nk_utf_encode`](../../docs/core_catalog/bindings/ui.lm2#L1784):**

  ```lm2
  ui\nuklear\nk_utf_encode(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:8492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8492) · [Адаптер LMX: ui.lm2:1775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1775)

  Источник: [nuklear.h:4087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4087) · [Адаптер LMX: ui.lm2:1775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1775) · [nuklear.h:4087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4087) · [Адаптер LMX: ui.lm2:1775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1775)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_40dc31df401139f1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4087 (nuklear: nk_utf_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4087) · [Адаптер LMX: ui.lm2:1775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1775)

- [`ui\nk_utf_len`](../../docs/core_catalog/bindings/ui.lm2#L1575)

  **Форма вызова [`nk_utf_len`](../../docs/core_catalog/bindings/ui.lm2#L1575):**

  ```lm2
  ui\nuklear\nk_utf_len(input_arg1 input_byte_len)
  ```

  <a id="worked-capi_a9639d1458ff17a8"></a>
  **Пример на LMX · `nk_utf_len`**

  Сравним результат `nk_utf_len` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := ui\nuklear\nk_utf_len(inputCharPtr1 byte_len)
      atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [nuklear.h:8507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8507) · [Адаптер LMX: ui.lm2:1568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1568)

  Источник: [nuklear.h:4088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4088) · [Адаптер LMX: ui.lm2:1568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1568) · [nuklear.h:8507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8507) · [Адаптер LMX: ui.lm2:1568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1568)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a9639d1458ff17a8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4088 (nuklear: nk_utf_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4088) · [Адаптер LMX: ui.lm2:1568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1568)

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
