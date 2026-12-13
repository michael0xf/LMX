# Текст, шрифты и редактирование

Текст, шрифты и редактирование — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Вывод текста использует выбранный шрифт и его метрики, а редактирование хранит ещё позицию курсора, выделение и историю изменений. UTF-8-функции переводят байты в символы и обратно; измерение текста определяет место для его вывода.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L9) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L916) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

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

- [`ui\mu_input_text`](../../docs/core_catalog/bindings/ui.lm2#L92)

  **Форма вызова [`mu_input_text`](../../docs/core_catalog/bindings/ui.lm2#L92):**

  ```lm2
  ui\microui\mu_input_text(input_ctx input_text)
  ```

  **Реализация C:** [microui.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-415)

  Источник: [microui.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-245) · [Адаптер LMX: ui.lm2:86](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-86)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_9337684adb90e6e7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:245 (microui: mu_input_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-245) · [Адаптер LMX: ui.lm2:86](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-86)

- [`ui\mu_textbox_ex`](../../docs/core_catalog/bindings/ui.lm2#L503)

  **Форма вызова [`mu_textbox_ex`](../../docs/core_catalog/bindings/ui.lm2#L503):**

  ```lm2
  ui\microui\mu_textbox_ex(input_ctx input_buf input_bufsz input_opt)
  ```

  **Реализация C:** [microui.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-845)

  Источник: [microui.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-282) · [Адаптер LMX: ui.lm2:492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-492) · [microui.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-282) · [Адаптер LMX: ui.lm2:492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-492)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_e01993f4208da50f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:282 (microui: mu_textbox_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-282) · [Адаптер LMX: ui.lm2:492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-492)

- [`ui\mu_textbox_raw`](../../docs/core_catalog/bindings/ui.lm2#L523)

  **Форма вызова [`mu_textbox_raw`](../../docs/core_catalog/bindings/ui.lm2#L523):**

  ```lm2
  ui\microui\mu_textbox_raw(input_ctx input_buf input_bufsz input_id input_r input_opt)
  ```

  **Реализация C:** [microui.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-772)

  Источник: [microui.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-281) · [Адаптер LMX: ui.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-508) · [microui.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-281) · [Адаптер LMX: ui.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-508)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_0a03f7d932efd4b6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:281 (microui: mu_textbox_raw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-281) · [Адаптер LMX: ui.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-508)

- [`ui\nk_edit_buffer`](../../docs/core_catalog/bindings/ui.lm2#L5894)

  **Форма вызова [`nk_edit_buffer`](../../docs/core_catalog/bindings/ui.lm2#L5894):**

  ```lm2
  ui\nuklear\nk_edit_buffer(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:29167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29167) · [Адаптер LMX: ui.lm2:5881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5881)

  Источник: [nuklear.h:3758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3758) · [Адаптер LMX: ui.lm2:5881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5881) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5881)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d2ba97851c86a56d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3758 (nuklear: nk_edit_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3758) · [Адаптер LMX: ui.lm2:5881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5881)

- [`ui\nk_edit_focus`](../../docs/core_catalog/bindings/ui.lm2#L5820)

  **Форма вызова [`nk_edit_focus`](../../docs/core_catalog/bindings/ui.lm2#L5820):**

  ```lm2
  ui\nuklear\nk_edit_focus(input_arg1 input_flags)
  ```

  **Реализация в заголовке:** [nuklear.h:29082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29082) · [Адаптер LMX: ui.lm2:5813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5813)

  Источник: [nuklear.h:3759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3759) · [Адаптер LMX: ui.lm2:5813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5813) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5813)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a9757643aafe22a2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3759 (nuklear: nk_edit_focus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3759) · [Адаптер LMX: ui.lm2:5813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5813)

- [`ui\nk_edit_string`](../../docs/core_catalog/bindings/ui.lm2#L5876)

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

  **Форма вызова [`nk_edit_string`](../../docs/core_catalog/bindings/ui.lm2#L5876):**

  ```lm2
  ui\nuklear\nk_edit_string(input_arg1 input_arg2 input_buffer input_len input_max input_arg6)
  ```

  **Реализация в заголовке:** [nuklear.h:29111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29111) · [Адаптер LMX: ui.lm2:5860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5860)

  Источник: [nuklear.h:3756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3756) · [Адаптер LMX: ui.lm2:5860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5860) · [calculator.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcalculator.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_26512761ebaef3bb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3756 (nuklear: nk_edit_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3756) · [Адаптер LMX: ui.lm2:5860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5860)

- [`ui\nk_edit_string_zero_terminated`](../../docs/core_catalog/bindings/ui.lm2#L5855)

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

  **Форма вызова [`nk_edit_string_zero_terminated`](../../docs/core_catalog/bindings/ui.lm2#L5855):**

  ```lm2
  ui\nuklear\nk_edit_string_zero_terminated(input_arg1 input_arg2 input_buffer input_max input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:29230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29230) · [Адаптер LMX: ui.lm2:5841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5841)

  Источник: [nuklear.h:3757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3757) · [Адаптер LMX: ui.lm2:5841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5841) · [overview.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-962)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5a2d24e97efbe45b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3757 (nuklear: nk_edit_string_zero_terminated)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3757) · [Адаптер LMX: ui.lm2:5841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5841)

- [`ui\nk_edit_unfocus`](../../docs/core_catalog/bindings/ui.lm2#L8588)

  **Форма вызова [`nk_edit_unfocus`](../../docs/core_catalog/bindings/ui.lm2#L8588):**

  ```lm2
  ui\nuklear\nk_edit_unfocus(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:29099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29099) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:3760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3760) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6ec0df1ca23506cd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3760 (nuklear: nk_edit_unfocus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3760) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_filter_ascii`](../../docs/core_catalog/bindings/ui.lm2#L2409)

  **Форма вызова [`nk_filter_ascii`](../../docs/core_catalog/bindings/ui.lm2#L2409):**

  ```lm2
  ui\nuklear\nk_filter_ascii(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28420) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

  Источник: [nuklear.h:4623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4623) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_35acb85a2aa07290).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4623 (nuklear: nk_filter_ascii)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4623) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

- [`ui\nk_filter_binary`](../../docs/core_catalog/bindings/ui.lm2#L2416)

  **Форма вызова [`nk_filter_binary`](../../docs/core_catalog/bindings/ui.lm2#L2416):**

  ```lm2
  ui\nuklear\nk_filter_binary(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28461) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

  Источник: [nuklear.h:4628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4628) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ffcd70ada3b45eba).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4628 (nuklear: nk_filter_binary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4628) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

- [`ui\nk_filter_decimal`](../../docs/core_catalog/bindings/ui.lm2#L2423)

  **Форма вызова [`nk_filter_decimal`](../../docs/core_catalog/bindings/ui.lm2#L2423):**

  ```lm2
  ui\nuklear\nk_filter_decimal(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28435) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

  Источник: [nuklear.h:4625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4625) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8820e8d8ced66def).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4625 (nuklear: nk_filter_decimal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4625) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

- [`ui\nk_filter_default`](../../docs/core_catalog/bindings/ui.lm2#L2431)

  function фильтра

  **Форма вызова [`nk_filter_default`](../../docs/core_catalog/bindings/ui.lm2#L2431):**

  ```lm2
  ui\nuklear\nk_filter_default(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28413) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

  Источник: [nuklear.h:4621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4621) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401) · [nuklear.h:4622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4622) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1da694699efe3bde).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4622 (nuklear: nk_filter_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4622) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

- [`ui\nk_filter_float`](../../docs/core_catalog/bindings/ui.lm2#L2438)

  **Форма вызова [`nk_filter_float`](../../docs/core_catalog/bindings/ui.lm2#L2438):**

  ```lm2
  ui\nuklear\nk_filter_float(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28427) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

  Источник: [nuklear.h:4624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4624) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b5f6b15bd2ddf281).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4624 (nuklear: nk_filter_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4624) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

- [`ui\nk_filter_hex`](../../docs/core_catalog/bindings/ui.lm2#L2445)

  **Форма вызова [`nk_filter_hex`](../../docs/core_catalog/bindings/ui.lm2#L2445):**

  ```lm2
  ui\nuklear\nk_filter_hex(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28443) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

  Источник: [nuklear.h:4626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4626) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_97472ab0156ec510).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4626 (nuklear: nk_filter_hex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4626) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

- [`ui\nk_filter_oct`](../../docs/core_catalog/bindings/ui.lm2#L2452)

  **Форма вызова [`nk_filter_oct`](../../docs/core_catalog/bindings/ui.lm2#L2452):**

  ```lm2
  ui\nuklear\nk_filter_oct(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28453) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

  Источник: [nuklear.h:4627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4627) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d96ecb81144363cc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4627 (nuklear: nk_filter_oct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4627) · [Адаптер LMX: ui.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2401)

- [`ui\nk_strfilter`](../../docs/core_catalog/bindings/ui.lm2#L970)

  **Форма вызова [`nk_strfilter`](../../docs/core_catalog/bindings/ui.lm2#L970):**

  ```lm2
  ui\nuklear\nk_strfilter(input_text input_regexp)
  ```

  **Реализация в заголовке:** [nuklear.h:7170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7170) · [Адаптер LMX: ui.lm2:963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-963)

  Источник: [nuklear.h:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4078) · [Адаптер LMX: ui.lm2:963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-963) · [nuklear.h:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4078) · [Адаптер LMX: ui.lm2:963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-963)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8f8423aaa10bef36).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4078 (nuklear: nk_strfilter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4078) · [Адаптер LMX: ui.lm2:963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-963)

- [`ui\nk_textedit_cut`](../../docs/core_catalog/bindings/ui.lm2#L8871)

  **Форма вызова [`nk_textedit_cut`](../../docs/core_catalog/bindings/ui.lm2#L8871):**

  ```lm2
  ui\nuklear\nk_textedit_cut(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:27697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27697) · [Адаптер LMX: ui.lm2:8865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8865)

  Источник: [nuklear.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4641) · [Адаптер LMX: ui.lm2:8865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8865) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:8865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8865)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7459266e6222238e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4641 (nuklear: nk_textedit_cut)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4641) · [Адаптер LMX: ui.lm2:8865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8865)

- [`ui\nk_textedit_delete`](../../docs/core_catalog/bindings/ui.lm2#L7829)

  **Форма вызова [`nk_textedit_delete`](../../docs/core_catalog/bindings/ui.lm2#L7829):**

  ```lm2
  ui\nuklear\nk_textedit_delete(input_arg1 input_where input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:27584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27584) · [Адаптер LMX: ui.lm2:7820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7820)

  Источник: [nuklear.h:4638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4638) · [Адаптер LMX: ui.lm2:7820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7820) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:7820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7820)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_27c184e6037e4752).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4638 (nuklear: nk_textedit_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4638) · [Адаптер LMX: ui.lm2:7820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7820)

- [`ui\nk_textedit_delete_selection`](../../docs/core_catalog/bindings/ui.lm2#L8880)

  **Форма вызова [`nk_textedit_delete_selection`](../../docs/core_catalog/bindings/ui.lm2#L8880):**

  ```lm2
  ui\nuklear\nk_textedit_delete_selection(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:27592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27592) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

  Источник: [nuklear.h:4639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4639) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6a3c12cecb190f31).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4639 (nuklear: nk_textedit_delete_selection)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4639) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

- [`ui\nk_textedit_free`](../../docs/core_catalog/bindings/ui.lm2#L8886)

  **Форма вызова [`nk_textedit_free`](../../docs/core_catalog/bindings/ui.lm2#L8886):**

  ```lm2
  ui\nuklear\nk_textedit_free(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:28396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28396) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

  Источник: [nuklear.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4636) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_291d19503322b363).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4636 (nuklear: nk_textedit_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4636) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

- [`ui\nk_textedit_init`](../../docs/core_catalog/bindings/ui.lm2#L7858)

  **Форма вызова [`nk_textedit_init`](../../docs/core_catalog/bindings/ui.lm2#L7858):**

  ```lm2
  ui\nuklear\nk_textedit_init(input_arg1 input_arg2 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:28368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28368) · [Адаптер LMX: ui.lm2:7848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7848)

  Источник: [nuklear.h:4634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4634) · [Адаптер LMX: ui.lm2:7848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7848) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:7848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7848)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ce9959ff7819d8ef).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4634 (nuklear: nk_textedit_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4634) · [Адаптер LMX: ui.lm2:7848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7848)

- [`ui\nk_textedit_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8893)

  текстовый редактор

  **Форма вызова [`nk_textedit_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8893):**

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

  **Реализация в заголовке:** [nuklear.h:28379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28379) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

  Источник: [nuklear.h:4630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4630) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875) · [nuklear.h:4632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4632) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7cf94e8ea44d964d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4632 (nuklear: nk_textedit_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4632) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

- [`ui\nk_textedit_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7843)

  **Форма вызова [`nk_textedit_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7843):**

  ```lm2
  ui\nuklear\nk_textedit_init_fixed(input_arg1 input_memory input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:28358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28358) · [Адаптер LMX: ui.lm2:7834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7834)

  Источник: [nuklear.h:4635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4635) · [Адаптер LMX: ui.lm2:7834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7834) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:7834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7834)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f7938f3c7cf151cb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4635 (nuklear: nk_textedit_init_fixed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4635) · [Адаптер LMX: ui.lm2:7834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7834)

- [`ui\nk_textedit_paste`](../../docs/core_catalog/bindings/ui.lm2#L7802)

  **Форма вызова [`nk_textedit_paste`](../../docs/core_catalog/bindings/ui.lm2#L7802):**

  ```lm2
  ui\nuklear\nk_textedit_paste(input_arg1 input_arg2 input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:27710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27710) · [Адаптер LMX: ui.lm2:7792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7792)

  Источник: [nuklear.h:4642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4642) · [Адаптер LMX: ui.lm2:7792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7792) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:7792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7792)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a87f1069cd500e57).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4642 (nuklear: nk_textedit_paste)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4642) · [Адаптер LMX: ui.lm2:7792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7792)

- [`ui\nk_textedit_redo`](../../docs/core_catalog/bindings/ui.lm2#L8899)

  **Форма вызова [`nk_textedit_redo`](../../docs/core_catalog/bindings/ui.lm2#L8899):**

  ```lm2
  ui\nuklear\nk_textedit_redo(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:28263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28263) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

  Источник: [nuklear.h:4644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4644) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_96817f3ca103294e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4644 (nuklear: nk_textedit_redo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4644) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

- [`ui\nk_textedit_select_all`](../../docs/core_catalog/bindings/ui.lm2#L8905)

  **Форма вызова [`nk_textedit_select_all`](../../docs/core_catalog/bindings/ui.lm2#L8905):**

  ```lm2
  ui\nuklear\nk_textedit_select_all(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:28389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28389) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

  Источник: [nuklear.h:4640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4640) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_701196cbfd3ace0e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4640 (nuklear: nk_textedit_select_all)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4640) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

- [`ui\nk_textedit_text`](../../docs/core_catalog/bindings/ui.lm2#L7815)

  **Форма вызова [`nk_textedit_text`](../../docs/core_catalog/bindings/ui.lm2#L7815):**

  ```lm2
  ui\nuklear\nk_textedit_text(input_arg1 input_arg2 input_total_len)
  ```

  **Реализация в заголовке:** [nuklear.h:27735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27735) · [Адаптер LMX: ui.lm2:7806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7806)

  Источник: [nuklear.h:4637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4637) · [Адаптер LMX: ui.lm2:7806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7806) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:7806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7806)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0c53efc7a041b69c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4637 (nuklear: nk_textedit_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4637) · [Адаптер LMX: ui.lm2:7806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7806)

- [`ui\nk_textedit_undo`](../../docs/core_catalog/bindings/ui.lm2#L8911)

  **Форма вызова [`nk_textedit_undo`](../../docs/core_catalog/bindings/ui.lm2#L8911):**

  ```lm2
  ui\nuklear\nk_textedit_undo(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:28196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28196) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

  Источник: [nuklear.h:4643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4643) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c56a09053f5761ed).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4643 (nuklear: nk_textedit_undo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4643) · [Адаптер LMX: ui.lm2:8875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8875)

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

- [`ui\mu_label`](../../docs/core_catalog/bindings/ui.lm2#L98)

  **Форма вызова [`mu_label`](../../docs/core_catalog/bindings/ui.lm2#L98):**

  ```lm2
  ui\microui\mu_label(input_ctx input_text)
  ```

  **Реализация C:** [microui.c:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-727)

  Источник: [microui.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-278) · [Адаптер LMX: ui.lm2:86](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-86)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_7d8e27ce63444cab).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:278 (microui: mu_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-278) · [Адаптер LMX: ui.lm2:86](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-86)

- [`ui\mu_text`](../../docs/core_catalog/bindings/ui.lm2#L104)

  **Форма вызова [`mu_text`](../../docs/core_catalog/bindings/ui.lm2#L104):**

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

  Источник: [microui.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-277) · [Адаптер LMX: ui.lm2:86](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-86)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_e5782e156d4eac67).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:277 (microui: mu_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-277) · [Адаптер LMX: ui.lm2:86](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-86)

- [`ui\nk_label`](../../docs/core_catalog/bindings/ui.lm2#L4217)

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

  **Форма вызова [`nk_label`](../../docs/core_catalog/bindings/ui.lm2#L4217):**

  ```lm2
  ui\nuklear\nk_label(input_arg1 input_arg2 input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24333) · [Адаптер LMX: ui.lm2:4208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4208)

  Источник: [nuklear.h:3360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3360) · [Адаптер LMX: ui.lm2:4208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4208) · [overview.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-128)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cf9b8cffa70c7e72).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3360 (nuklear: nk_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3360) · [Адаптер LMX: ui.lm2:4208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4208)

- [`ui\nk_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L4373)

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

  **Форма вызова [`nk_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L4373):**

  ```lm2
  ui\nuklear\nk_label_colored(input_arg1 input_arg2 input_align input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24338) · [Адаптер LMX: ui.lm2:4362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4362)

  Источник: [nuklear.h:3361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3361) · [Адаптер LMX: ui.lm2:4362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4362) · [overview.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-183)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3a2555cb527745af).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3361 (nuklear: nk_label_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3361) · [Адаптер LMX: ui.lm2:4362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4362)

- [`ui\nk_label_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L4564)

  **Форма вызова [`nk_label_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L4564):**

  ```lm2
  ui\nuklear\nk_label_colored_wrap(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24349) · [Адаптер LMX: ui.lm2:4555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4555)

  Источник: [nuklear.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3363) · [Адаптер LMX: ui.lm2:4555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4555) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4555)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a896947815831ed7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3363 (nuklear: nk_label_colored_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3363) · [Адаптер LMX: ui.lm2:4555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4555)

- [`ui\nk_label_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3151)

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

  **Форма вызова [`nk_label_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3151):**

  ```lm2
  ui\nuklear\nk_label_wrap(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:24344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24344) · [Адаптер LMX: ui.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3144)

  Источник: [nuklear.h:3362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3362) · [Адаптер LMX: ui.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3144) · [overview.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-188)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_07e12c9c4381649b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3362 (nuklear: nk_label_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3362) · [Адаптер LMX: ui.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3144)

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

- [`ui\nk_labelfv`](../../docs/core_catalog/bindings/ui.lm2#L5836)

  **Форма вызова [`nk_labelfv`](../../docs/core_catalog/bindings/ui.lm2#L5836):**

  ```lm2
  ui\nuklear\nk_labelfv(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24262) · [Адаптер LMX: ui.lm2:5825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5825)

  Источник: [nuklear.h:3371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3371) · [Адаптер LMX: ui.lm2:5825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5825) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5825)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1ca64723801b2bc0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3371 (nuklear: nk_labelfv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3371) · [Адаптер LMX: ui.lm2:5825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5825)

- [`ui\nk_labelfv_colored`](../../docs/core_catalog/bindings/ui.lm2#L5912)

  **Форма вызова [`nk_labelfv_colored`](../../docs/core_catalog/bindings/ui.lm2#L5912):**

  ```lm2
  ui\nuklear\nk_labelfv_colored(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:24244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24244) · [Адаптер LMX: ui.lm2:5899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5899)

  Источник: [nuklear.h:3372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3372) · [Адаптер LMX: ui.lm2:5899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5899) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:5899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5899)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9543c4f00706c5f4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3372 (nuklear: nk_labelfv_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3372) · [Адаптер LMX: ui.lm2:5899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5899)

- [`ui\nk_labelfv_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L6596)

  **Форма вызова [`nk_labelfv_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L6596):**

  ```lm2
  ui\nuklear\nk_labelfv_colored_wrap(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24253) · [Адаптер LMX: ui.lm2:6585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6585)

  Источник: [nuklear.h:3374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3374) · [Адаптер LMX: ui.lm2:6585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6585) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6585)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3d2d53c19fab1b17).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3374 (nuklear: nk_labelfv_colored_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3374) · [Адаптер LMX: ui.lm2:6585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6585)

- [`ui\nk_labelfv_wrap`](../../docs/core_catalog/bindings/ui.lm2#L6013)

  **Форма вызова [`nk_labelfv_wrap`](../../docs/core_catalog/bindings/ui.lm2#L6013):**

  ```lm2
  ui\nuklear\nk_labelfv_wrap(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24270) · [Адаптер LMX: ui.lm2:6004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6004)

  Источник: [nuklear.h:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3373) · [Адаптер LMX: ui.lm2:6004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6004) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6004)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8afa410dc11140a2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3373 (nuklear: nk_labelfv_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3373) · [Адаптер LMX: ui.lm2:6004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6004)

- [`ui\nk_link_label`](../../docs/core_catalog/bindings/ui.lm2#L4253)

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

  **Форма вызова [`nk_link_label`](../../docs/core_catalog/bindings/ui.lm2#L4253):**

  ```lm2
  ui\nuklear\nk_link_label(input_arg1 input_title input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24544) · [Адаптер LMX: ui.lm2:4243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4243)

  Источник: [nuklear.h:3389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3389) · [Адаптер LMX: ui.lm2:4243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4243) · [overview.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-197)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_568dfb5b2c633ded).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3389 (nuklear: nk_link_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3389) · [Адаптер LMX: ui.lm2:4243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4243)

- [`ui\nk_link_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L4389)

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

  **Форма вызова [`nk_link_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L4389):**

  ```lm2
  ui\nuklear\nk_link_label_colored(input_arg1 input_title input_align input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24603) · [Адаптер LMX: ui.lm2:4377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4377)

  Источник: [nuklear.h:3399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3399) · [Адаптер LMX: ui.lm2:4377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4377) · [overview.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-203)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7ec7098709a3eb58).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3399 (nuklear: nk_link_label_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3399) · [Адаптер LMX: ui.lm2:4377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4377)

- [`ui\nk_link_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6291)

  **Форма вызова [`nk_link_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6291):**

  ```lm2
  ui\nuklear\nk_link_label_styled(input_arg1 input_arg2 input_title input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24538) · [Адаптер LMX: ui.lm2:6279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6279)

  Источник: [nuklear.h:3391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3391) · [Адаптер LMX: ui.lm2:6279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6279) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6279)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fe74c865ea6def95).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3391 (nuklear: nk_link_label_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3391) · [Адаптер LMX: ui.lm2:6279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6279)

- [`ui\nk_link_text`](../../docs/core_catalog/bindings/ui.lm2#L3779)

  **Форма вызова [`nk_link_text`](../../docs/core_catalog/bindings/ui.lm2#L3779):**

  ```lm2
  ui\nuklear\nk_link_text(input_arg1 input_title input_len input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24531) · [Адаптер LMX: ui.lm2:3767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3767)

  Источник: [nuklear.h:3388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3388) · [Адаптер LMX: ui.lm2:3767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3767) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3767)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_94c50a73d82209bf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3388 (nuklear: nk_link_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3388) · [Адаптер LMX: ui.lm2:3767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3767)

- [`ui\nk_link_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L3911)

  **Форма вызова [`nk_link_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L3911):**

  ```lm2
  ui\nuklear\nk_link_text_colored(input_arg1 input_title input_len input_align input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:24590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24590) · [Адаптер LMX: ui.lm2:3897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3897)

  Источник: [nuklear.h:3398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3398) · [Адаптер LMX: ui.lm2:3897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3897) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3897)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5344749a54a2ff5e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3398 (nuklear: nk_link_text_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3398) · [Адаптер LMX: ui.lm2:3897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3897)

- [`ui\nk_link_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6274)

  **Форма вызова [`nk_link_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6274):**

  ```lm2
  ui\nuklear\nk_link_text_styled(input_arg1 input_arg2 input_title input_len input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24505) · [Адаптер LMX: ui.lm2:6260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6260)

  Источник: [nuklear.h:3390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3390) · [Адаптер LMX: ui.lm2:6260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6260) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6260)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1be9400aaee9ee4c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3390 (nuklear: nk_link_text_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3390) · [Адаптер LMX: ui.lm2:6260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6260)

- [`ui\nk_text`](../../docs/core_catalog/bindings/ui.lm2#L3763)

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

  **Форма вызова [`nk_text`](../../docs/core_catalog/bindings/ui.lm2#L3763):**

  ```lm2
  ui\nuklear\nk_text(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24319) · [Адаптер LMX: ui.lm2:3752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3752)

  Источник: [nuklear.h:3356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3356) · [Адаптер LMX: ui.lm2:3752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3752) · [overview.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e17645f86d713037).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3356 (nuklear: nk_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3356) · [Адаптер LMX: ui.lm2:3752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3752)

- [`ui\nk_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L3893)

  **Форма вызова [`nk_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L3893):**

  ```lm2
  ui\nuklear\nk_text_colored(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:24155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24155) · [Адаптер LMX: ui.lm2:3880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3880)

  Источник: [nuklear.h:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3357) · [Адаптер LMX: ui.lm2:3880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3880) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3880)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fd7a20de933e7e34).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3357 (nuklear: nk_text_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3357) · [Адаптер LMX: ui.lm2:3880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3880)

- [`ui\nk_text_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3517)

  **Форма вызова [`nk_text_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3517):**

  ```lm2
  ui\nuklear\nk_text_wrap(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24326) · [Адаптер LMX: ui.lm2:3508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3508)

  Источник: [nuklear.h:3358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3358) · [Адаптер LMX: ui.lm2:3508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3508) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3508)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_14949e21f7607f62).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3358 (nuklear: nk_text_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3358) · [Адаптер LMX: ui.lm2:3508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3508)

- [`ui\nk_text_wrap_colored`](../../docs/core_catalog/bindings/ui.lm2#L4092)

  **Форма вызова [`nk_text_wrap_colored`](../../docs/core_catalog/bindings/ui.lm2#L4092):**

  ```lm2
  ui\nuklear\nk_text_wrap_colored(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24182) · [Адаптер LMX: ui.lm2:4081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4081)

  Источник: [nuklear.h:3359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3359) · [Адаптер LMX: ui.lm2:4081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4081) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4081)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d696245e1dd2d5bd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3359 (nuklear: nk_text_wrap_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3359) · [Адаптер LMX: ui.lm2:4081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4081)

### Кнопки и переключатели

Кнопка сообщает об активации, а переключатель редактирует состояние выбора.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`), `ctx` | Контекст текущего интерфейса. |
| `title`, `len`, `arg2` (`label`), `arg2` (`text`), `arg3` (`len`), `label`, `text`, `arg2` (`str`) | Текст кнопки/переключателя; text-формы получают len байтов, label-формы — строку до NUL. |
| `arg2` (`style`), `widget_alignment`, `text_alignment`, `align` | Описание стиля и отдельное выравнивание элемента и его подписи. |
| `flags`, `value`, `active`, `active` (`is_active`), `is_active` | Check/option/select принимает текущее состояние значением и возвращает результат. Checkbox/radio/selectable получает указатель и обновляет состояние на месте. У *_flags flags — набор флагов, value — изменяемая маска. |

- [`ui\nk_button_label`](../../docs/core_catalog/bindings/ui.lm2#L3170)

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

  **Форма вызова [`nk_button_label`](../../docs/core_catalog/bindings/ui.lm2#L3170):**

  ```lm2
  ui\nuklear\nk_button_label(input_arg1 input_title)
  ```

  **Реализация в заголовке:** [nuklear.h:25415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25415) · [Адаптер LMX: ui.lm2:3162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3162)

  Источник: [nuklear.h:3406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3406) · [Адаптер LMX: ui.lm2:3162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3162) · [calculator.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcalculator.c&lang=ru#line-27)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5540182530b783ad).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3406 (nuklear: nk_button_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3406) · [Адаптер LMX: ui.lm2:3162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3162)

- [`ui\nk_button_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6119)

  **Форма вызова [`nk_button_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6119):**

  ```lm2
  ui\nuklear\nk_button_label_styled(input_arg1 input_arg2 input_title)
  ```

  **Реализация в заголовке:** [nuklear.h:25410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25410) · [Адаптер LMX: ui.lm2:6108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6108)

  Источник: [nuklear.h:3415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3415) · [Адаптер LMX: ui.lm2:6108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6108) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6108)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8a49bda552f27b8d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3415 (nuklear: nk_button_label_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3415) · [Адаптер LMX: ui.lm2:6108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6108)

- [`ui\nk_button_text`](../../docs/core_catalog/bindings/ui.lm2#L3552)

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

  **Форма вызова [`nk_button_text`](../../docs/core_catalog/bindings/ui.lm2#L3552):**

  ```lm2
  ui\nuklear\nk_button_text(input_arg1 input_title input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:25404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25404) · [Адаптер LMX: ui.lm2:3542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3542)

  Источник: [nuklear.h:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3405) · [Адаптер LMX: ui.lm2:3542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3542) · [calculator.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcalculator.c&lang=ru#line-35)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2d0fbf4f5f440f9f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3405 (nuklear: nk_button_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3405) · [Адаптер LMX: ui.lm2:3542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3542)

- [`ui\nk_button_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6137)

  **Форма вызова [`nk_button_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6137):**

  ```lm2
  ui\nuklear\nk_button_text_styled(input_arg1 input_arg2 input_title input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:25377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25377) · [Адаптер LMX: ui.lm2:6124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6124)

  Источник: [nuklear.h:3414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3414) · [Адаптер LMX: ui.lm2:6124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6124) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6124)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d097665d9fa6207d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3414 (nuklear: nk_button_text_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3414) · [Адаптер LMX: ui.lm2:6124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6124)

- [`ui\nk_check_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4787)

  **Форма вызова [`nk_check_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4787):**

  ```lm2
  ui\nuklear\nk_check_flags_label(input_arg1 input_arg2 input_flags input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:25928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25928) · [Адаптер LMX: ui.lm2:4775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4775)

  Источник: [nuklear.h:3433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3433) · [Адаптер LMX: ui.lm2:4775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4775) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4775)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2e0764138e52335d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3433 (nuklear: nk_check_flags_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3433) · [Адаптер LMX: ui.lm2:4775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4775)

- [`ui\nk_check_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L4148)

  **Форма вызова [`nk_check_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L4148):**

  ```lm2
  ui\nuklear\nk_check_flags_text(input_arg1 input_arg2 input_arg3 input_flags input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:25869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25869) · [Адаптер LMX: ui.lm2:4134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4134)

  Источник: [nuklear.h:3434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3434) · [Адаптер LMX: ui.lm2:4134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4134) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4134)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5033fc37e8d775d8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3434 (nuklear: nk_check_flags_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3434) · [Адаптер LMX: ui.lm2:4134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4134)

- [`ui\nk_check_label`](../../docs/core_catalog/bindings/ui.lm2#L4163)

  **Форма вызова [`nk_check_label`](../../docs/core_catalog/bindings/ui.lm2#L4163):**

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

  **Реализация в заголовке:** [nuklear.h:25924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25924) · [Адаптер LMX: ui.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4153)

  Источник: [nuklear.h:3430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3430) · [Адаптер LMX: ui.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4153) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4153)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b6445d88bd15ac1c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3430 (nuklear: nk_check_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3430) · [Адаптер LMX: ui.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4153)

- [`ui\nk_check_text`](../../docs/core_catalog/bindings/ui.lm2#L3657)

  **Форма вызова [`nk_check_text`](../../docs/core_catalog/bindings/ui.lm2#L3657):**

  ```lm2
  ui\nuklear\nk_check_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:25813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25813) · [Адаптер LMX: ui.lm2:3645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3645)

  Источник: [nuklear.h:3431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3431) · [Адаптер LMX: ui.lm2:3645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3645) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3645)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_93f7f980e8f45c5d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3431 (nuklear: nk_check_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3431) · [Адаптер LMX: ui.lm2:3645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3645)

- [`ui\nk_check_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3687)

  **Форма вызова [`nk_check_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3687):**

  ```lm2
  ui\nuklear\nk_check_text_align(input_arg1 input_arg2 input_arg3 input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25841) · [Адаптер LMX: ui.lm2:3671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3671)

  Источник: [nuklear.h:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3432) · [Адаптер LMX: ui.lm2:3671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3671) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3671)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0805e5b5f48be561).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3432 (nuklear: nk_check_text_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3432) · [Адаптер LMX: ui.lm2:3671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3671)

- [`ui\nk_checkbox_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4550)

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

  **Форма вызова [`nk_checkbox_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4550):**

  ```lm2
  ui\nuklear\nk_checkbox_flags_label(input_arg1 input_arg2 input_flags input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:25941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25941) · [Адаптер LMX: ui.lm2:4538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4538)

  Источник: [nuklear.h:3439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3439) · [Адаптер LMX: ui.lm2:4538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4538) · [overview.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-153)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_18f1794e22b038e3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3439 (nuklear: nk_checkbox_flags_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3439) · [Адаптер LMX: ui.lm2:4538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4538)

- [`ui\nk_checkbox_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L4076)

  **Форма вызова [`nk_checkbox_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L4076):**

  ```lm2
  ui\nuklear\nk_checkbox_flags_text(input_arg1 input_arg2 input_arg3 input_flags input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:25907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25907) · [Адаптер LMX: ui.lm2:4062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4062)

  Источник: [nuklear.h:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3440) · [Адаптер LMX: ui.lm2:4062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4062) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4062)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ee71eed95c34f7af).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3440 (nuklear: nk_checkbox_flags_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3440) · [Адаптер LMX: ui.lm2:4062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4062)

- [`ui\nk_checkbox_label`](../../docs/core_catalog/bindings/ui.lm2#L4480)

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

  **Форма вызова [`nk_checkbox_label`](../../docs/core_catalog/bindings/ui.lm2#L4480):**

  ```lm2
  ui\nuklear\nk_checkbox_label(input_arg1 input_arg2 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:25933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25933) · [Адаптер LMX: ui.lm2:4470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4470)

  Источник: [nuklear.h:3435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3435) · [Адаптер LMX: ui.lm2:4470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4470) · [overview.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-58)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e2b46fb10d451634).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3435 (nuklear: nk_checkbox_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3435) · [Адаптер LMX: ui.lm2:4470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4470)

- [`ui\nk_checkbox_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4506)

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

  **Форма вызова [`nk_checkbox_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4506):**

  ```lm2
  ui\nuklear\nk_checkbox_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25937) · [Адаптер LMX: ui.lm2:4493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4493)

  Источник: [nuklear.h:3436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3436) · [Адаптер LMX: ui.lm2:4493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4493) · [overview.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-281)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b5907a8a2eddd3d4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3436 (nuklear: nk_checkbox_label_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3436) · [Адаптер LMX: ui.lm2:4493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4493)

- [`ui\nk_checkbox_text`](../../docs/core_catalog/bindings/ui.lm2#L4018)

  **Форма вызова [`nk_checkbox_text`](../../docs/core_catalog/bindings/ui.lm2#L4018):**

  ```lm2
  ui\nuklear\nk_checkbox_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:25883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25883) · [Адаптер LMX: ui.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4006)

  Источник: [nuklear.h:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3437) · [Адаптер LMX: ui.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4006) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4006)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_294c93c0a03b23e7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3437 (nuklear: nk_checkbox_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3437) · [Адаптер LMX: ui.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4006)

- [`ui\nk_checkbox_text_align`](../../docs/core_catalog/bindings/ui.lm2#L4047)

  **Форма вызова [`nk_checkbox_text_align`](../../docs/core_catalog/bindings/ui.lm2#L4047):**

  ```lm2
  ui\nuklear\nk_checkbox_text_align(input_ctx input_text input_len input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25895) · [Адаптер LMX: ui.lm2:4032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4032)

  Источник: [nuklear.h:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3438) · [Адаптер LMX: ui.lm2:4032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4032) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4032)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_49ece4d902450412).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3438 (nuklear: nk_checkbox_text_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3438) · [Адаптер LMX: ui.lm2:4032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4032)

- [`ui\nk_option_label`](../../docs/core_catalog/bindings/ui.lm2#L4171)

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

  **Форма вызова [`nk_option_label`](../../docs/core_catalog/bindings/ui.lm2#L4171):**

  ```lm2
  ui\nuklear\nk_option_label(input_arg1 input_arg2 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:26032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26032) · [Адаптер LMX: ui.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4153)

  Источник: [nuklear.h:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3450) · [Адаптер LMX: ui.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4153) · [overview.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-286)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_dd3a8455263e0a03).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3450 (nuklear: nk_option_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3450) · [Адаптер LMX: ui.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4153)

- [`ui\nk_option_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4189)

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

  **Форма вызова [`nk_option_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4189):**

  ```lm2
  ui\nuklear\nk_option_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:26037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26037) · [Адаптер LMX: ui.lm2:4176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4176)

  Источник: [nuklear.h:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3451) · [Адаптер LMX: ui.lm2:4176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4176) · [overview.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-291)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_131e5afb640fe035).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3451 (nuklear: nk_option_label_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3451) · [Адаптер LMX: ui.lm2:4176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4176)

- [`ui\nk_option_text`](../../docs/core_catalog/bindings/ui.lm2#L3666)

  **Форма вызова [`nk_option_text`](../../docs/core_catalog/bindings/ui.lm2#L3666):**

  ```lm2
  ui\nuklear\nk_option_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:25952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25952) · [Адаптер LMX: ui.lm2:3645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3645)

  Источник: [nuklear.h:3452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3452) · [Адаптер LMX: ui.lm2:3645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3645) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3645)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6664d30f4a28e96e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3452 (nuklear: nk_option_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3452) · [Адаптер LMX: ui.lm2:3645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3645)

- [`ui\nk_option_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3706)

  **Форма вызова [`nk_option_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3706):**

  ```lm2
  ui\nuklear\nk_option_text_align(input_ctx input_text input_len input_is_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25980) · [Адаптер LMX: ui.lm2:3691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3691)

  Источник: [nuklear.h:3453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3453) · [Адаптер LMX: ui.lm2:3691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3691) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3691)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7ddaa50ab77d856a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3453 (nuklear: nk_option_text_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3453) · [Адаптер LMX: ui.lm2:3691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3691)

- [`ui\nk_radio_label`](../../docs/core_catalog/bindings/ui.lm2#L4488)

  **Форма вызова [`nk_radio_label`](../../docs/core_catalog/bindings/ui.lm2#L4488):**

  ```lm2
  ui\nuklear\nk_radio_label(input_arg1 input_arg2 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:26042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26042) · [Адаптер LMX: ui.lm2:4470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4470)

  Источник: [nuklear.h:3446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3446) · [Адаптер LMX: ui.lm2:4470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4470) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4470)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_24dc51396ac1ec6f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3446 (nuklear: nk_radio_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3446) · [Адаптер LMX: ui.lm2:4470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4470)

- [`ui\nk_radio_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4515)

  **Форма вызова [`nk_radio_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4515):**

  ```lm2
  ui\nuklear\nk_radio_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:26047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26047) · [Адаптер LMX: ui.lm2:4493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4493)

  Источник: [nuklear.h:3447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3447) · [Адаптер LMX: ui.lm2:4493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4493) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4493)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e56820687cfa7b30).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3447 (nuklear: nk_radio_label_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3447) · [Адаптер LMX: ui.lm2:4493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4493)

- [`ui\nk_radio_text`](../../docs/core_catalog/bindings/ui.lm2#L4027)

  **Форма вызова [`nk_radio_text`](../../docs/core_catalog/bindings/ui.lm2#L4027):**

  ```lm2
  ui\nuklear\nk_radio_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:26008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26008) · [Адаптер LMX: ui.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4006)

  Источник: [nuklear.h:3448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3448) · [Адаптер LMX: ui.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4006) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4006)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1fbbdaafed5aafc4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3448 (nuklear: nk_radio_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3448) · [Адаптер LMX: ui.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4006)

- [`ui\nk_radio_text_align`](../../docs/core_catalog/bindings/ui.lm2#L4057)

  **Форма вызова [`nk_radio_text_align`](../../docs/core_catalog/bindings/ui.lm2#L4057):**

  ```lm2
  ui\nuklear\nk_radio_text_align(input_ctx input_text input_len input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:26020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26020) · [Адаптер LMX: ui.lm2:4032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4032)

  Источник: [nuklear.h:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3449) · [Адаптер LMX: ui.lm2:4032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4032) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4032)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1e80fe78526c0410).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3449 (nuklear: nk_radio_text_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3449) · [Адаптер LMX: ui.lm2:4032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4032)

- [`ui\nk_select_label`](../../docs/core_catalog/bindings/ui.lm2#L4340)

  **Форма вызова [`nk_select_label`](../../docs/core_catalog/bindings/ui.lm2#L4340):**

  ```lm2
  ui\nuklear\nk_select_label(input_arg1 input_arg2 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26358) · [Адаптер LMX: ui.lm2:4328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4328)

  Источник: [nuklear.h:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3466) · [Адаптер LMX: ui.lm2:4328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4328) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4328)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_26eaeb97705499dc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3466 (nuklear: nk_select_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3466) · [Адаптер LMX: ui.lm2:4328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4328)

- [`ui\nk_select_text`](../../docs/core_catalog/bindings/ui.lm2#L3856)

  **Форма вызова [`nk_select_text`](../../docs/core_catalog/bindings/ui.lm2#L3856):**

  ```lm2
  ui\nuklear\nk_select_text(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26344) · [Адаптер LMX: ui.lm2:3842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3842)

  Источник: [nuklear.h:3467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3467) · [Адаптер LMX: ui.lm2:3842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3842) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3842)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2af1cb34b1eae6de).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3467 (nuklear: nk_select_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3467) · [Адаптер LMX: ui.lm2:3842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3842)

- [`ui\nk_selectable_label`](../../docs/core_catalog/bindings/ui.lm2#L4357)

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

  **Форма вызова [`nk_selectable_label`](../../docs/core_catalog/bindings/ui.lm2#L4357):**

  ```lm2
  ui\nuklear\nk_selectable_label(input_arg1 input_arg2 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26349) · [Адаптер LMX: ui.lm2:4345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4345)

  Источник: [nuklear.h:3459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3459) · [Адаптер LMX: ui.lm2:4345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4345) · [overview.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-361)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_21a72346b4434d3f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3459 (nuklear: nk_selectable_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3459) · [Адаптер LMX: ui.lm2:4345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4345)

- [`ui\nk_selectable_text`](../../docs/core_catalog/bindings/ui.lm2#L3875)

  **Форма вызова [`nk_selectable_text`](../../docs/core_catalog/bindings/ui.lm2#L3875):**

  ```lm2
  ui\nuklear\nk_selectable_text(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26252) · [Адаптер LMX: ui.lm2:3861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3861)

  Источник: [nuklear.h:3460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3460) · [Адаптер LMX: ui.lm2:3861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3861) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3861)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d06786296caa69b4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3460 (nuklear: nk_selectable_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3460) · [Адаптер LMX: ui.lm2:3861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3861)

### Меню, popup и списки

Контейнер открывает область выбора и связывает её с текущим элементом интерфейса.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`) | Контекст меню, списка или всплывающей области. |
| `selected`, `arg3` (`len`), `arg2` (`label`), `arg2` (`text`), `title`, `title_len` (`len`), `arg2` (`title`) | Подпись выбранного значения либо пункта. Text-формы получают её длину в байтах. |
| `items_separated_by_zeros`, `selected`, `count` | Входные строки разделены NUL, count задаёт число пунктов. Combo_string получает выбранный индекс значением и возвращает новый; combobox_string обновляет selected через указатель. |
| `size`, `item_height`, `arg3` (`size`) | Высота строки и размер раскрываемого списка/меню. |
| `alignment` (`align`), `arg2` (`flags`), `trigger_bounds`, `align`, `align` (`alignment`) | Align задаёт выравнивание текста. Contextual_begin получает flags и прямоугольник trigger_bounds, в котором открывается контекстное меню. |

- [`ui\nk_combo_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4728)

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

  **Форма вызова [`nk_combo_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4728):**

  ```lm2
  ui\nuklear\nk_combo_begin_label(input_arg1 input_selected input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:30487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30487) · [Адаптер LMX: ui.lm2:4718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4718)

  Источник: [nuklear.h:3804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3804) · [Адаптер LMX: ui.lm2:4718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4718) · [overview.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-479)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_53c0c62f9f7503bf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3804 (nuklear: nk_combo_begin_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3804) · [Адаптер LMX: ui.lm2:4718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4718)

- [`ui\nk_combo_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L4129)

  **Форма вызова [`nk_combo_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L4129):**

  ```lm2
  ui\nuklear\nk_combo_begin_text(input_arg1 input_selected input_arg3 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:30379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30379) · [Адаптер LMX: ui.lm2:4117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4117)

  Источник: [nuklear.h:3803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3803) · [Адаптер LMX: ui.lm2:4117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4117) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4117)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_40fdf2d488d4cbbe).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3803 (nuklear: nk_combo_begin_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3803) · [Адаптер LMX: ui.lm2:4117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4117)

- [`ui\nk_combo_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4231)

  **Форма вызова [`nk_combo_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4231):**

  ```lm2
  ui\nuklear\nk_combo_item_label(input_arg1 input_arg2 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:31003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31003) · [Адаптер LMX: ui.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4221)

  Источник: [nuklear.h:3812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3812) · [Адаптер LMX: ui.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4221) · [nuklear.h:3812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3812) · [Адаптер LMX: ui.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4221)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_76cf8b2d1f4ce806).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3812 (nuklear: nk_combo_item_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3812) · [Адаптер LMX: ui.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4221)

- [`ui\nk_combo_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3748)

  **Форма вызова [`nk_combo_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3748):**

  ```lm2
  ui\nuklear\nk_combo_item_text(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:30998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30998) · [Адаптер LMX: ui.lm2:3736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3736)

  Источник: [nuklear.h:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3813) · [Адаптер LMX: ui.lm2:3736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3736) · [nuklear.h:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3813) · [Адаптер LMX: ui.lm2:3736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3736)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d645d04a0d9b83d3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3813 (nuklear: nk_combo_item_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3813) · [Адаптер LMX: ui.lm2:3736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3736)

- [`ui\nk_combo_string`](../../docs/core_catalog/bindings/ui.lm2#L3640)

  **Форма вызова [`nk_combo_string`](../../docs/core_catalog/bindings/ui.lm2#L3640):**

  ```lm2
  ui\nuklear\nk_combo_string(input_arg1 input_items_separated_by_zeros input_selected input_count input_item_height input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:31108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31108) · [Адаптер LMX: ui.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3624)

  Источник: [nuklear.h:3792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3792) · [Адаптер LMX: ui.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3624) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3624)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ae9e7c1c7cc22229).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3792 (nuklear: nk_combo_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3792) · [Адаптер LMX: ui.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3624)

- [`ui\nk_combobox_string`](../../docs/core_catalog/bindings/ui.lm2#L4465)

  **Форма вызова [`nk_combobox_string`](../../docs/core_catalog/bindings/ui.lm2#L4465):**

  ```lm2
  ui\nuklear\nk_combobox_string(input_arg1 input_items_separated_by_zeros input_selected input_count input_item_height input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:31149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31149) · [Адаптер LMX: ui.lm2:4449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4449)

  Источник: [nuklear.h:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3795) · [Адаптер LMX: ui.lm2:4449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4449) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:4449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4449)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1652549cdc73b70c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3795 (nuklear: nk_combobox_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3795) · [Адаптер LMX: ui.lm2:4449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4449)

- [`ui\nk_contextual_begin`](../../docs/core_catalog/bindings/ui.lm2#L5930)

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

  **Форма вызова [`nk_contextual_begin`](../../docs/core_catalog/bindings/ui.lm2#L5930):**

  ```lm2
  ui\nuklear\nk_contextual_begin(input_arg1 input_arg2 input_arg3 input_trigger_bounds)
  ```

  **Реализация в заголовке:** [nuklear.h:21733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21733) · [Адаптер LMX: ui.lm2:5917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5917)

  Источник: [nuklear.h:3825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3825) · [Адаптер LMX: ui.lm2:5917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5917) · [node_editor.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-320)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4cb6b045dfb82907).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3825 (nuklear: nk_contextual_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3825) · [Адаптер LMX: ui.lm2:5917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5917)

- [`ui\nk_contextual_close`](../../docs/core_catalog/bindings/ui.lm2#L8576)

  **Форма вызова [`nk_contextual_close`](../../docs/core_catalog/bindings/ui.lm2#L8576):**

  ```lm2
  ui\nuklear\nk_contextual_close(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:21904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21904) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:3832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3832) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8b1de52ddfbd8943).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3832 (nuklear: nk_contextual_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3832) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_contextual_end`](../../docs/core_catalog/bindings/ui.lm2#L8582)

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

  **Форма вызова [`nk_contextual_end`](../../docs/core_catalog/bindings/ui.lm2#L8582):**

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

  **Реализация в заголовке:** [nuklear.h:21913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21913) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3833) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [node_editor.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-328)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_de30ae870a43683a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3833 (nuklear: nk_contextual_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3833) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_contextual_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4204)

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

  **Форма вызова [`nk_contextual_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4204):**

  ```lm2
  ui\nuklear\nk_contextual_item_label(input_arg1 input_arg2 input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:21827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21827) · [Адаптер LMX: ui.lm2:4194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4194)

  Источник: [nuklear.h:3827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3827) · [Адаптер LMX: ui.lm2:4194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4194) · [node_editor.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-323)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6c98fba67cb75096).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3827 (nuklear: nk_contextual_item_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3827) · [Адаптер LMX: ui.lm2:4194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4194)

- [`ui\nk_contextual_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3723)

  **Форма вызова [`nk_contextual_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3723):**

  ```lm2
  ui\nuklear\nk_contextual_item_text(input_arg1 input_arg2 input_arg3 input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:21797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21797) · [Адаптер LMX: ui.lm2:3711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3711)

  Источник: [nuklear.h:3826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3826) · [Адаптер LMX: ui.lm2:3711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3711) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3711)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_106788335b145aba).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3826 (nuklear: nk_contextual_item_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3826) · [Адаптер LMX: ui.lm2:3711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3711)

- [`ui\nk_menu_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4426)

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

  **Форма вызова [`nk_menu_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4426):**

  ```lm2
  ui\nuklear\nk_menu_begin_label(input_arg1 input_arg2 input_align input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:22087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22087) · [Адаптер LMX: ui.lm2:4414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4414)

  Источник: [nuklear.h:3861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3861) · [Адаптер LMX: ui.lm2:4414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4414) · [overview.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f5bf541e7b95f252).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3861 (nuklear: nk_menu_begin_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3861) · [Адаптер LMX: ui.lm2:4414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4414)

- [`ui\nk_menu_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L3952)

  **Форма вызова [`nk_menu_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L3952):**

  ```lm2
  ui\nuklear\nk_menu_begin_text(input_arg1 input_title input_title_len input_align input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:22063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22063) · [Адаптер LMX: ui.lm2:3938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3938)

  Источник: [nuklear.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3860) · [Адаптер LMX: ui.lm2:3938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3938) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3938)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c15071c9433d579c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3860 (nuklear: nk_menu_begin_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3860) · [Адаптер LMX: ui.lm2:3938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3938)

- [`ui\nk_menu_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4239)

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

  **Форма вызова [`nk_menu_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4239):**

  ```lm2
  ui\nuklear\nk_menu_item_label(input_arg1 input_arg2 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:22212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22212) · [Адаптер LMX: ui.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4221)

  Источник: [nuklear.h:3869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3869) · [Адаптер LMX: ui.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4221) · [overview.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-52)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_47d4f413bbbf5faa).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3869 (nuklear: nk_menu_item_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3869) · [Адаптер LMX: ui.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4221)

- [`ui\nk_menu_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3732)

  **Форма вызова [`nk_menu_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3732):**

  ```lm2
  ui\nuklear\nk_menu_item_text(input_arg1 input_arg2 input_arg3 input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:22207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22207) · [Адаптер LMX: ui.lm2:3711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3711)

  Источник: [nuklear.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3868) · [Адаптер LMX: ui.lm2:3711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3711) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:3711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3711)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_57450877b75547a0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3868 (nuklear: nk_menu_item_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3868) · [Адаптер LMX: ui.lm2:3711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3711)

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

- [`ui\nk_font_atlas_add`](../../docs/core_catalog/bindings/ui.lm2#L7472)

  **Форма вызова [`nk_font_atlas_add`](../../docs/core_catalog/bindings/ui.lm2#L7472):**

  ```lm2
  ui\nuklear\nk_font_atlas_add(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:17830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17830) · [Адаптер LMX: ui.lm2:7463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7463)

  Источник: [nuklear.h:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4365) · [Адаптер LMX: ui.lm2:7463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7463) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7463)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ae0ce3f9f8bff94a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4365 (nuklear: nk_font_atlas_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4365) · [Адаптер LMX: ui.lm2:7463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7463)

- [`ui\nk_font_atlas_add_compressed`](../../docs/core_catalog/bindings/ui.lm2#L7410)

  **Форма вызова [`nk_font_atlas_add_compressed`](../../docs/core_catalog/bindings/ui.lm2#L7410):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_compressed(input_arg1 input_memory input_size input_height input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:17968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17968) · [Адаптер LMX: ui.lm2:7395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7395)

  Источник: [nuklear.h:4373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4373) · [Адаптер LMX: ui.lm2:7395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7395) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7395)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_588b4bd87727164c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4373 (nuklear: nk_font_atlas_add_compressed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4373) · [Адаптер LMX: ui.lm2:7395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7395)

- [`ui\nk_font_atlas_add_compressed_base85`](../../docs/core_catalog/bindings/ui.lm2#L7342)

  **Форма вызова [`nk_font_atlas_add_compressed_base85`](../../docs/core_catalog/bindings/ui.lm2#L7342):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_compressed_base85(input_arg1 input_data input_height input_config)
  ```

  **Реализация в заголовке:** [nuklear.h:18003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18003) · [Адаптер LMX: ui.lm2:7329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7329)

  Источник: [nuklear.h:4374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4374) · [Адаптер LMX: ui.lm2:7329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7329) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7329)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5e3941c507a1c551).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4374 (nuklear: nk_font_atlas_add_compressed_base85)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4374) · [Адаптер LMX: ui.lm2:7329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7329)

- [`ui\nk_font_atlas_add_default`](../../docs/core_catalog/bindings/ui.lm2#L7375)

  **Форма вызова [`nk_font_atlas_add_default`](../../docs/core_catalog/bindings/ui.lm2#L7375):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_default(input_arg1 input_height input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:18034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18034) · [Адаптер LMX: ui.lm2:7364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7364)

  Источник: [nuklear.h:4367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4367) · [Адаптер LMX: ui.lm2:7364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7364) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7364)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2ee2e31dace481c9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4367 (nuklear: nk_font_atlas_add_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4367) · [Адаптер LMX: ui.lm2:7364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7364)

- [`ui\nk_font_atlas_add_from_file`](../../docs/core_catalog/bindings/ui.lm2#L7359)

  **Форма вызова [`nk_font_atlas_add_from_file`](../../docs/core_catalog/bindings/ui.lm2#L7359):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_from_file(input_atlas input_file_path input_height input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:17942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17942) · [Адаптер LMX: ui.lm2:7346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7346)

  Источник: [nuklear.h:4371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4371) · [Адаптер LMX: ui.lm2:7346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7346) · [nuklear.h:4288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4288) · [Адаптер LMX: ui.lm2:7346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7346)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b5b652c2b1f975c7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4371 (nuklear: nk_font_atlas_add_from_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4371) · [Адаптер LMX: ui.lm2:7346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7346)

- [`ui\nk_font_atlas_add_from_memory`](../../docs/core_catalog/bindings/ui.lm2#L7429)

  **Форма вызова [`nk_font_atlas_add_from_memory`](../../docs/core_catalog/bindings/ui.lm2#L7429):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_from_memory(input_atlas input_memory input_size input_height input_config)
  ```

  **Реализация в заголовке:** [nuklear.h:17917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17917) · [Адаптер LMX: ui.lm2:7414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7414)

  Источник: [nuklear.h:4369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4369) · [Адаптер LMX: ui.lm2:7414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7414) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7414)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_bff94ae6b120038b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4369 (nuklear: nk_font_atlas_add_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4369) · [Адаптер LMX: ui.lm2:7414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7414)

- [`ui\nk_font_atlas_bake`](../../docs/core_catalog/bindings/ui.lm2#L7489)

  **Форма вызова [`nk_font_atlas_bake`](../../docs/core_catalog/bindings/ui.lm2#L7489):**

  ```lm2
  ui\nuklear\nk_font_atlas_bake(input_arg1 input_width input_height input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:18047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18047) · [Адаптер LMX: ui.lm2:7477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7477)

  Источник: [nuklear.h:4375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4375) · [Адаптер LMX: ui.lm2:7477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7477) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7477)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_528070c148d3b8d9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4375 (nuklear: nk_font_atlas_bake)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4375) · [Адаптер LMX: ui.lm2:7477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7477)

- [`ui\nk_font_atlas_begin`](../../docs/core_catalog/bindings/ui.lm2#L8798)

  **Форма вызова [`nk_font_atlas_begin`](../../docs/core_catalog/bindings/ui.lm2#L8798):**

  ```lm2
  ui\nuklear\nk_font_atlas_begin(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:17813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17813) · [Адаптер LMX: ui.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8793)

  Источник: [nuklear.h:4363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4363) · [Адаптер LMX: ui.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8793) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8793)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3ff98ecb6b62586e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4363 (nuklear: nk_font_atlas_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4363) · [Адаптер LMX: ui.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8793)

- [`ui\nk_font_atlas_cleanup`](../../docs/core_catalog/bindings/ui.lm2#L8819)

  **Форма вызова [`nk_font_atlas_cleanup`](../../docs/core_catalog/bindings/ui.lm2#L8819):**

  ```lm2
  ui\nuklear\nk_font_atlas_cleanup(input_atlas)
  ```

  **Реализация в заголовке:** [nuklear.h:18219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18219) · [Адаптер LMX: ui.lm2:8814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8814)

  Источник: [nuklear.h:4378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4378) · [Адаптер LMX: ui.lm2:8814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8814) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:8814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8814)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_225195f93b9f65a6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4378 (nuklear: nk_font_atlas_cleanup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4378) · [Адаптер LMX: ui.lm2:8814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8814)

- [`ui\nk_font_atlas_clear`](../../docs/core_catalog/bindings/ui.lm2#L8804)

  **Форма вызова [`nk_font_atlas_clear`](../../docs/core_catalog/bindings/ui.lm2#L8804):**

  ```lm2
  ui\nuklear\nk_font_atlas_clear(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:18241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18241) · [Адаптер LMX: ui.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8793)

  Источник: [nuklear.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4379) · [Адаптер LMX: ui.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8793) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8793)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a5d1eb8b17162fdf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4379 (nuklear: nk_font_atlas_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4379) · [Адаптер LMX: ui.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8793)

- [`ui\nk_font_atlas_end`](../../docs/core_catalog/bindings/ui.lm2#L7390)

  **Форма вызова [`nk_font_atlas_end`](../../docs/core_catalog/bindings/ui.lm2#L7390):**

  ```lm2
  ui\nuklear\nk_font_atlas_end(input_arg1 input_tex input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:18184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18184) · [Адаптер LMX: ui.lm2:7380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7380)

  Источник: [nuklear.h:4376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4376) · [Адаптер LMX: ui.lm2:7380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7380) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7380)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_961bd8f842e69dda).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4376 (nuklear: nk_font_atlas_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4376) · [Адаптер LMX: ui.lm2:7380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7380)

- [`ui\nk_font_atlas_init`](../../docs/core_catalog/bindings/ui.lm2#L7442)

  **Форма вызова [`nk_font_atlas_init`](../../docs/core_catalog/bindings/ui.lm2#L7442):**

  ```lm2
  ui\nuklear\nk_font_atlas_init(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:17791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17791) · [Адаптер LMX: ui.lm2:7434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7434)

  Источник: [nuklear.h:4361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4361) · [Адаптер LMX: ui.lm2:7434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7434) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7434)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_465a9237e88e7986).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4361 (nuklear: nk_font_atlas_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4361) · [Адаптер LMX: ui.lm2:7434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7434)

- [`ui\nk_font_atlas_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L7458)

  **Форма вызова [`nk_font_atlas_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L7458):**

  ```lm2
  ui\nuklear\nk_font_atlas_init_custom(input_arg1 input_persistent input_transient)
  ```

  **Реализация в заголовке:** [nuklear.h:17801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17801) · [Адаптер LMX: ui.lm2:7447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7447)

  Источник: [nuklear.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4362) · [Адаптер LMX: ui.lm2:7447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7447) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:7447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7447)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d3986a1d2121be9b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4362 (nuklear: nk_font_atlas_init_custom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4362) · [Адаптер LMX: ui.lm2:7447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7447)

- [`ui\nk_font_atlas_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8810)

  **Форма вызова [`nk_font_atlas_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8810):**

  ```lm2
  ui\nuklear\nk_font_atlas_init_default(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:17777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17777) · [Адаптер LMX: ui.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8793)

  Источник: [nuklear.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4359) · [Адаптер LMX: ui.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8793) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [Адаптер LMX: ui.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8793)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3133e2c8868ab7fd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4359 (nuklear: nk_font_atlas_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4359) · [Адаптер LMX: ui.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8793)

- [`ui\nk_font_chinese_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L8066)

  **Форма вызова [`nk_font_chinese_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L8066):**

  ```lm2
  ui\nuklear\nk_font_chinese_glyph_ranges()
  ```

  **Реализация в заголовке:** [nuklear.h:16974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-16974) · [Адаптер LMX: ui.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8061)

  Источник: [nuklear.h:4354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4354) · [Адаптер LMX: ui.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8061)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a0d61ec036cfb78d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4354 (nuklear: nk_font_chinese_glyph_ranges)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4354) · [Адаптер LMX: ui.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8061)

- [`ui\nk_font_config`](../../docs/core_catalog/bindings/ui.lm2#L1362)

  **Форма вызова [`nk_font_config`](../../docs/core_catalog/bindings/ui.lm2#L1362):**

  ```lm2
  ui\nuklear\nk_font_config(input_pixel_height)
  ```

  **Реализация в заголовке:** [nuklear.h:17755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17755) · [Адаптер LMX: ui.lm2:1357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1357)

  Источник: [nuklear.h:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4364) · [Адаптер LMX: ui.lm2:1357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1357) · [nuklear.h:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4364) · [Адаптер LMX: ui.lm2:1357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1357)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c55e0a5ecff3945d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4364 (nuklear: nk_font_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4364) · [Адаптер LMX: ui.lm2:1357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1357)

- [`ui\nk_font_cyrillic_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L8071)

  **Форма вызова [`nk_font_cyrillic_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L8071):**

  ```lm2
  ui\nuklear\nk_font_cyrillic_glyph_ranges()
  ```

  **Реализация в заголовке:** [nuklear.h:16987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-16987) · [Адаптер LMX: ui.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8061)

  Источник: [nuklear.h:4355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4355) · [Адаптер LMX: ui.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8061)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_42965cd47e7fdef5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4355 (nuklear: nk_font_cyrillic_glyph_ranges)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4355) · [Адаптер LMX: ui.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8061)

- [`ui\nk_font_default_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L8077)

  некоторые диапазоны кодов языковых глифов

  **Форма вызова [`nk_font_default_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L8077):**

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

  **Реализация в заголовке:** [nuklear.h:16968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-16968) · [Адаптер LMX: ui.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8061)

  Источник: [nuklear.h:4352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4352) · [Адаптер LMX: ui.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8061) · [nuklear.h:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4353) · [Адаптер LMX: ui.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8061)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_14eb968b7c6df019).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4353 (nuklear: nk_font_default_glyph_ranges)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4353) · [Адаптер LMX: ui.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8061)

- [`ui\nk_font_find_glyph`](../../docs/core_catalog/bindings/ui.lm2#L2187)

  **Форма вызова [`nk_font_find_glyph`](../../docs/core_catalog/bindings/ui.lm2#L2187):**

  ```lm2
  ui\nuklear\nk_font_find_glyph(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:17400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17400) · [Адаптер LMX: ui.lm2:2179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2179)

  Источник: [nuklear.h:4377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4377) · [Адаптер LMX: ui.lm2:2179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2179) · [nuklear.h:4316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4316) · [Адаптер LMX: ui.lm2:2179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2179)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5500517c5e5ea639).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4377 (nuklear: nk_font_find_glyph)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4377) · [Адаптер LMX: ui.lm2:2179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2179)

- [`ui\nk_font_korean_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L8082)

  **Форма вызова [`nk_font_korean_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L8082):**

  ```lm2
  ui\nuklear\nk_font_korean_glyph_ranges()
  ```

  **Реализация в заголовке:** [nuklear.h:16999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-16999) · [Адаптер LMX: ui.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8061)

  Источник: [nuklear.h:4356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4356) · [Адаптер LMX: ui.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8061)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5bb1001f66b73c18).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4356 (nuklear: nk_font_korean_glyph_ranges)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4356) · [Адаптер LMX: ui.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8061)

- [`ui\nk_input_glyph`](../../docs/core_catalog/bindings/ui.lm2#L4837)

  Преобразует закодированную руну Юникода в UTF-8  и копирует результат во внутренний текстовый buffer.

  **Форма вызова [`nk_input_glyph`](../../docs/core_catalog/bindings/ui.lm2#L4837):**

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

  **Реализация в заголовке:** [nuklear.h:18387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18387) · [Адаптер LMX: ui.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4830)

  Источник: [nuklear.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-926) · [Адаптер LMX: ui.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4830) · [nuklear.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-939) · [Адаптер LMX: ui.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4830)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7a7545ccb702493b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:939 (nuklear: nk_input_glyph)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-939) · [Адаптер LMX: ui.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4830)

- [`ui\nk_style_pop_font`](../../docs/core_catalog/bindings/ui.lm2#L8519)

  **Форма вызова [`nk_style_pop_font`](../../docs/core_catalog/bindings/ui.lm2#L8519):**

  ```lm2
  ui\nuklear\nk_style_pop_font(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:19486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19486) · [Адаптер LMX: ui.lm2:8489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8489)

  Источник: [nuklear.h:3946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3946) · [Адаптер LMX: ui.lm2:8489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8489) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:8489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8489)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6b6b41f47e14c91a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3946 (nuklear: nk_style_pop_font)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3946) · [Адаптер LMX: ui.lm2:8489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8489)

- [`ui\nk_style_push_font`](../../docs/core_catalog/bindings/ui.lm2#L6315)

  **Форма вызова [`nk_style_push_font`](../../docs/core_catalog/bindings/ui.lm2#L6315):**

  ```lm2
  ui\nuklear\nk_style_push_font(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:19466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19466) · [Адаптер LMX: ui.lm2:6296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6296)

  Источник: [nuklear.h:3939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3939) · [Адаптер LMX: ui.lm2:6296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6296) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6296)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4a0a2f6e00d6f60c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3939 (nuklear: nk_style_push_font)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3939) · [Адаптер LMX: ui.lm2:6296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6296)

- [`ui\nk_style_set_font`](../../docs/core_catalog/bindings/ui.lm2#L6327)

  **Форма вызова [`nk_style_set_font`](../../docs/core_catalog/bindings/ui.lm2#L6327):**

  ```lm2
  ui\nuklear\nk_style_set_font(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:19453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19453) · [Адаптер LMX: ui.lm2:6319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6319)

  Источник: [nuklear.h:3934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3934) · [Адаптер LMX: ui.lm2:6319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6319) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6319)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9690dc8b64844b99).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3934 (nuklear: nk_style_set_font)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3934) · [Адаптер LMX: ui.lm2:6319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6319)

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

- [`ui\nk_str_append_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7527)

  **Форма вызова [`nk_str_append_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7527):**

  ```lm2
  ui\nuklear\nk_str_append_str_char(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:8892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8892) · [Адаптер LMX: ui.lm2:7519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7519)

  Источник: [nuklear.h:4496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4496) · [Адаптер LMX: ui.lm2:7519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7519) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7519)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c5ca31253640f840).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4496 (nuklear: nk_str_append_str_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4496) · [Адаптер LMX: ui.lm2:7519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7519)

- [`ui\nk_str_append_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7549)

  **Форма вызова [`nk_str_append_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7549):**

  ```lm2
  ui\nuklear\nk_str_append_text_char(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:8879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8879) · [Адаптер LMX: ui.lm2:7539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7539)

  Источник: [nuklear.h:4495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4495) · [Адаптер LMX: ui.lm2:7539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7539) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7539)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b08bcf42e0780803).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4495 (nuklear: nk_str_append_text_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4495) · [Адаптер LMX: ui.lm2:7539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7539)

- [`ui\nk_str_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7581)

  **Форма вызова [`nk_str_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7581):**

  ```lm2
  ui\nuklear\nk_str_at_char(input_arg1 input_pos)
  ```

  **Реализация в заголовке:** [nuklear.h:9158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9158) · [Адаптер LMX: ui.lm2:7573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7573)

  Источник: [nuklear.h:4517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4517) · [Адаптер LMX: ui.lm2:7573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7573) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7573)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0aa659f5434cfad8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4517 (nuklear: nk_str_at_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4517) · [Адаптер LMX: ui.lm2:7573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7573)

- [`ui\nk_str_at_char_const`](../../docs/core_catalog/bindings/ui.lm2#L2367)

  **Форма вызова [`nk_str_at_char_const`](../../docs/core_catalog/bindings/ui.lm2#L2367):**

  ```lm2
  ui\nuklear\nk_str_at_char_const(input_arg1 input_pos)
  ```

  **Реализация в заголовке:** [nuklear.h:9201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9201) · [Адаптер LMX: ui.lm2:2359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2359)

  Источник: [nuklear.h:4520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4520) · [Адаптер LMX: ui.lm2:2359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2359) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:2359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2359)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_009d8c5143397d56).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4520 (nuklear: nk_str_at_char_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4520) · [Адаптер LMX: ui.lm2:2359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2359)

- [`ui\nk_str_at_const`](../../docs/core_catalog/bindings/ui.lm2#L2396)

  **Форма вызова [`nk_str_at_const`](../../docs/core_catalog/bindings/ui.lm2#L2396):**

  ```lm2
  ui\nuklear\nk_str_at_const(input_arg1 input_pos input_unicode input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9208) · [Адаптер LMX: ui.lm2:2384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2384)

  Источник: [nuklear.h:4521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4521) · [Адаптер LMX: ui.lm2:2384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2384) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:2384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2384)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8ef7f14653648a81).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4521 (nuklear: nk_str_at_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4521) · [Адаптер LMX: ui.lm2:2384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2384)

- [`ui\nk_str_clear`](../../docs/core_catalog/bindings/ui.lm2#L8848)

  **Форма вызова [`nk_str_clear`](../../docs/core_catalog/bindings/ui.lm2#L8848):**

  ```lm2
  ui\nuklear\nk_str_clear(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:9280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9280) · [Адаптер LMX: ui.lm2:8843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8843)

  Источник: [nuklear.h:4492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4492) · [Адаптер LMX: ui.lm2:8843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8843) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:8843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8843)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fe0c7ac3c626f6ef).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4492 (nuklear: nk_str_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4492) · [Адаптер LMX: ui.lm2:8843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8843)

- [`ui\nk_str_delete_chars`](../../docs/core_catalog/bindings/ui.lm2#L7673)

  **Форма вызова [`nk_str_delete_chars`](../../docs/core_catalog/bindings/ui.lm2#L7673):**

  ```lm2
  ui\nuklear\nk_str_delete_chars(input_arg1 input_pos input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9117) · [Адаптер LMX: ui.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7664)

  Источник: [nuklear.h:4514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4514) · [Адаптер LMX: ui.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7664) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7664)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_71d9501b68fa36b2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4514 (nuklear: nk_str_delete_chars)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4514) · [Адаптер LMX: ui.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7664)

- [`ui\nk_str_free`](../../docs/core_catalog/bindings/ui.lm2#L8854)

  **Форма вызова [`nk_str_free`](../../docs/core_catalog/bindings/ui.lm2#L8854):**

  ```lm2
  ui\nuklear\nk_str_free(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:9287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9287) · [Адаптер LMX: ui.lm2:8843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8843)

  Источник: [nuklear.h:4493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4493) · [Адаптер LMX: ui.lm2:8843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8843) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:8843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8843)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b9bac94579067d58).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4493 (nuklear: nk_str_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4493) · [Адаптер LMX: ui.lm2:8843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8843)

- [`ui\nk_str_get`](../../docs/core_catalog/bindings/ui.lm2#L8839)

  **Форма вызова [`nk_str_get`](../../docs/core_catalog/bindings/ui.lm2#L8839):**

  ```lm2
  ui\nuklear\nk_str_get(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:9252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9252) · [Адаптер LMX: ui.lm2:8833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8833)

  Источник: [nuklear.h:4523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4523) · [Адаптер LMX: ui.lm2:8833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8833) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:8833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8833)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_221c7ae77b2a0d45).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4523 (nuklear: nk_str_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4523) · [Адаптер LMX: ui.lm2:8833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8833)

- [`ui\nk_str_get_const`](../../docs/core_catalog/bindings/ui.lm2#L8436)

  **Форма вызова [`nk_str_get_const`](../../docs/core_catalog/bindings/ui.lm2#L8436):**

  ```lm2
  ui\nuklear\nk_str_get_const(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:9259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9259) · [Адаптер LMX: ui.lm2:8430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8430)

  Источник: [nuklear.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4524) · [Адаптер LMX: ui.lm2:8430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8430) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:8430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8430)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8c5438742e7f03ec).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4524 (nuklear: nk_str_get_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4524) · [Адаптер LMX: ui.lm2:8430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8430)

- [`ui\nk_str_init`](../../docs/core_catalog/bindings/ui.lm2#L7787)

  **Форма вызова [`nk_str_init`](../../docs/core_catalog/bindings/ui.lm2#L7787):**

  ```lm2
  ui\nuklear\nk_str_init(input_arg1 input_arg2 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:8867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8867) · [Адаптер LMX: ui.lm2:7777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7777)

  Источник: [nuklear.h:4490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4490) · [Адаптер LMX: ui.lm2:7777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7777) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7777)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5648aa1b78e6d76e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4490 (nuklear: nk_str_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4490) · [Адаптер LMX: ui.lm2:7777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7777)

- [`ui\nk_str_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8860)

  **Форма вызова [`nk_str_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8860):**

  ```lm2
  ui\nuklear\nk_str_init_default(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:8855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8855) · [Адаптер LMX: ui.lm2:8843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8843)

  Источник: [nuklear.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4488) · [Адаптер LMX: ui.lm2:8843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8843) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:8843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8843)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8c7d9a8b063cae77).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4488 (nuklear: nk_str_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4488) · [Адаптер LMX: ui.lm2:8843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8843)

- [`ui\nk_str_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7744)

  **Форма вызова [`nk_str_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7744):**

  ```lm2
  ui\nuklear\nk_str_init_fixed(input_arg1 input_memory input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:8873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8873) · [Адаптер LMX: ui.lm2:7735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7735)

  Источник: [nuklear.h:4491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4491) · [Адаптер LMX: ui.lm2:7735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7735) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7735)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b447b950c2ca3d52).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4491 (nuklear: nk_str_init_fixed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4491) · [Адаптер LMX: ui.lm2:7735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7735)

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

- [`ui\nk_str_insert_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7632)

  **Форма вызова [`nk_str_insert_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7632):**

  ```lm2
  ui\nuklear\nk_str_insert_at_char(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:8958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8958) · [Адаптер LMX: ui.lm2:7620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7620)

  Источник: [nuklear.h:4502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4502) · [Адаптер LMX: ui.lm2:7620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7620) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7620)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d5dd134eaff9f054).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4502 (nuklear: nk_str_insert_at_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4502) · [Адаптер LMX: ui.lm2:7620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7620)

- [`ui\nk_str_insert_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7607)

  **Форма вызова [`nk_str_insert_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7607):**

  ```lm2
  ui\nuklear\nk_str_insert_str_char(input_arg1 input_pos input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:9017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9017) · [Адаптер LMX: ui.lm2:7597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7597)

  Источник: [nuklear.h:4506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4506) · [Адаптер LMX: ui.lm2:7597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7597) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6300bdbab0fb0972).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4506 (nuklear: nk_str_insert_str_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4506) · [Адаптер LMX: ui.lm2:7597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7597)

- [`ui\nk_str_insert_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7650)

  **Форма вызова [`nk_str_insert_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7650):**

  ```lm2
  ui\nuklear\nk_str_insert_text_char(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:9012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9012) · [Адаптер LMX: ui.lm2:7620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7620)

  Источник: [nuklear.h:4505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4505) · [Адаптер LMX: ui.lm2:7620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7620) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7620)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7019699817a0121f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4505 (nuklear: nk_str_insert_text_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4505) · [Адаптер LMX: ui.lm2:7620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7620)

- [`ui\nk_str_len`](../../docs/core_catalog/bindings/ui.lm2#L8446)

  **Форма вызова [`nk_str_len`](../../docs/core_catalog/bindings/ui.lm2#L8446):**

  ```lm2
  ui\nuklear\nk_str_len(input_arg1)
  ```

  <a id="worked-capi_0d50edddd812c115"></a>
  **Пример на LMX · `nk_str_len`**

  Сравним результат `nk_str_len` с порогом 16, включая саму границу.

  ```lm2
  int: measured := ui\nuklear\nk_str_len(inputStructNkStr1)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [nuklear.h:9266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9266) · [Адаптер LMX: ui.lm2:8440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8440)

  Источник: [nuklear.h:4525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4525) · [Адаптер LMX: ui.lm2:8440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8440) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:8440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8440)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0d50edddd812c115).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4525 (nuklear: nk_str_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4525) · [Адаптер LMX: ui.lm2:8440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8440)

- [`ui\nk_str_len_char`](../../docs/core_catalog/bindings/ui.lm2#L8452)

  **Форма вызова [`nk_str_len_char`](../../docs/core_catalog/bindings/ui.lm2#L8452):**

  ```lm2
  ui\nuklear\nk_str_len_char(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:9273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9273) · [Адаптер LMX: ui.lm2:8440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8440)

  Источник: [nuklear.h:4526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4526) · [Адаптер LMX: ui.lm2:8440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8440) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:8440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8440)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6d099b19ea273bb1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4526 (nuklear: nk_str_len_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4526) · [Адаптер LMX: ui.lm2:8440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8440)

- [`ui\nk_str_remove_chars`](../../docs/core_catalog/bindings/ui.lm2#L7569)

  **Форма вызова [`nk_str_remove_chars`](../../docs/core_catalog/bindings/ui.lm2#L7569):**

  ```lm2
  ui\nuklear\nk_str_remove_chars(input_arg1 input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9086) · [Адаптер LMX: ui.lm2:7562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7562)

  Источник: [nuklear.h:4512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4512) · [Адаптер LMX: ui.lm2:7562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7562) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7562)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_41ded7d6bd659bac).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4512 (nuklear: nk_str_remove_chars)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4512) · [Адаптер LMX: ui.lm2:7562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7562)

- [`ui\nk_stricmp`](../../docs/core_catalog/bindings/ui.lm2#L950)

  **Форма вызова [`nk_stricmp`](../../docs/core_catalog/bindings/ui.lm2#L950):**

  ```lm2
  ui\nuklear\nk_stricmp(input_s1 input_s2)
  ```

  **Реализация в заголовке:** [nuklear.h:7101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7101) · [Адаптер LMX: ui.lm2:943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-943)

  Источник: [nuklear.h:4069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4069) · [Адаптер LMX: ui.lm2:943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-943) · [nuklear.h:4069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4069) · [Адаптер LMX: ui.lm2:943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-943)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_528ac2690a93368c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4069 (nuklear: nk_stricmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4069) · [Адаптер LMX: ui.lm2:943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-943)

- [`ui\nk_stricmpn`](../../docs/core_catalog/bindings/ui.lm2#L1531)

  **Форма вызова [`nk_stricmpn`](../../docs/core_catalog/bindings/ui.lm2#L1531):**

  ```lm2
  ui\nuklear\nk_stricmpn(input_s1 input_s2 input_n)
  ```

  **Реализация в заголовке:** [nuklear.h:7123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7123) · [Адаптер LMX: ui.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1522)

  Источник: [nuklear.h:4070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4070) · [Адаптер LMX: ui.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1522) · [nuklear.h:4070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4070) · [Адаптер LMX: ui.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1522)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_41dd82314cc43c2f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4070 (nuklear: nk_stricmpn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4070) · [Адаптер LMX: ui.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1522)

- [`ui\nk_strlen`](../../docs/core_catalog/bindings/ui.lm2#L959)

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

  **Форма вызова [`nk_strlen`](../../docs/core_catalog/bindings/ui.lm2#L959):**

  ```lm2
  ui\nuklear\nk_strlen(input_str)
  ```

  **Реализация в заголовке:** [nuklear.h:7001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7001) · [Адаптер LMX: ui.lm2:954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-954)

  Источник: [nuklear.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4068) · [Адаптер LMX: ui.lm2:954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-954) · [overview.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-1148)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_de420af4d5515780).

  **По теме:** [DevDocs: strlen (связанная операция C)](https://devdocs.io/c/string/byte/strlen) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4068 (nuklear: nk_strlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4068) · [Адаптер LMX: ui.lm2:954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-954)

- [`ui\nk_strmatch_fuzzy_string`](../../docs/core_catalog/bindings/ui.lm2#L1545)

  **Форма вызова [`nk_strmatch_fuzzy_string`](../../docs/core_catalog/bindings/ui.lm2#L1545):**

  ```lm2
  ui\nuklear\nk_strmatch_fuzzy_string(input_str input_pattern input_out_score)
  ```

  **Реализация в заголовке:** [nuklear.h:7308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7308) · [Адаптер LMX: ui.lm2:1536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1536)

  Источник: [nuklear.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4079) · [Адаптер LMX: ui.lm2:1536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1536) · [nuklear.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4079) · [Адаптер LMX: ui.lm2:1536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1536)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4d1435ccfb2d161b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4079 (nuklear: nk_strmatch_fuzzy_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4079) · [Адаптер LMX: ui.lm2:1536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1536)

- [`ui\nk_strmatch_fuzzy_text`](../../docs/core_catalog/bindings/ui.lm2#L1573)

  **Форма вызова [`nk_strmatch_fuzzy_text`](../../docs/core_catalog/bindings/ui.lm2#L1573):**

  ```lm2
  ui\nuklear\nk_strmatch_fuzzy_text(input_txt input_txt_len input_pattern input_out_score)
  ```

  **Реализация в заголовке:** [nuklear.h:7187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7187) · [Адаптер LMX: ui.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1562)

  Источник: [nuklear.h:4080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4080) · [Адаптер LMX: ui.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1562) · [nuklear.h:4080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4080) · [Адаптер LMX: ui.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1562)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_303abd7fd70b68e9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4080 (nuklear: nk_strmatch_fuzzy_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4080) · [Адаптер LMX: ui.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1562)

- [`ui\nk_strtod`](../../docs/core_catalog/bindings/ui.lm2#L1617)

  **Форма вызова [`nk_strtod`](../../docs/core_catalog/bindings/ui.lm2#L1617):**

  ```lm2
  ui\nuklear\nk_strtod(input_str input_endptr)
  ```

  **Реализация в заголовке:** [nuklear.h:7034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7034) · [Адаптер LMX: ui.lm2:1610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1610)

  Источник: [nuklear.h:4076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4076) · [Адаптер LMX: ui.lm2:1610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1610) · [nuklear.h:4076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4076) · [Адаптер LMX: ui.lm2:1610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1610)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_15c7c28291af5bbc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4076 (nuklear: nk_strtod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4076) · [Адаптер LMX: ui.lm2:1610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1610)

- [`ui\nk_strtof`](../../docs/core_catalog/bindings/ui.lm2#L1628)

  **Форма вызова [`nk_strtof`](../../docs/core_catalog/bindings/ui.lm2#L1628):**

  ```lm2
  ui\nuklear\nk_strtof(input_str input_endptr)
  ```

  **Реализация в заголовке:** [nuklear.h:7092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7092) · [Адаптер LMX: ui.lm2:1621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1621)

  Источник: [nuklear.h:4072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4072) · [Адаптер LMX: ui.lm2:1621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1621) · [nuklear.h:4072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4072) · [Адаптер LMX: ui.lm2:1621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1621)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a99b60b3fa344e95).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4072 (nuklear: nk_strtof)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4072) · [Адаптер LMX: ui.lm2:1621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1621)

- [`ui\nk_strtoi`](../../docs/core_catalog/bindings/ui.lm2#L1639)

  **Форма вызова [`nk_strtoi`](../../docs/core_catalog/bindings/ui.lm2#L1639):**

  ```lm2
  ui\nuklear\nk_strtoi(input_str input_endptr)
  ```

  **Реализация в заголовке:** [nuklear.h:7009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7009) · [Адаптер LMX: ui.lm2:1632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1632)

  Источник: [nuklear.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4071) · [Адаптер LMX: ui.lm2:1632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1632) · [nuklear.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4071) · [Адаптер LMX: ui.lm2:1632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1632)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3beaea7a9d583664).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4071 (nuklear: nk_strtoi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4071) · [Адаптер LMX: ui.lm2:1632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1632)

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

[`nk_strlen`](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_de420af4d5515780) · [Исходные данные](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2#L46) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2#L59)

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

- [`ui\nk_str_append_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7757)

  **Форма вызова [`nk_str_append_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7757):**

  ```lm2
  ui\nuklear\nk_str_append_str_runes(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:8943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8943) · [Адаптер LMX: ui.lm2:7749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7749)

  Источник: [nuklear.h:4500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4500) · [Адаптер LMX: ui.lm2:7749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7749) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7749)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_67f3750148e9ab0d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4500 (nuklear: nk_str_append_str_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4500) · [Адаптер LMX: ui.lm2:7749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7749)

- [`ui\nk_str_append_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7534)

  **Форма вызова [`nk_str_append_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7534):**

  ```lm2
  ui\nuklear\nk_str_append_str_utf8(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:8909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8909) · [Адаптер LMX: ui.lm2:7519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7519)

  Источник: [nuklear.h:4498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4498) · [Адаптер LMX: ui.lm2:7519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7519) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7519)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ab44dee372834552).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4498 (nuklear: nk_str_append_str_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4498) · [Адаптер LMX: ui.lm2:7519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7519)

- [`ui\nk_str_append_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7772)

  **Форма вызова [`nk_str_append_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7772):**

  ```lm2
  ui\nuklear\nk_str_append_text_runes(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:8927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8927) · [Адаптер LMX: ui.lm2:7762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7762)

  Источник: [nuklear.h:4499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4499) · [Адаптер LMX: ui.lm2:7762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7762) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7762)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d18ecd9a1ba2b650).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4499 (nuklear: nk_str_append_text_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4499) · [Адаптер LMX: ui.lm2:7762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7762)

- [`ui\nk_str_append_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7557)

  **Форма вызова [`nk_str_append_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7557):**

  ```lm2
  ui\nuklear\nk_str_append_text_utf8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:8897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8897) · [Адаптер LMX: ui.lm2:7539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7539)

  Источник: [nuklear.h:4497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4497) · [Адаптер LMX: ui.lm2:7539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7539) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7539)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b944ea843a35d78a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4497 (nuklear: nk_str_append_text_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4497) · [Адаптер LMX: ui.lm2:7539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7539)

- [`ui\nk_str_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7730)

  **Форма вызова [`nk_str_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7730):**

  ```lm2
  ui\nuklear\nk_str_at_rune(input_arg1 input_pos input_unicode input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9165) · [Адаптер LMX: ui.lm2:7718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7718)

  Источник: [nuklear.h:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4518) · [Адаптер LMX: ui.lm2:7718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7718) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7718)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b0efcf5327eee886).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4518 (nuklear: nk_str_at_rune)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4518) · [Адаптер LMX: ui.lm2:7718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7718)

- [`ui\nk_str_delete_runes`](../../docs/core_catalog/bindings/ui.lm2#L7681)

  **Форма вызова [`nk_str_delete_runes`](../../docs/core_catalog/bindings/ui.lm2#L7681):**

  ```lm2
  ui\nuklear\nk_str_delete_runes(input_arg1 input_pos input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9134) · [Адаптер LMX: ui.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7664)

  Источник: [nuklear.h:4515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4515) · [Адаптер LMX: ui.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7664) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7664)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d03bf49accdd465c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4515 (nuklear: nk_str_delete_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4515) · [Адаптер LMX: ui.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7664)

- [`ui\nk_str_insert_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7641)

  **Форма вызова [`nk_str_insert_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7641):**

  ```lm2
  ui\nuklear\nk_str_insert_at_rune(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:8993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8993) · [Адаптер LMX: ui.lm2:7620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7620)

  Источник: [nuklear.h:4503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4503) · [Адаптер LMX: ui.lm2:7620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7620) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7620)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b50effded4a6df5f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4503 (nuklear: nk_str_insert_at_rune)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4503) · [Адаптер LMX: ui.lm2:7620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7620)

- [`ui\nk_str_insert_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7696)

  **Форма вызова [`nk_str_insert_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7696):**

  ```lm2
  ui\nuklear\nk_str_insert_str_runes(input_arg1 input_pos input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:9071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9071) · [Адаптер LMX: ui.lm2:7686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7686)

  Источник: [nuklear.h:4510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4510) · [Адаптер LMX: ui.lm2:7686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7686) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7686)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_bf437a01d4c32765).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4510 (nuklear: nk_str_insert_str_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4510) · [Адаптер LMX: ui.lm2:7686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7686)

- [`ui\nk_str_insert_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7615)

  **Форма вызова [`nk_str_insert_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7615):**

  ```lm2
  ui\nuklear\nk_str_insert_str_utf8(input_arg1 input_pos input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:9037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9037) · [Адаптер LMX: ui.lm2:7597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7597)

  Источник: [nuklear.h:4508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4508) · [Адаптер LMX: ui.lm2:7597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7597) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cfba6f4d0a574645).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4508 (nuklear: nk_str_insert_str_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4508) · [Адаптер LMX: ui.lm2:7597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7597)

- [`ui\nk_str_insert_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7713)

  **Форма вызова [`nk_str_insert_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7713):**

  ```lm2
  ui\nuklear\nk_str_insert_text_runes(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:9055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9055) · [Адаптер LMX: ui.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7701)

  Источник: [nuklear.h:4509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4509) · [Адаптер LMX: ui.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7701) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7701)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_55515f68e834d37b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4509 (nuklear: nk_str_insert_text_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4509) · [Адаптер LMX: ui.lm2:7701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7701)

- [`ui\nk_str_insert_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7659)

  **Форма вызова [`nk_str_insert_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7659):**

  ```lm2
  ui\nuklear\nk_str_insert_text_utf8(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:9022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9022) · [Адаптер LMX: ui.lm2:7620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7620)

  Источник: [nuklear.h:4507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4507) · [Адаптер LMX: ui.lm2:7620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7620) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7620)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d4ae6936700f7362).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4507 (nuklear: nk_str_insert_text_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4507) · [Адаптер LMX: ui.lm2:7620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7620)

- [`ui\nk_str_remove_runes`](../../docs/core_catalog/bindings/ui.lm2#L7592)

  **Форма вызова [`nk_str_remove_runes`](../../docs/core_catalog/bindings/ui.lm2#L7592):**

  ```lm2
  ui\nuklear\nk_str_remove_runes(input_str input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9096) · [Адаптер LMX: ui.lm2:7585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7585)

  Источник: [nuklear.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4513) · [Адаптер LMX: ui.lm2:7585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7585) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:7585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7585)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_84984517c89e8617).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4513 (nuklear: nk_str_remove_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4513) · [Адаптер LMX: ui.lm2:7585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7585)

- [`ui\nk_str_rune_at`](../../docs/core_catalog/bindings/ui.lm2#L2379)

  **Форма вызова [`nk_str_rune_at`](../../docs/core_catalog/bindings/ui.lm2#L2379):**

  ```lm2
  ui\nuklear\nk_str_rune_at(input_arg1 input_pos)
  ```

  **Реализация в заголовке:** [nuklear.h:9244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9244) · [Адаптер LMX: ui.lm2:2371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2371)

  Источник: [nuklear.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4519) · [Адаптер LMX: ui.lm2:2371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2371) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [Адаптер LMX: ui.lm2:2371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2371)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c799a8f91cfdb4be).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4519 (nuklear: nk_str_rune_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4519) · [Адаптер LMX: ui.lm2:2371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2371)

- [`ui\nk_utf_at`](../../docs/core_catalog/bindings/ui.lm2#L1591)

  **Форма вызова [`nk_utf_at`](../../docs/core_catalog/bindings/ui.lm2#L1591):**

  ```lm2
  ui\nuklear\nk_utf_at(input_buffer input_length input_index input_unicode input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:8530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8530) · [Адаптер LMX: ui.lm2:1578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1578)

  Источник: [nuklear.h:4089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4089) · [Адаптер LMX: ui.lm2:1578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1578) · [nuklear.h:4089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4089) · [Адаптер LMX: ui.lm2:1578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1578)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ccef0908ebf2c811).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4089 (nuklear: nk_utf_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4089) · [Адаптер LMX: ui.lm2:1578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1578)

- [`ui\nk_utf_decode`](../../docs/core_catalog/bindings/ui.lm2#L1605)

  **Форма вызова [`nk_utf_decode`](../../docs/core_catalog/bindings/ui.lm2#L1605):**

  ```lm2
  ui\nuklear\nk_utf_decode(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:8459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8459) · [Адаптер LMX: ui.lm2:1596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1596)

  Источник: [nuklear.h:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4086) · [Адаптер LMX: ui.lm2:1596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1596) · [nuklear.h:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4086) · [Адаптер LMX: ui.lm2:1596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1596)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_27724940f9cd028a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4086 (nuklear: nk_utf_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4086) · [Адаптер LMX: ui.lm2:1596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1596)

- [`ui\nk_utf_encode`](../../docs/core_catalog/bindings/ui.lm2#L1783)

  **Форма вызова [`nk_utf_encode`](../../docs/core_catalog/bindings/ui.lm2#L1783):**

  ```lm2
  ui\nuklear\nk_utf_encode(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:8492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8492) · [Адаптер LMX: ui.lm2:1774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1774)

  Источник: [nuklear.h:4087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4087) · [Адаптер LMX: ui.lm2:1774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1774) · [nuklear.h:4087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4087) · [Адаптер LMX: ui.lm2:1774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1774)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_40dc31df401139f1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4087 (nuklear: nk_utf_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4087) · [Адаптер LMX: ui.lm2:1774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1774)

- [`ui\nk_utf_len`](../../docs/core_catalog/bindings/ui.lm2#L1557)

  **Форма вызова [`nk_utf_len`](../../docs/core_catalog/bindings/ui.lm2#L1557):**

  ```lm2
  ui\nuklear\nk_utf_len(input_arg1 input_byte_len)
  ```

  <a id="worked-capi_a9639d1458ff17a8"></a>
  **Пример на LMX · `nk_utf_len`**

  Сравним результат `nk_utf_len` с порогом 16, включая саму границу.

  ```lm2
  int: measured := ui\nuklear\nk_utf_len(inputCharPtr1 byte_len)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [nuklear.h:8507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8507) · [Адаптер LMX: ui.lm2:1550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1550)

  Источник: [nuklear.h:4088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4088) · [Адаптер LMX: ui.lm2:1550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1550) · [nuklear.h:8507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8507) · [Адаптер LMX: ui.lm2:1550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1550)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a9639d1458ff17a8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4088 (nuklear: nk_utf_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4088) · [Адаптер LMX: ui.lm2:1550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1550)

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
