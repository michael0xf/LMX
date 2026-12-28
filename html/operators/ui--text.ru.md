# Текст, шрифты и редактирование

Текст, шрифты и редактирование — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `ui`.

Вывод текста использует выбранный шрифт и его метрики, а редактирование хранит ещё позицию курсора, выделение и историю изменений. UTF-8-функции переводят байты в символы и обратно; измерение текста определяет место для его вывода.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L8) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L899) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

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

- [`ui.mu_input_text`](../../docs/core_catalog/bindings/ui.lm2#L85)

  **Форма вызова [`mu_input_text`](../../docs/core_catalog/bindings/ui.lm2#L85):**

  ```lm2
  ui.microui\mu_input_text(input_ctx input_text)
  ```

  **Реализация C:** [microui.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-415)

  Источник: [microui.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-245) · [LMX adapter: ui.lm2:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_9337684adb90e6e7).

  <a id="reading-method-capi_9337684adb90e6e7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_textbox_ex`](../../docs/core_catalog/bindings/ui.lm2#L488)

  **Форма вызова [`mu_textbox_ex`](../../docs/core_catalog/bindings/ui.lm2#L488):**

  ```lm2
  ui.microui\mu_textbox_ex(input_ctx input_buf input_bufsz input_opt)
  ```

  **Реализация C:** [microui.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-845)

  Источник: [microui.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-282) · [LMX adapter: ui.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-478) · [microui.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-282) · [LMX adapter: ui.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-478)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_e01993f4208da50f).

  <a id="reading-method-capi_e01993f4208da50f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_textbox_raw`](../../docs/core_catalog/bindings/ui.lm2#L508)

  **Форма вызова [`mu_textbox_raw`](../../docs/core_catalog/bindings/ui.lm2#L508):**

  ```lm2
  ui.microui\mu_textbox_raw(input_ctx input_buf input_bufsz input_id input_r input_opt)
  ```

  **Реализация C:** [microui.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-772)

  Источник: [microui.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-281) · [LMX adapter: ui.lm2:493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-493) · [microui.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-281) · [LMX adapter: ui.lm2:493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-493)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_0a03f7d932efd4b6).

  <a id="reading-method-capi_0a03f7d932efd4b6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_edit_buffer`](../../docs/core_catalog/bindings/ui.lm2#L5482)

  **Форма вызова [`nk_edit_buffer`](../../docs/core_catalog/bindings/ui.lm2#L5482):**

  ```lm2
  ui.nuklear\nk_edit_buffer(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:29167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29167) · [LMX adapter: ui.lm2:5469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5469)

  Источник: [nuklear.h:3758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3758) · [LMX adapter: ui.lm2:5469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5469) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5469)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d2ba97851c86a56d).

  <a id="reading-method-capi_d2ba97851c86a56d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_edit_focus`](../../docs/core_catalog/bindings/ui.lm2#L5408)

  **Форма вызова [`nk_edit_focus`](../../docs/core_catalog/bindings/ui.lm2#L5408):**

  ```lm2
  ui.nuklear\nk_edit_focus(input_arg1 input_flags)
  ```

  **Реализация в заголовке:** [nuklear.h:29082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29082) · [LMX adapter: ui.lm2:5401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5401)

  Источник: [nuklear.h:3759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3759) · [LMX adapter: ui.lm2:5401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5401) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5401)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a9757643aafe22a2).

  <a id="reading-method-capi_a9757643aafe22a2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_edit_string`](../../docs/core_catalog/bindings/ui.lm2#L5464)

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

  **Форма вызова [`nk_edit_string`](../../docs/core_catalog/bindings/ui.lm2#L5464):**

  ```lm2
  ui.nuklear\nk_edit_string(input_arg1 input_arg2 input_buffer input_len input_max input_arg6)
  ```

  **Реализация в заголовке:** [nuklear.h:29111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29111) · [LMX adapter: ui.lm2:5448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5448)

  Источник: [nuklear.h:3756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3756) · [LMX adapter: ui.lm2:5448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5448) · [calculator.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcalculator.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_26512761ebaef3bb).

  <a id="reading-method-capi_26512761ebaef3bb"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_edit_string_zero_terminated`](../../docs/core_catalog/bindings/ui.lm2#L5443)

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

  **Форма вызова [`nk_edit_string_zero_terminated`](../../docs/core_catalog/bindings/ui.lm2#L5443):**

  ```lm2
  ui.nuklear\nk_edit_string_zero_terminated(input_arg1 input_arg2 input_buffer input_max input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:29230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29230) · [LMX adapter: ui.lm2:5429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5429)

  Источник: [nuklear.h:3757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3757) · [LMX adapter: ui.lm2:5429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5429) · [overview.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-962)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5a2d24e97efbe45b).

  <a id="reading-method-capi_5a2d24e97efbe45b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_edit_unfocus`](../../docs/core_catalog/bindings/ui.lm2#L7992)

  **Форма вызова [`nk_edit_unfocus`](../../docs/core_catalog/bindings/ui.lm2#L7992):**

  ```lm2
  ui.nuklear\nk_edit_unfocus(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:29099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29099) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3760) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6ec0df1ca23506cd).

  <a id="reading-method-capi_6ec0df1ca23506cd"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_filter_ascii`](../../docs/core_catalog/bindings/ui.lm2#L2121)

  **Форма вызова [`nk_filter_ascii`](../../docs/core_catalog/bindings/ui.lm2#L2121):**

  ```lm2
  ui.nuklear\nk_filter_ascii(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28420) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113)

  Источник: [nuklear.h:4623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4623) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_35acb85a2aa07290).

  <a id="reading-method-capi_35acb85a2aa07290"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_filter_binary`](../../docs/core_catalog/bindings/ui.lm2#L2128)

  **Форма вызова [`nk_filter_binary`](../../docs/core_catalog/bindings/ui.lm2#L2128):**

  ```lm2
  ui.nuklear\nk_filter_binary(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28461) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113)

  Источник: [nuklear.h:4628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4628) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ffcd70ada3b45eba).

  <a id="reading-method-capi_ffcd70ada3b45eba"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_filter_decimal`](../../docs/core_catalog/bindings/ui.lm2#L2135)

  **Форма вызова [`nk_filter_decimal`](../../docs/core_catalog/bindings/ui.lm2#L2135):**

  ```lm2
  ui.nuklear\nk_filter_decimal(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28435) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113)

  Источник: [nuklear.h:4625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4625) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8820e8d8ced66def).

  <a id="reading-method-capi_8820e8d8ced66def"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_filter_default`](../../docs/core_catalog/bindings/ui.lm2#L2143)

  function фильтра

  **Форма вызова [`nk_filter_default`](../../docs/core_catalog/bindings/ui.lm2#L2143):**

  ```lm2
  ui.nuklear\nk_filter_default(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28413) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113)

  Источник: [nuklear.h:4621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4621) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113) · [nuklear.h:4622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4622) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1da694699efe3bde).

  <a id="reading-method-capi_1da694699efe3bde"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_filter_float`](../../docs/core_catalog/bindings/ui.lm2#L2150)

  **Форма вызова [`nk_filter_float`](../../docs/core_catalog/bindings/ui.lm2#L2150):**

  ```lm2
  ui.nuklear\nk_filter_float(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28427) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113)

  Источник: [nuklear.h:4624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4624) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b5f6b15bd2ddf281).

  <a id="reading-method-capi_b5f6b15bd2ddf281"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_filter_hex`](../../docs/core_catalog/bindings/ui.lm2#L2157)

  **Форма вызова [`nk_filter_hex`](../../docs/core_catalog/bindings/ui.lm2#L2157):**

  ```lm2
  ui.nuklear\nk_filter_hex(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28443) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113)

  Источник: [nuklear.h:4626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4626) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_97472ab0156ec510).

  <a id="reading-method-capi_97472ab0156ec510"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_filter_oct`](../../docs/core_catalog/bindings/ui.lm2#L2164)

  **Форма вызова [`nk_filter_oct`](../../docs/core_catalog/bindings/ui.lm2#L2164):**

  ```lm2
  ui.nuklear\nk_filter_oct(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:28453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28453) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113)

  Источник: [nuklear.h:4627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4627) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:2113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2113)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d96ecb81144363cc).

  <a id="reading-method-capi_d96ecb81144363cc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_strfilter`](../../docs/core_catalog/bindings/ui.lm2#L952)

  **Форма вызова [`nk_strfilter`](../../docs/core_catalog/bindings/ui.lm2#L952):**

  ```lm2
  ui.nuklear\nk_strfilter(input_text input_regexp)
  ```

  **Реализация в заголовке:** [nuklear.h:7170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7170) · [LMX adapter: ui.lm2:946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-946)

  Источник: [nuklear.h:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4078) · [LMX adapter: ui.lm2:946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-946) · [nuklear.h:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4078) · [LMX adapter: ui.lm2:946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-946)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8f8423aaa10bef36).

  <a id="reading-method-capi_8f8423aaa10bef36"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_textedit_cut`](../../docs/core_catalog/bindings/ui.lm2#L8275)

  **Форма вызова [`nk_textedit_cut`](../../docs/core_catalog/bindings/ui.lm2#L8275):**

  ```lm2
  ui.nuklear\nk_textedit_cut(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:27697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27697) · [LMX adapter: ui.lm2:8269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8269)

  Источник: [nuklear.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4641) · [LMX adapter: ui.lm2:8269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8269) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:8269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8269)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7459266e6222238e).

  <a id="reading-method-capi_7459266e6222238e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_textedit_delete`](../../docs/core_catalog/bindings/ui.lm2#L7384)

  **Форма вызова [`nk_textedit_delete`](../../docs/core_catalog/bindings/ui.lm2#L7384):**

  ```lm2
  ui.nuklear\nk_textedit_delete(input_arg1 input_where input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:27584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27584) · [LMX adapter: ui.lm2:7376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7376)

  Источник: [nuklear.h:4638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4638) · [LMX adapter: ui.lm2:7376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7376) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:7376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7376)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_27c184e6037e4752).

  <a id="reading-method-capi_27c184e6037e4752"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_textedit_delete_selection`](../../docs/core_catalog/bindings/ui.lm2#L8284)

  **Форма вызова [`nk_textedit_delete_selection`](../../docs/core_catalog/bindings/ui.lm2#L8284):**

  ```lm2
  ui.nuklear\nk_textedit_delete_selection(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:27592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27592) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279)

  Источник: [nuklear.h:4639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4639) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6a3c12cecb190f31).

  <a id="reading-method-capi_6a3c12cecb190f31"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_textedit_free`](../../docs/core_catalog/bindings/ui.lm2#L8290)

  **Форма вызова [`nk_textedit_free`](../../docs/core_catalog/bindings/ui.lm2#L8290):**

  ```lm2
  ui.nuklear\nk_textedit_free(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:28396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28396) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279)

  Источник: [nuklear.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4636) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_291d19503322b363).

  <a id="reading-method-capi_291d19503322b363"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_textedit_init`](../../docs/core_catalog/bindings/ui.lm2#L7413)

  **Форма вызова [`nk_textedit_init`](../../docs/core_catalog/bindings/ui.lm2#L7413):**

  ```lm2
  ui.nuklear\nk_textedit_init(input_arg1 input_arg2 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:28368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28368) · [LMX adapter: ui.lm2:7403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7403)

  Источник: [nuklear.h:4634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4634) · [LMX adapter: ui.lm2:7403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7403) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:7403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7403)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ce9959ff7819d8ef).

  <a id="reading-method-capi_ce9959ff7819d8ef"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_textedit_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8297)

  текстовый редактор

  **Форма вызова [`nk_textedit_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8297):**

  ```lm2
  ui.nuklear\nk_textedit_init_default(input_arg1)
  ```

  <a id="worked-capi_7cf94e8ea44d964d"></a>
  **Пример на LMX · `nk_textedit_init_default`**

  Вызовем `nk_textedit_init_default` только при изменении настроек.

  ```lm2
  if: settingsChanged
      ui.nuklear\nk_textedit_init_default(inputStructNkTextEdit1)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация в заголовке:** [nuklear.h:28379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28379) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279)

  Источник: [nuklear.h:4630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4630) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279) · [nuklear.h:4632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4632) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7cf94e8ea44d964d).

  <a id="reading-method-capi_7cf94e8ea44d964d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_textedit_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7398)

  **Форма вызова [`nk_textedit_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7398):**

  ```lm2
  ui.nuklear\nk_textedit_init_fixed(input_arg1 input_memory input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:28358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28358) · [LMX adapter: ui.lm2:7389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7389)

  Источник: [nuklear.h:4635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4635) · [LMX adapter: ui.lm2:7389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7389) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:7389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7389)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f7938f3c7cf151cb).

  <a id="reading-method-capi_f7938f3c7cf151cb"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_textedit_paste`](../../docs/core_catalog/bindings/ui.lm2#L7358)

  **Форма вызова [`nk_textedit_paste`](../../docs/core_catalog/bindings/ui.lm2#L7358):**

  ```lm2
  ui.nuklear\nk_textedit_paste(input_arg1 input_arg2 input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:27710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27710) · [LMX adapter: ui.lm2:7348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7348)

  Источник: [nuklear.h:4642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4642) · [LMX adapter: ui.lm2:7348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7348) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:7348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7348)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a87f1069cd500e57).

  <a id="reading-method-capi_a87f1069cd500e57"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_textedit_redo`](../../docs/core_catalog/bindings/ui.lm2#L8303)

  **Форма вызова [`nk_textedit_redo`](../../docs/core_catalog/bindings/ui.lm2#L8303):**

  ```lm2
  ui.nuklear\nk_textedit_redo(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:28263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28263) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279)

  Источник: [nuklear.h:4644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4644) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_96817f3ca103294e).

  <a id="reading-method-capi_96817f3ca103294e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_textedit_select_all`](../../docs/core_catalog/bindings/ui.lm2#L8309)

  **Форма вызова [`nk_textedit_select_all`](../../docs/core_catalog/bindings/ui.lm2#L8309):**

  ```lm2
  ui.nuklear\nk_textedit_select_all(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:28389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28389) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279)

  Источник: [nuklear.h:4640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4640) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_701196cbfd3ace0e).

  <a id="reading-method-capi_701196cbfd3ace0e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_textedit_text`](../../docs/core_catalog/bindings/ui.lm2#L7371)

  **Форма вызова [`nk_textedit_text`](../../docs/core_catalog/bindings/ui.lm2#L7371):**

  ```lm2
  ui.nuklear\nk_textedit_text(input_arg1 input_arg2 input_total_len)
  ```

  **Реализация в заголовке:** [nuklear.h:27735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27735) · [LMX adapter: ui.lm2:7362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7362)

  Источник: [nuklear.h:4637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4637) · [LMX adapter: ui.lm2:7362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7362) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:7362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7362)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0c53efc7a041b69c).

  <a id="reading-method-capi_0c53efc7a041b69c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_textedit_undo`](../../docs/core_catalog/bindings/ui.lm2#L8315)

  **Форма вызова [`nk_textedit_undo`](../../docs/core_catalog/bindings/ui.lm2#L8315):**

  ```lm2
  ui.nuklear\nk_textedit_undo(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:28196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-28196) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279)

  Источник: [nuklear.h:4643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4643) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4601) · [LMX adapter: ui.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8279)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c56a09053f5761ed).

  <a id="reading-method-capi_c56a09053f5761ed"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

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

- [`ui.mu_label`](../../docs/core_catalog/bindings/ui.lm2#L91)

  **Форма вызова [`mu_label`](../../docs/core_catalog/bindings/ui.lm2#L91):**

  ```lm2
  ui.microui\mu_label(input_ctx input_text)
  ```

  **Реализация C:** [microui.c:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-727)

  Источник: [microui.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-278) · [LMX adapter: ui.lm2:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_7d8e27ce63444cab).

  <a id="reading-method-capi_7d8e27ce63444cab"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_text`](../../docs/core_catalog/bindings/ui.lm2#L97)

  **Форма вызова [`mu_text`](../../docs/core_catalog/bindings/ui.lm2#L97):**

  ```lm2
  ui.microui\mu_text(input_ctx input_text)
  ```

  <a id="worked-capi_e5782e156d4eac67"></a>
  **Пример на LMX · `mu_text`**

  Посчитаем вызовы `mu_text` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui.microui\mu_text(ctx text)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [microui.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-701)

  Источник: [microui.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-277) · [LMX adapter: ui.lm2:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_e5782e156d4eac67).

  <a id="reading-method-capi_e5782e156d4eac67"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_label`](../../docs/core_catalog/bindings/ui.lm2#L3838)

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

  **Форма вызова [`nk_label`](../../docs/core_catalog/bindings/ui.lm2#L3838):**

  ```lm2
  ui.nuklear\nk_label(input_arg1 input_arg2 input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24333) · [LMX adapter: ui.lm2:3829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3829)

  Источник: [nuklear.h:3360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3360) · [LMX adapter: ui.lm2:3829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3829) · [overview.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-128)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cf9b8cffa70c7e72).

  <a id="reading-method-capi_cf9b8cffa70c7e72"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L3994)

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

  **Форма вызова [`nk_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L3994):**

  ```lm2
  ui.nuklear\nk_label_colored(input_arg1 input_arg2 input_align input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24338) · [LMX adapter: ui.lm2:3983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3983)

  Источник: [nuklear.h:3361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3361) · [LMX adapter: ui.lm2:3983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3983) · [overview.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-183)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3a2555cb527745af).

  <a id="reading-method-capi_3a2555cb527745af"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_label_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L4181)

  **Форма вызова [`nk_label_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L4181):**

  ```lm2
  ui.nuklear\nk_label_colored_wrap(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24349) · [LMX adapter: ui.lm2:4172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4172)

  Источник: [nuklear.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3363) · [LMX adapter: ui.lm2:4172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4172) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:4172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4172)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a896947815831ed7).

  <a id="reading-method-capi_a896947815831ed7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_label_wrap`](../../docs/core_catalog/bindings/ui.lm2#L2801)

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

  **Форма вызова [`nk_label_wrap`](../../docs/core_catalog/bindings/ui.lm2#L2801):**

  ```lm2
  ui.nuklear\nk_label_wrap(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:24344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24344) · [LMX adapter: ui.lm2:2794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2794)

  Источник: [nuklear.h:3362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3362) · [LMX adapter: ui.lm2:2794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2794) · [overview.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-188)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_07e12c9c4381649b).

  <a id="reading-method-capi_07e12c9c4381649b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_labelf`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_45c7b63a64550282)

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

  <a id="reading-method-capi_45c7b63a64550282"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_labelf_colored`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_57ace5f7d5ee8060)

  **Форма вызова `nk_labelf_colored`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [nuklear.h:24210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24210) · [Описание LMX: graphics_nuklear.lmx:631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-631)

  Источник: [nuklear.h:3368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3368) · [Описание LMX: graphics_nuklear.lmx:631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-631) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Описание LMX: graphics_nuklear.lmx:631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-631)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_57ace5f7d5ee8060).

  <a id="reading-method-capi_57ace5f7d5ee8060"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_labelf_colored_wrap`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_76391607b4a98198)

  **Форма вызова `nk_labelf_colored_wrap`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [nuklear.h:24219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24219) · [Описание LMX: graphics_nuklear.lmx:632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-632)

  Источник: [nuklear.h:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3370) · [Описание LMX: graphics_nuklear.lmx:632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-632) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Описание LMX: graphics_nuklear.lmx:632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-632)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_76391607b4a98198).

  <a id="reading-method-capi_76391607b4a98198"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_labelf_wrap`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_63eaa9e53fa9bfee)

  **Форма вызова `nk_labelf_wrap`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [nuklear.h:24236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24236) · [Описание LMX: graphics_nuklear.lmx:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-633)

  Источник: [nuklear.h:3369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3369) · [Описание LMX: graphics_nuklear.lmx:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-633) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Описание LMX: graphics_nuklear.lmx:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-633)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_63eaa9e53fa9bfee).

  <a id="reading-method-capi_63eaa9e53fa9bfee"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_labelfv`](../../docs/core_catalog/bindings/ui.lm2#L5424)

  **Форма вызова [`nk_labelfv`](../../docs/core_catalog/bindings/ui.lm2#L5424):**

  ```lm2
  ui.nuklear\nk_labelfv(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24262) · [LMX adapter: ui.lm2:5413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5413)

  Источник: [nuklear.h:3371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3371) · [LMX adapter: ui.lm2:5413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5413) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5413)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1ca64723801b2bc0).

  <a id="reading-method-capi_1ca64723801b2bc0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_labelfv_colored`](../../docs/core_catalog/bindings/ui.lm2#L5500)

  **Форма вызова [`nk_labelfv_colored`](../../docs/core_catalog/bindings/ui.lm2#L5500):**

  ```lm2
  ui.nuklear\nk_labelfv_colored(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:24244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24244) · [LMX adapter: ui.lm2:5487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5487)

  Источник: [nuklear.h:3372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3372) · [LMX adapter: ui.lm2:5487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5487) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5487)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9543c4f00706c5f4).

  <a id="reading-method-capi_9543c4f00706c5f4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_labelfv_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L6176)

  **Форма вызова [`nk_labelfv_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L6176):**

  ```lm2
  ui.nuklear\nk_labelfv_colored_wrap(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24253) · [LMX adapter: ui.lm2:6165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6165)

  Источник: [nuklear.h:3374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3374) · [LMX adapter: ui.lm2:6165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6165) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:6165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6165)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3d2d53c19fab1b17).

  <a id="reading-method-capi_3d2d53c19fab1b17"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_labelfv_wrap`](../../docs/core_catalog/bindings/ui.lm2#L5598)

  **Форма вызова [`nk_labelfv_wrap`](../../docs/core_catalog/bindings/ui.lm2#L5598):**

  ```lm2
  ui.nuklear\nk_labelfv_wrap(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24270) · [LMX adapter: ui.lm2:5589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5589)

  Источник: [nuklear.h:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3373) · [LMX adapter: ui.lm2:5589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5589) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5589)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8afa410dc11140a2).

  <a id="reading-method-capi_8afa410dc11140a2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_link_label`](../../docs/core_catalog/bindings/ui.lm2#L3874)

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

  **Форма вызова [`nk_link_label`](../../docs/core_catalog/bindings/ui.lm2#L3874):**

  ```lm2
  ui.nuklear\nk_link_label(input_arg1 input_title input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24544) · [LMX adapter: ui.lm2:3864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3864)

  Источник: [nuklear.h:3389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3389) · [LMX adapter: ui.lm2:3864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3864) · [overview.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-197)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_568dfb5b2c633ded).

  <a id="reading-method-capi_568dfb5b2c633ded"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_link_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L4010)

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

  **Форма вызова [`nk_link_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L4010):**

  ```lm2
  ui.nuklear\nk_link_label_colored(input_arg1 input_title input_align input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24603) · [LMX adapter: ui.lm2:3998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3998)

  Источник: [nuklear.h:3399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3399) · [LMX adapter: ui.lm2:3998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3998) · [overview.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-203)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7ec7098709a3eb58).

  <a id="reading-method-capi_7ec7098709a3eb58"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_link_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5876)

  **Форма вызова [`nk_link_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5876):**

  ```lm2
  ui.nuklear\nk_link_label_styled(input_arg1 input_arg2 input_title input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24538) · [LMX adapter: ui.lm2:5864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5864)

  Источник: [nuklear.h:3391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3391) · [LMX adapter: ui.lm2:5864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5864) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5864)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fe74c865ea6def95).

  <a id="reading-method-capi_fe74c865ea6def95"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_link_text`](../../docs/core_catalog/bindings/ui.lm2#L3405)

  **Форма вызова [`nk_link_text`](../../docs/core_catalog/bindings/ui.lm2#L3405):**

  ```lm2
  ui.nuklear\nk_link_text(input_arg1 input_title input_len input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24531) · [LMX adapter: ui.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3393)

  Источник: [nuklear.h:3388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3388) · [LMX adapter: ui.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3393) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3393)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_94c50a73d82209bf).

  <a id="reading-method-capi_94c50a73d82209bf"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_link_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L3537)

  **Форма вызова [`nk_link_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L3537):**

  ```lm2
  ui.nuklear\nk_link_text_colored(input_arg1 input_title input_len input_align input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:24590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24590) · [LMX adapter: ui.lm2:3523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3523)

  Источник: [nuklear.h:3398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3398) · [LMX adapter: ui.lm2:3523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3523) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3523)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5344749a54a2ff5e).

  <a id="reading-method-capi_5344749a54a2ff5e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_link_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5859)

  **Форма вызова [`nk_link_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5859):**

  ```lm2
  ui.nuklear\nk_link_text_styled(input_arg1 input_arg2 input_title input_len input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:24505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24505) · [LMX adapter: ui.lm2:5845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5845)

  Источник: [nuklear.h:3390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3390) · [LMX adapter: ui.lm2:5845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5845) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5845)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1be9400aaee9ee4c).

  <a id="reading-method-capi_1be9400aaee9ee4c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_text`](../../docs/core_catalog/bindings/ui.lm2#L3389)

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

  **Форма вызова [`nk_text`](../../docs/core_catalog/bindings/ui.lm2#L3389):**

  ```lm2
  ui.nuklear\nk_text(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24319) · [LMX adapter: ui.lm2:3378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3378)

  Источник: [nuklear.h:3356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3356) · [LMX adapter: ui.lm2:3378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3378) · [overview.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e17645f86d713037).

  <a id="reading-method-capi_e17645f86d713037"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L3519)

  **Форма вызова [`nk_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L3519):**

  ```lm2
  ui.nuklear\nk_text_colored(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:24155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24155) · [LMX adapter: ui.lm2:3506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3506)

  Источник: [nuklear.h:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3357) · [LMX adapter: ui.lm2:3506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3506) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3506)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fd7a20de933e7e34).

  <a id="reading-method-capi_fd7a20de933e7e34"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_text_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3153)

  **Форма вызова [`nk_text_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3153):**

  ```lm2
  ui.nuklear\nk_text_wrap(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24326) · [LMX adapter: ui.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3144)

  Источник: [nuklear.h:3358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3358) · [LMX adapter: ui.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3144) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3144)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_14949e21f7607f62).

  <a id="reading-method-capi_14949e21f7607f62"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_text_wrap_colored`](../../docs/core_catalog/bindings/ui.lm2#L3715)

  **Форма вызова [`nk_text_wrap_colored`](../../docs/core_catalog/bindings/ui.lm2#L3715):**

  ```lm2
  ui.nuklear\nk_text_wrap_colored(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:24182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24182) · [LMX adapter: ui.lm2:3704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3704)

  Источник: [nuklear.h:3359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3359) · [LMX adapter: ui.lm2:3704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3704) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3704)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d696245e1dd2d5bd).

  <a id="reading-method-capi_d696245e1dd2d5bd"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Кнопки и переключатели

Кнопка сообщает об активации, а переключатель редактирует состояние выбора.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`), `ctx` | Контекст текущего интерфейса. |
| `title`, `len`, `arg2` (`label`), `arg2` (`text`), `arg3` (`len`), `label`, `text`, `arg2` (`str`) | Текст кнопки/переключателя; text-формы получают len байтов, label-формы — строку до NUL. |
| `arg2` (`style`), `widget_alignment`, `text_alignment`, `align` | Описание стиля и отдельное выравнивание элемента и его подписи. |
| `flags`, `value`, `active`, `active` (`is_active`), `is_active` | Check/option/select принимает текущее состояние значением и возвращает результат. Checkbox/radio/selectable получает указатель и обновляет состояние на месте. У *_flags flags — набор флагов, value — изменяемая маска. |

- [`ui.nk_button_label`](../../docs/core_catalog/bindings/ui.lm2#L2820)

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

  **Форма вызова [`nk_button_label`](../../docs/core_catalog/bindings/ui.lm2#L2820):**

  ```lm2
  ui.nuklear\nk_button_label(input_arg1 input_title)
  ```

  **Реализация в заголовке:** [nuklear.h:25415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25415) · [LMX adapter: ui.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2812)

  Источник: [nuklear.h:3406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3406) · [LMX adapter: ui.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2812) · [calculator.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcalculator.c&lang=ru#line-27)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5540182530b783ad).

  <a id="reading-method-capi_5540182530b783ad"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_button_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5704)

  **Форма вызова [`nk_button_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5704):**

  ```lm2
  ui.nuklear\nk_button_label_styled(input_arg1 input_arg2 input_title)
  ```

  **Реализация в заголовке:** [nuklear.h:25410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25410) · [LMX adapter: ui.lm2:5693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5693)

  Источник: [nuklear.h:3415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3415) · [LMX adapter: ui.lm2:5693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5693) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5693)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8a49bda552f27b8d).

  <a id="reading-method-capi_8a49bda552f27b8d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_button_text`](../../docs/core_catalog/bindings/ui.lm2#L3188)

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

  **Форма вызова [`nk_button_text`](../../docs/core_catalog/bindings/ui.lm2#L3188):**

  ```lm2
  ui.nuklear\nk_button_text(input_arg1 input_title input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:25404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25404) · [LMX adapter: ui.lm2:3178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3178)

  Источник: [nuklear.h:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3405) · [LMX adapter: ui.lm2:3178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3178) · [calculator.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcalculator.c&lang=ru#line-35)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2d0fbf4f5f440f9f).

  <a id="reading-method-capi_2d0fbf4f5f440f9f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_button_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5722)

  **Форма вызова [`nk_button_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5722):**

  ```lm2
  ui.nuklear\nk_button_text_styled(input_arg1 input_arg2 input_title input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:25377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25377) · [LMX adapter: ui.lm2:5709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5709)

  Источник: [nuklear.h:3414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3414) · [LMX adapter: ui.lm2:5709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5709) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5709)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d097665d9fa6207d).

  <a id="reading-method-capi_d097665d9fa6207d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_check_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4403)

  **Форма вызова [`nk_check_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4403):**

  ```lm2
  ui.nuklear\nk_check_flags_label(input_arg1 input_arg2 input_flags input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:25928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25928) · [LMX adapter: ui.lm2:4392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4392)

  Источник: [nuklear.h:3433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3433) · [LMX adapter: ui.lm2:4392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4392) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:4392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4392)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2e0764138e52335d).

  <a id="reading-method-capi_2e0764138e52335d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_check_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L3770)

  **Форма вызова [`nk_check_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L3770):**

  ```lm2
  ui.nuklear\nk_check_flags_text(input_arg1 input_arg2 input_arg3 input_flags input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:25869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25869) · [LMX adapter: ui.lm2:3757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3757)

  Источник: [nuklear.h:3434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3434) · [LMX adapter: ui.lm2:3757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3757) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3757)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5033fc37e8d775d8).

  <a id="reading-method-capi_5033fc37e8d775d8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_check_label`](../../docs/core_catalog/bindings/ui.lm2#L3785)

  **Форма вызова [`nk_check_label`](../../docs/core_catalog/bindings/ui.lm2#L3785):**

  ```lm2
  ui.nuklear\nk_check_label(input_arg1 input_arg2 input_active)
  ```

  <a id="worked-capi_b6445d88bd15ac1c"></a>
  **Пример на LMX · `nk_check_label`**

  Сохраним ответ `nk_check_label` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :ui.nuklear\nk_bool ui.nuklear\nk_check_label(inputStructNkContext1 inputCharPtr2 active)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [nuklear.h:25924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25924) · [LMX adapter: ui.lm2:3775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3775)

  Источник: [nuklear.h:3430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3430) · [LMX adapter: ui.lm2:3775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3775) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3775)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b6445d88bd15ac1c).

  <a id="reading-method-capi_b6445d88bd15ac1c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_check_text`](../../docs/core_catalog/bindings/ui.lm2#L3285)

  **Форма вызова [`nk_check_text`](../../docs/core_catalog/bindings/ui.lm2#L3285):**

  ```lm2
  ui.nuklear\nk_check_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:25813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25813) · [LMX adapter: ui.lm2:3273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3273)

  Источник: [nuklear.h:3431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3431) · [LMX adapter: ui.lm2:3273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3273) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3273)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_93f7f980e8f45c5d).

  <a id="reading-method-capi_93f7f980e8f45c5d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_check_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3314)

  **Форма вызова [`nk_check_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3314):**

  ```lm2
  ui.nuklear\nk_check_text_align(input_arg1 input_arg2 input_arg3 input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25841) · [LMX adapter: ui.lm2:3299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3299)

  Источник: [nuklear.h:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3432) · [LMX adapter: ui.lm2:3299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3299) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3299)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0805e5b5f48be561).

  <a id="reading-method-capi_0805e5b5f48be561"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_checkbox_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4167)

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

  **Форма вызова [`nk_checkbox_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4167):**

  ```lm2
  ui.nuklear\nk_checkbox_flags_label(input_arg1 input_arg2 input_flags input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:25941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25941) · [LMX adapter: ui.lm2:4155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4155)

  Источник: [nuklear.h:3439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3439) · [LMX adapter: ui.lm2:4155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4155) · [overview.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-153)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_18f1794e22b038e3).

  <a id="reading-method-capi_18f1794e22b038e3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_checkbox_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L3699)

  **Форма вызова [`nk_checkbox_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L3699):**

  ```lm2
  ui.nuklear\nk_checkbox_flags_text(input_arg1 input_arg2 input_arg3 input_flags input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:25907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25907) · [LMX adapter: ui.lm2:3685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3685)

  Источник: [nuklear.h:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3440) · [LMX adapter: ui.lm2:3685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3685) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3685)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ee71eed95c34f7af).

  <a id="reading-method-capi_ee71eed95c34f7af"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_checkbox_label`](../../docs/core_catalog/bindings/ui.lm2#L4099)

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

  **Форма вызова [`nk_checkbox_label`](../../docs/core_catalog/bindings/ui.lm2#L4099):**

  ```lm2
  ui.nuklear\nk_checkbox_label(input_arg1 input_arg2 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:25933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25933) · [LMX adapter: ui.lm2:4089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4089)

  Источник: [nuklear.h:3435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3435) · [LMX adapter: ui.lm2:4089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4089) · [overview.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-58)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e2b46fb10d451634).

  <a id="reading-method-capi_e2b46fb10d451634"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_checkbox_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4124)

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

  **Форма вызова [`nk_checkbox_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4124):**

  ```lm2
  ui.nuklear\nk_checkbox_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25937) · [LMX adapter: ui.lm2:4112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4112)

  Источник: [nuklear.h:3436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3436) · [LMX adapter: ui.lm2:4112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4112) · [overview.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-281)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b5907a8a2eddd3d4).

  <a id="reading-method-capi_b5907a8a2eddd3d4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_checkbox_text`](../../docs/core_catalog/bindings/ui.lm2#L3642)

  **Форма вызова [`nk_checkbox_text`](../../docs/core_catalog/bindings/ui.lm2#L3642):**

  ```lm2
  ui.nuklear\nk_checkbox_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:25883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25883) · [LMX adapter: ui.lm2:3630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3630)

  Источник: [nuklear.h:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3437) · [LMX adapter: ui.lm2:3630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3630) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3630)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_294c93c0a03b23e7).

  <a id="reading-method-capi_294c93c0a03b23e7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_checkbox_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3670)

  **Форма вызова [`nk_checkbox_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3670):**

  ```lm2
  ui.nuklear\nk_checkbox_text_align(input_ctx input_text input_len input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25895) · [LMX adapter: ui.lm2:3656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3656)

  Источник: [nuklear.h:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3438) · [LMX adapter: ui.lm2:3656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3656) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3656)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_49ece4d902450412).

  <a id="reading-method-capi_49ece4d902450412"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_option_label`](../../docs/core_catalog/bindings/ui.lm2#L3793)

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

  **Форма вызова [`nk_option_label`](../../docs/core_catalog/bindings/ui.lm2#L3793):**

  ```lm2
  ui.nuklear\nk_option_label(input_arg1 input_arg2 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:26032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26032) · [LMX adapter: ui.lm2:3775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3775)

  Источник: [nuklear.h:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3450) · [LMX adapter: ui.lm2:3775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3775) · [overview.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-286)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_dd3a8455263e0a03).

  <a id="reading-method-capi_dd3a8455263e0a03"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_option_label_align`](../../docs/core_catalog/bindings/ui.lm2#L3810)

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

  **Форма вызова [`nk_option_label_align`](../../docs/core_catalog/bindings/ui.lm2#L3810):**

  ```lm2
  ui.nuklear\nk_option_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:26037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26037) · [LMX adapter: ui.lm2:3798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3798)

  Источник: [nuklear.h:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3451) · [LMX adapter: ui.lm2:3798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3798) · [overview.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-291)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_131e5afb640fe035).

  <a id="reading-method-capi_131e5afb640fe035"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_option_text`](../../docs/core_catalog/bindings/ui.lm2#L3294)

  **Форма вызова [`nk_option_text`](../../docs/core_catalog/bindings/ui.lm2#L3294):**

  ```lm2
  ui.nuklear\nk_option_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:25952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25952) · [LMX adapter: ui.lm2:3273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3273)

  Источник: [nuklear.h:3452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3452) · [LMX adapter: ui.lm2:3273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3273) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3273)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6664d30f4a28e96e).

  <a id="reading-method-capi_6664d30f4a28e96e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_option_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3332)

  **Форма вызова [`nk_option_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3332):**

  ```lm2
  ui.nuklear\nk_option_text_align(input_ctx input_text input_len input_is_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:25980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25980) · [LMX adapter: ui.lm2:3318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3318)

  Источник: [nuklear.h:3453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3453) · [LMX adapter: ui.lm2:3318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3318) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3318)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7ddaa50ab77d856a).

  <a id="reading-method-capi_7ddaa50ab77d856a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_radio_label`](../../docs/core_catalog/bindings/ui.lm2#L4107)

  **Форма вызова [`nk_radio_label`](../../docs/core_catalog/bindings/ui.lm2#L4107):**

  ```lm2
  ui.nuklear\nk_radio_label(input_arg1 input_arg2 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:26042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26042) · [LMX adapter: ui.lm2:4089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4089)

  Источник: [nuklear.h:3446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3446) · [LMX adapter: ui.lm2:4089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4089) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:4089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4089)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_24dc51396ac1ec6f).

  <a id="reading-method-capi_24dc51396ac1ec6f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_radio_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4133)

  **Форма вызова [`nk_radio_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4133):**

  ```lm2
  ui.nuklear\nk_radio_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:26047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26047) · [LMX adapter: ui.lm2:4112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4112)

  Источник: [nuklear.h:3447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3447) · [LMX adapter: ui.lm2:4112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4112) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:4112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4112)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e56820687cfa7b30).

  <a id="reading-method-capi_e56820687cfa7b30"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_radio_text`](../../docs/core_catalog/bindings/ui.lm2#L3651)

  **Форма вызова [`nk_radio_text`](../../docs/core_catalog/bindings/ui.lm2#L3651):**

  ```lm2
  ui.nuklear\nk_radio_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  **Реализация в заголовке:** [nuklear.h:26008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26008) · [LMX adapter: ui.lm2:3630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3630)

  Источник: [nuklear.h:3448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3448) · [LMX adapter: ui.lm2:3630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3630) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3630)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1fbbdaafed5aafc4).

  <a id="reading-method-capi_1fbbdaafed5aafc4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_radio_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3680)

  **Форма вызова [`nk_radio_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3680):**

  ```lm2
  ui.nuklear\nk_radio_text_align(input_ctx input_text input_len input_active input_widget_alignment input_text_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:26020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26020) · [LMX adapter: ui.lm2:3656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3656)

  Источник: [nuklear.h:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3449) · [LMX adapter: ui.lm2:3656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3656) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3656)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1e80fe78526c0410).

  <a id="reading-method-capi_1e80fe78526c0410"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_select_label`](../../docs/core_catalog/bindings/ui.lm2#L3961)

  **Форма вызова [`nk_select_label`](../../docs/core_catalog/bindings/ui.lm2#L3961):**

  ```lm2
  ui.nuklear\nk_select_label(input_arg1 input_arg2 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26358) · [LMX adapter: ui.lm2:3949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3949)

  Источник: [nuklear.h:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3466) · [LMX adapter: ui.lm2:3949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3949) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3949)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_26eaeb97705499dc).

  <a id="reading-method-capi_26eaeb97705499dc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_select_text`](../../docs/core_catalog/bindings/ui.lm2#L3482)

  **Форма вызова [`nk_select_text`](../../docs/core_catalog/bindings/ui.lm2#L3482):**

  ```lm2
  ui.nuklear\nk_select_text(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26344) · [LMX adapter: ui.lm2:3468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3468)

  Источник: [nuklear.h:3467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3467) · [LMX adapter: ui.lm2:3468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3468) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3468)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2af1cb34b1eae6de).

  <a id="reading-method-capi_2af1cb34b1eae6de"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_selectable_label`](../../docs/core_catalog/bindings/ui.lm2#L3978)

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

  **Форма вызова [`nk_selectable_label`](../../docs/core_catalog/bindings/ui.lm2#L3978):**

  ```lm2
  ui.nuklear\nk_selectable_label(input_arg1 input_arg2 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26349) · [LMX adapter: ui.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3966)

  Источник: [nuklear.h:3459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3459) · [LMX adapter: ui.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3966) · [overview.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-361)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_21a72346b4434d3f).

  <a id="reading-method-capi_21a72346b4434d3f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_selectable_text`](../../docs/core_catalog/bindings/ui.lm2#L3501)

  **Форма вызова [`nk_selectable_text`](../../docs/core_catalog/bindings/ui.lm2#L3501):**

  ```lm2
  ui.nuklear\nk_selectable_text(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Реализация в заголовке:** [nuklear.h:26252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26252) · [LMX adapter: ui.lm2:3487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3487)

  Источник: [nuklear.h:3460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3460) · [LMX adapter: ui.lm2:3487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3487) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3487)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d06786296caa69b4).

  <a id="reading-method-capi_d06786296caa69b4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Меню, popup и списки

Контейнер открывает область выбора и связывает её с текущим элементом интерфейса.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`) | Контекст меню, списка или всплывающей области. |
| `selected`, `arg3` (`len`), `arg2` (`label`), `arg2` (`text`), `title`, `title_len` (`len`), `arg2` (`title`) | Подпись выбранного значения либо пункта. Text-формы получают её длину в байтах. |
| `items_separated_by_zeros`, `selected`, `count` | Входные строки разделены NUL, count задаёт число пунктов. Combo_string получает выбранный индекс значением и возвращает новый; combobox_string обновляет selected через указатель. |
| `size`, `item_height`, `arg3` (`size`) | Высота строки и размер раскрываемого списка/меню. |
| `alignment` (`align`), `arg2` (`flags`), `trigger_bounds`, `align`, `align` (`alignment`) | Align задаёт выравнивание текста. Contextual_begin получает flags и прямоугольник trigger_bounds, в котором открывается контекстное меню. |

- [`ui.nk_combo_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4345)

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

  **Форма вызова [`nk_combo_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4345):**

  ```lm2
  ui.nuklear\nk_combo_begin_label(input_arg1 input_selected input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:30487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30487) · [LMX adapter: ui.lm2:4335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4335)

  Источник: [nuklear.h:3804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3804) · [LMX adapter: ui.lm2:4335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4335) · [overview.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-479)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_53c0c62f9f7503bf).

  <a id="reading-method-capi_53c0c62f9f7503bf"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_combo_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L3752)

  **Форма вызова [`nk_combo_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L3752):**

  ```lm2
  ui.nuklear\nk_combo_begin_text(input_arg1 input_selected input_arg3 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:30379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30379) · [LMX adapter: ui.lm2:3740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3740)

  Источник: [nuklear.h:3803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3803) · [LMX adapter: ui.lm2:3740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3740) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3740)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_40fdf2d488d4cbbe).

  <a id="reading-method-capi_40fdf2d488d4cbbe"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_combo_item_label`](../../docs/core_catalog/bindings/ui.lm2#L3852)

  **Форма вызова [`nk_combo_item_label`](../../docs/core_catalog/bindings/ui.lm2#L3852):**

  ```lm2
  ui.nuklear\nk_combo_item_label(input_arg1 input_arg2 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:31003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31003) · [LMX adapter: ui.lm2:3842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3842)

  Источник: [nuklear.h:3812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3812) · [LMX adapter: ui.lm2:3842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3842) · [nuklear.h:3812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3812) · [LMX adapter: ui.lm2:3842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3842)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_76cf8b2d1f4ce806).

  <a id="reading-method-capi_76cf8b2d1f4ce806"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_combo_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3374)

  **Форма вызова [`nk_combo_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3374):**

  ```lm2
  ui.nuklear\nk_combo_item_text(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:30998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30998) · [LMX adapter: ui.lm2:3362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3362)

  Источник: [nuklear.h:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3813) · [LMX adapter: ui.lm2:3362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3362) · [nuklear.h:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3813) · [LMX adapter: ui.lm2:3362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3362)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d645d04a0d9b83d3).

  <a id="reading-method-capi_d645d04a0d9b83d3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_combo_string`](../../docs/core_catalog/bindings/ui.lm2#L3268)

  **Форма вызова [`nk_combo_string`](../../docs/core_catalog/bindings/ui.lm2#L3268):**

  ```lm2
  ui.nuklear\nk_combo_string(input_arg1 input_items_separated_by_zeros input_selected input_count input_item_height input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:31108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31108) · [LMX adapter: ui.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3254)

  Источник: [nuklear.h:3792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3792) · [LMX adapter: ui.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3254) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3254)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ae9e7c1c7cc22229).

  <a id="reading-method-capi_ae9e7c1c7cc22229"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_combobox_string`](../../docs/core_catalog/bindings/ui.lm2#L4084)

  **Форма вызова [`nk_combobox_string`](../../docs/core_catalog/bindings/ui.lm2#L4084):**

  ```lm2
  ui.nuklear\nk_combobox_string(input_arg1 input_items_separated_by_zeros input_selected input_count input_item_height input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:31149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31149) · [LMX adapter: ui.lm2:4069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4069)

  Источник: [nuklear.h:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3795) · [LMX adapter: ui.lm2:4069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4069) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:4069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4069)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1652549cdc73b70c).

  <a id="reading-method-capi_1652549cdc73b70c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_contextual_begin`](../../docs/core_catalog/bindings/ui.lm2#L5518)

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

  **Форма вызова [`nk_contextual_begin`](../../docs/core_catalog/bindings/ui.lm2#L5518):**

  ```lm2
  ui.nuklear\nk_contextual_begin(input_arg1 input_arg2 input_arg3 input_trigger_bounds)
  ```

  **Реализация в заголовке:** [nuklear.h:21733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21733) · [LMX adapter: ui.lm2:5505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5505)

  Источник: [nuklear.h:3825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3825) · [LMX adapter: ui.lm2:5505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5505) · [node_editor.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-320)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4cb6b045dfb82907).

  <a id="reading-method-capi_4cb6b045dfb82907"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_contextual_close`](../../docs/core_catalog/bindings/ui.lm2#L7980)

  **Форма вызова [`nk_contextual_close`](../../docs/core_catalog/bindings/ui.lm2#L7980):**

  ```lm2
  ui.nuklear\nk_contextual_close(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:21904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21904) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3832) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8b1de52ddfbd8943).

  <a id="reading-method-capi_8b1de52ddfbd8943"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_contextual_end`](../../docs/core_catalog/bindings/ui.lm2#L7986)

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

  **Форма вызова [`nk_contextual_end`](../../docs/core_catalog/bindings/ui.lm2#L7986):**

  ```lm2
  ui.nuklear\nk_contextual_end(input_arg1)
  ```

  <a id="worked-capi_de30ae870a43683a"></a>
  **Пример на LMX · `nk_contextual_end`**

  Посчитаем вызовы `nk_contextual_end` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui.nuklear\nk_contextual_end(inputStructNkContext1)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [nuklear.h:21913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21913) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3833) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [node_editor.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-328)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_de30ae870a43683a).

  <a id="reading-method-capi_de30ae870a43683a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_contextual_item_label`](../../docs/core_catalog/bindings/ui.lm2#L3825)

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

  **Форма вызова [`nk_contextual_item_label`](../../docs/core_catalog/bindings/ui.lm2#L3825):**

  ```lm2
  ui.nuklear\nk_contextual_item_label(input_arg1 input_arg2 input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:21827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21827) · [LMX adapter: ui.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3815)

  Источник: [nuklear.h:3827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3827) · [LMX adapter: ui.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3815) · [node_editor.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-323)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6c98fba67cb75096).

  <a id="reading-method-capi_6c98fba67cb75096"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_contextual_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3349)

  **Форма вызова [`nk_contextual_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3349):**

  ```lm2
  ui.nuklear\nk_contextual_item_text(input_arg1 input_arg2 input_arg3 input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:21797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21797) · [LMX adapter: ui.lm2:3337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3337)

  Источник: [nuklear.h:3826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3826) · [LMX adapter: ui.lm2:3337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3337) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3337)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_106788335b145aba).

  <a id="reading-method-capi_106788335b145aba"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_menu_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4047)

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

  **Форма вызова [`nk_menu_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4047):**

  ```lm2
  ui.nuklear\nk_menu_begin_label(input_arg1 input_arg2 input_align input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:22087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22087) · [LMX adapter: ui.lm2:4035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4035)

  Источник: [nuklear.h:3861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3861) · [LMX adapter: ui.lm2:4035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4035) · [overview.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f5bf541e7b95f252).

  <a id="reading-method-capi_f5bf541e7b95f252"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_menu_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L3578)

  **Форма вызова [`nk_menu_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L3578):**

  ```lm2
  ui.nuklear\nk_menu_begin_text(input_arg1 input_title input_title_len input_align input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:22063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22063) · [LMX adapter: ui.lm2:3564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3564)

  Источник: [nuklear.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3860) · [LMX adapter: ui.lm2:3564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3564) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3564)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c15071c9433d579c).

  <a id="reading-method-capi_c15071c9433d579c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_menu_item_label`](../../docs/core_catalog/bindings/ui.lm2#L3860)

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

  **Форма вызова [`nk_menu_item_label`](../../docs/core_catalog/bindings/ui.lm2#L3860):**

  ```lm2
  ui.nuklear\nk_menu_item_label(input_arg1 input_arg2 input_alignment)
  ```

  **Реализация в заголовке:** [nuklear.h:22212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22212) · [LMX adapter: ui.lm2:3842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3842)

  Источник: [nuklear.h:3869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3869) · [LMX adapter: ui.lm2:3842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3842) · [overview.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-52)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_47d4f413bbbf5faa).

  <a id="reading-method-capi_47d4f413bbbf5faa"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_menu_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3358)

  **Форма вызова [`nk_menu_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3358):**

  ```lm2
  ui.nuklear\nk_menu_item_text(input_arg1 input_arg2 input_arg3 input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:22207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22207) · [LMX adapter: ui.lm2:3337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3337)

  Источник: [nuklear.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3868) · [LMX adapter: ui.lm2:3337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3337) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3337)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_57450877b75547a0).

  <a id="reading-method-capi_57450877b75547a0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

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

- [`ui.nk_font_atlas_add`](../../docs/core_catalog/bindings/ui.lm2#L7030)

  **Форма вызова [`nk_font_atlas_add`](../../docs/core_catalog/bindings/ui.lm2#L7030):**

  ```lm2
  ui.nuklear\nk_font_atlas_add(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:17830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17830) · [LMX adapter: ui.lm2:7021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7021)

  Источник: [nuklear.h:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4365) · [LMX adapter: ui.lm2:7021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7021) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [LMX adapter: ui.lm2:7021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7021)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ae0ce3f9f8bff94a).

  <a id="reading-method-capi_ae0ce3f9f8bff94a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_atlas_add_compressed`](../../docs/core_catalog/bindings/ui.lm2#L6969)

  **Форма вызова [`nk_font_atlas_add_compressed`](../../docs/core_catalog/bindings/ui.lm2#L6969):**

  ```lm2
  ui.nuklear\nk_font_atlas_add_compressed(input_arg1 input_memory input_size input_height input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:17968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17968) · [LMX adapter: ui.lm2:6954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6954)

  Источник: [nuklear.h:4373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4373) · [LMX adapter: ui.lm2:6954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6954) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [LMX adapter: ui.lm2:6954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6954)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_588b4bd87727164c).

  <a id="reading-method-capi_588b4bd87727164c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_atlas_add_compressed_base85`](../../docs/core_catalog/bindings/ui.lm2#L6901)

  **Форма вызова [`nk_font_atlas_add_compressed_base85`](../../docs/core_catalog/bindings/ui.lm2#L6901):**

  ```lm2
  ui.nuklear\nk_font_atlas_add_compressed_base85(input_arg1 input_data input_height input_config)
  ```

  **Реализация в заголовке:** [nuklear.h:18003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18003) · [LMX adapter: ui.lm2:6888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6888)

  Источник: [nuklear.h:4374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4374) · [LMX adapter: ui.lm2:6888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6888) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [LMX adapter: ui.lm2:6888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6888)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5e3941c507a1c551).

  <a id="reading-method-capi_5e3941c507a1c551"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_atlas_add_default`](../../docs/core_catalog/bindings/ui.lm2#L6934)

  **Форма вызова [`nk_font_atlas_add_default`](../../docs/core_catalog/bindings/ui.lm2#L6934):**

  ```lm2
  ui.nuklear\nk_font_atlas_add_default(input_arg1 input_height input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:18034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18034) · [LMX adapter: ui.lm2:6923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6923)

  Источник: [nuklear.h:4367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4367) · [LMX adapter: ui.lm2:6923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6923) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [LMX adapter: ui.lm2:6923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6923)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2ee2e31dace481c9).

  <a id="reading-method-capi_2ee2e31dace481c9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_atlas_add_from_file`](../../docs/core_catalog/bindings/ui.lm2#L6918)

  **Форма вызова [`nk_font_atlas_add_from_file`](../../docs/core_catalog/bindings/ui.lm2#L6918):**

  ```lm2
  ui.nuklear\nk_font_atlas_add_from_file(input_atlas input_file_path input_height input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:17942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17942) · [LMX adapter: ui.lm2:6905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6905)

  Источник: [nuklear.h:4371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4371) · [LMX adapter: ui.lm2:6905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6905) · [nuklear.h:4288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4288) · [LMX adapter: ui.lm2:6905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6905)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b5b652c2b1f975c7).

  <a id="reading-method-capi_b5b652c2b1f975c7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_atlas_add_from_memory`](../../docs/core_catalog/bindings/ui.lm2#L6988)

  **Форма вызова [`nk_font_atlas_add_from_memory`](../../docs/core_catalog/bindings/ui.lm2#L6988):**

  ```lm2
  ui.nuklear\nk_font_atlas_add_from_memory(input_atlas input_memory input_size input_height input_config)
  ```

  **Реализация в заголовке:** [nuklear.h:17917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17917) · [LMX adapter: ui.lm2:6973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6973)

  Источник: [nuklear.h:4369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4369) · [LMX adapter: ui.lm2:6973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6973) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [LMX adapter: ui.lm2:6973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6973)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_bff94ae6b120038b).

  <a id="reading-method-capi_bff94ae6b120038b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_atlas_bake`](../../docs/core_catalog/bindings/ui.lm2#L7046)

  **Форма вызова [`nk_font_atlas_bake`](../../docs/core_catalog/bindings/ui.lm2#L7046):**

  ```lm2
  ui.nuklear\nk_font_atlas_bake(input_arg1 input_width input_height input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:18047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18047) · [LMX adapter: ui.lm2:7035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7035)

  Источник: [nuklear.h:4375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4375) · [LMX adapter: ui.lm2:7035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7035) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [LMX adapter: ui.lm2:7035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7035)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_528070c148d3b8d9).

  <a id="reading-method-capi_528070c148d3b8d9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_atlas_begin`](../../docs/core_catalog/bindings/ui.lm2#L8202)

  **Форма вызова [`nk_font_atlas_begin`](../../docs/core_catalog/bindings/ui.lm2#L8202):**

  ```lm2
  ui.nuklear\nk_font_atlas_begin(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:17813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17813) · [LMX adapter: ui.lm2:8197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8197)

  Источник: [nuklear.h:4363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4363) · [LMX adapter: ui.lm2:8197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8197) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [LMX adapter: ui.lm2:8197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8197)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3ff98ecb6b62586e).

  <a id="reading-method-capi_3ff98ecb6b62586e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_atlas_cleanup`](../../docs/core_catalog/bindings/ui.lm2#L8223)

  **Форма вызова [`nk_font_atlas_cleanup`](../../docs/core_catalog/bindings/ui.lm2#L8223):**

  ```lm2
  ui.nuklear\nk_font_atlas_cleanup(input_atlas)
  ```

  **Реализация в заголовке:** [nuklear.h:18219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18219) · [LMX adapter: ui.lm2:8218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8218)

  Источник: [nuklear.h:4378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4378) · [LMX adapter: ui.lm2:8218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8218) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [LMX adapter: ui.lm2:8218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8218)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_225195f93b9f65a6).

  <a id="reading-method-capi_225195f93b9f65a6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_atlas_clear`](../../docs/core_catalog/bindings/ui.lm2#L8208)

  **Форма вызова [`nk_font_atlas_clear`](../../docs/core_catalog/bindings/ui.lm2#L8208):**

  ```lm2
  ui.nuklear\nk_font_atlas_clear(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:18241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18241) · [LMX adapter: ui.lm2:8197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8197)

  Источник: [nuklear.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4379) · [LMX adapter: ui.lm2:8197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8197) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [LMX adapter: ui.lm2:8197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8197)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a5d1eb8b17162fdf).

  <a id="reading-method-capi_a5d1eb8b17162fdf"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_atlas_end`](../../docs/core_catalog/bindings/ui.lm2#L6949)

  **Форма вызова [`nk_font_atlas_end`](../../docs/core_catalog/bindings/ui.lm2#L6949):**

  ```lm2
  ui.nuklear\nk_font_atlas_end(input_arg1 input_tex input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:18184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18184) · [LMX adapter: ui.lm2:6939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6939)

  Источник: [nuklear.h:4376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4376) · [LMX adapter: ui.lm2:6939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6939) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [LMX adapter: ui.lm2:6939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6939)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_961bd8f842e69dda).

  <a id="reading-method-capi_961bd8f842e69dda"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_atlas_init`](../../docs/core_catalog/bindings/ui.lm2#L7001)

  **Форма вызова [`nk_font_atlas_init`](../../docs/core_catalog/bindings/ui.lm2#L7001):**

  ```lm2
  ui.nuklear\nk_font_atlas_init(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:17791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17791) · [LMX adapter: ui.lm2:6993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6993)

  Источник: [nuklear.h:4361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4361) · [LMX adapter: ui.lm2:6993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6993) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [LMX adapter: ui.lm2:6993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6993)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_465a9237e88e7986).

  <a id="reading-method-capi_465a9237e88e7986"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_atlas_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L7016)

  **Форма вызова [`nk_font_atlas_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L7016):**

  ```lm2
  ui.nuklear\nk_font_atlas_init_custom(input_arg1 input_persistent input_transient)
  ```

  **Реализация в заголовке:** [nuklear.h:17801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17801) · [LMX adapter: ui.lm2:7006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7006)

  Источник: [nuklear.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4362) · [LMX adapter: ui.lm2:7006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7006) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [LMX adapter: ui.lm2:7006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7006)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d3986a1d2121be9b).

  <a id="reading-method-capi_d3986a1d2121be9b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_atlas_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8214)

  **Форма вызова [`nk_font_atlas_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8214):**

  ```lm2
  ui.nuklear\nk_font_atlas_init_default(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:17777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17777) · [LMX adapter: ui.lm2:8197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8197)

  Источник: [nuklear.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4359) · [LMX adapter: ui.lm2:8197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8197) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4333) · [LMX adapter: ui.lm2:8197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8197)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3133e2c8868ab7fd).

  <a id="reading-method-capi_3133e2c8868ab7fd"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_chinese_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7470)

  **Форма вызова [`nk_font_chinese_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7470):**

  ```lm2
  ui.nuklear\nk_font_chinese_glyph_ranges()
  ```

  **Реализация в заголовке:** [nuklear.h:16974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-16974) · [LMX adapter: ui.lm2:7465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7465)

  Источник: [nuklear.h:4354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4354) · [LMX adapter: ui.lm2:7465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7465)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a0d61ec036cfb78d).

  <a id="reading-method-capi_a0d61ec036cfb78d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_config`](../../docs/core_catalog/bindings/ui.lm2#L1126)

  **Форма вызова [`nk_font_config`](../../docs/core_catalog/bindings/ui.lm2#L1126):**

  ```lm2
  ui.nuklear\nk_font_config(input_pixel_height)
  ```

  **Реализация в заголовке:** [nuklear.h:17755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17755) · [LMX adapter: ui.lm2:1121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1121)

  Источник: [nuklear.h:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4364) · [LMX adapter: ui.lm2:1121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1121) · [nuklear.h:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4364) · [LMX adapter: ui.lm2:1121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1121)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c55e0a5ecff3945d).

  <a id="reading-method-capi_c55e0a5ecff3945d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_cyrillic_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7475)

  **Форма вызова [`nk_font_cyrillic_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7475):**

  ```lm2
  ui.nuklear\nk_font_cyrillic_glyph_ranges()
  ```

  **Реализация в заголовке:** [nuklear.h:16987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-16987) · [LMX adapter: ui.lm2:7465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7465)

  Источник: [nuklear.h:4355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4355) · [LMX adapter: ui.lm2:7465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7465)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_42965cd47e7fdef5).

  <a id="reading-method-capi_42965cd47e7fdef5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_default_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7481)

  некоторые диапазоны кодов языковых глифов

  **Форма вызова [`nk_font_default_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7481):**

  ```lm2
  ui.nuklear\nk_font_default_glyph_ranges()
  ```

  <a id="worked-capi_14eb968b7c6df019"></a>
  **Пример на LMX · `nk_font_default_glyph_ranges`**

  Сохраним адрес, возвращённый `nk_font_default_glyph_ranges`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@ui.nuklear\nk_rune ui.nuklear\nk_font_default_glyph_ranges()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [nuklear.h:16968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-16968) · [LMX adapter: ui.lm2:7465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7465)

  Источник: [nuklear.h:4352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4352) · [LMX adapter: ui.lm2:7465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7465) · [nuklear.h:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4353) · [LMX adapter: ui.lm2:7465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7465)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_14eb968b7c6df019).

  <a id="reading-method-capi_14eb968b7c6df019"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_find_glyph`](../../docs/core_catalog/bindings/ui.lm2#L1899)

  **Форма вызова [`nk_font_find_glyph`](../../docs/core_catalog/bindings/ui.lm2#L1899):**

  ```lm2
  ui.nuklear\nk_font_find_glyph(input_arg1 input_unicode)
  ```

  **Реализация в заголовке:** [nuklear.h:17400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-17400) · [LMX adapter: ui.lm2:1891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1891)

  Источник: [nuklear.h:4377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4377) · [LMX adapter: ui.lm2:1891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1891) · [nuklear.h:4316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4316) · [LMX adapter: ui.lm2:1891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1891)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5500517c5e5ea639).

  <a id="reading-method-capi_5500517c5e5ea639"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_font_korean_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7486)

  **Форма вызова [`nk_font_korean_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7486):**

  ```lm2
  ui.nuklear\nk_font_korean_glyph_ranges()
  ```

  **Реализация в заголовке:** [nuklear.h:16999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-16999) · [LMX adapter: ui.lm2:7465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7465)

  Источник: [nuklear.h:4356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4356) · [LMX adapter: ui.lm2:7465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7465)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5bb1001f66b73c18).

  <a id="reading-method-capi_5bb1001f66b73c18"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_input_glyph`](../../docs/core_catalog/bindings/ui.lm2#L4450)

  Преобразует закодированную руну Юникода в UTF-8  и копирует результат во внутренний текстовый buffer.

  **Форма вызова [`nk_input_glyph`](../../docs/core_catalog/bindings/ui.lm2#L4450):**

  ```lm2
  ui.nuklear\nk_input_glyph(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: сохраняет до NK_INPUT_MAX byte между `nk_input_begin` и `nk_input_end`.

  ```c
  void nk_input_glyph(struct nk_context *ctx, const nk_glyph g);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:18387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18387) · [LMX adapter: ui.lm2:4443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4443)

  Источник: [nuklear.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-926) · [LMX adapter: ui.lm2:4443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4443) · [nuklear.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-939) · [LMX adapter: ui.lm2:4443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4443)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7a7545ccb702493b).

  <a id="reading-method-capi_7a7545ccb702493b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_style_pop_font`](../../docs/core_catalog/bindings/ui.lm2#L7923)

  **Форма вызова [`nk_style_pop_font`](../../docs/core_catalog/bindings/ui.lm2#L7923):**

  ```lm2
  ui.nuklear\nk_style_pop_font(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:19486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19486) · [LMX adapter: ui.lm2:7893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7893)

  Источник: [nuklear.h:3946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3946) · [LMX adapter: ui.lm2:7893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7893) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:7893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7893)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6b6b41f47e14c91a).

  <a id="reading-method-capi_6b6b41f47e14c91a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_style_push_font`](../../docs/core_catalog/bindings/ui.lm2#L5900)

  **Форма вызова [`nk_style_push_font`](../../docs/core_catalog/bindings/ui.lm2#L5900):**

  ```lm2
  ui.nuklear\nk_style_push_font(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:19466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19466) · [LMX adapter: ui.lm2:5881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5881)

  Источник: [nuklear.h:3939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3939) · [LMX adapter: ui.lm2:5881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5881) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5881)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4a0a2f6e00d6f60c).

  <a id="reading-method-capi_4a0a2f6e00d6f60c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_style_set_font`](../../docs/core_catalog/bindings/ui.lm2#L5912)

  **Форма вызова [`nk_style_set_font`](../../docs/core_catalog/bindings/ui.lm2#L5912):**

  ```lm2
  ui.nuklear\nk_style_set_font(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:19453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19453) · [LMX adapter: ui.lm2:5904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5904)

  Источник: [nuklear.h:3934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3934) · [LMX adapter: ui.lm2:5904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5904) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5904)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9690dc8b64844b99).

  <a id="reading-method-capi_9690dc8b64844b99"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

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

- [`ui.nk_str_append_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7084)

  **Форма вызова [`nk_str_append_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7084):**

  ```lm2
  ui.nuklear\nk_str_append_str_char(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:8892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8892) · [LMX adapter: ui.lm2:7076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7076)

  Источник: [nuklear.h:4496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4496) · [LMX adapter: ui.lm2:7076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7076) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7076)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c5ca31253640f840).

  <a id="reading-method-capi_c5ca31253640f840"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_append_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7106)

  **Форма вызова [`nk_str_append_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7106):**

  ```lm2
  ui.nuklear\nk_str_append_text_char(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:8879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8879) · [LMX adapter: ui.lm2:7096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7096)

  Источник: [nuklear.h:4495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4495) · [LMX adapter: ui.lm2:7096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7096) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7096)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b08bcf42e0780803).

  <a id="reading-method-capi_b08bcf42e0780803"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7138)

  **Форма вызова [`nk_str_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7138):**

  ```lm2
  ui.nuklear\nk_str_at_char(input_arg1 input_pos)
  ```

  **Реализация в заголовке:** [nuklear.h:9158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9158) · [LMX adapter: ui.lm2:7130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7130)

  Источник: [nuklear.h:4517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4517) · [LMX adapter: ui.lm2:7130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7130) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7130)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0aa659f5434cfad8).

  <a id="reading-method-capi_0aa659f5434cfad8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_at_char_const`](../../docs/core_catalog/bindings/ui.lm2#L2079)

  **Форма вызова [`nk_str_at_char_const`](../../docs/core_catalog/bindings/ui.lm2#L2079):**

  ```lm2
  ui.nuklear\nk_str_at_char_const(input_arg1 input_pos)
  ```

  **Реализация в заголовке:** [nuklear.h:9201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9201) · [LMX adapter: ui.lm2:2071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2071)

  Источник: [nuklear.h:4520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4520) · [LMX adapter: ui.lm2:2071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2071) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:2071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2071)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_009d8c5143397d56).

  <a id="reading-method-capi_009d8c5143397d56"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_at_const`](../../docs/core_catalog/bindings/ui.lm2#L2108)

  **Форма вызова [`nk_str_at_const`](../../docs/core_catalog/bindings/ui.lm2#L2108):**

  ```lm2
  ui.nuklear\nk_str_at_const(input_arg1 input_pos input_unicode input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9208) · [LMX adapter: ui.lm2:2096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2096)

  Источник: [nuklear.h:4521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4521) · [LMX adapter: ui.lm2:2096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2096) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:2096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2096)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8ef7f14653648a81).

  <a id="reading-method-capi_8ef7f14653648a81"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_clear`](../../docs/core_catalog/bindings/ui.lm2#L8252)

  **Форма вызова [`nk_str_clear`](../../docs/core_catalog/bindings/ui.lm2#L8252):**

  ```lm2
  ui.nuklear\nk_str_clear(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:9280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9280) · [LMX adapter: ui.lm2:8247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8247)

  Источник: [nuklear.h:4492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4492) · [LMX adapter: ui.lm2:8247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8247) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:8247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8247)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fe0c7ac3c626f6ef).

  <a id="reading-method-capi_fe0c7ac3c626f6ef"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_delete_chars`](../../docs/core_catalog/bindings/ui.lm2#L7229)

  **Форма вызова [`nk_str_delete_chars`](../../docs/core_catalog/bindings/ui.lm2#L7229):**

  ```lm2
  ui.nuklear\nk_str_delete_chars(input_arg1 input_pos input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9117) · [LMX adapter: ui.lm2:7221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7221)

  Источник: [nuklear.h:4514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4514) · [LMX adapter: ui.lm2:7221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7221) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7221)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_71d9501b68fa36b2).

  <a id="reading-method-capi_71d9501b68fa36b2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_free`](../../docs/core_catalog/bindings/ui.lm2#L8258)

  **Форма вызова [`nk_str_free`](../../docs/core_catalog/bindings/ui.lm2#L8258):**

  ```lm2
  ui.nuklear\nk_str_free(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:9287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9287) · [LMX adapter: ui.lm2:8247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8247)

  Источник: [nuklear.h:4493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4493) · [LMX adapter: ui.lm2:8247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8247) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:8247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8247)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b9bac94579067d58).

  <a id="reading-method-capi_b9bac94579067d58"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_get`](../../docs/core_catalog/bindings/ui.lm2#L8243)

  **Форма вызова [`nk_str_get`](../../docs/core_catalog/bindings/ui.lm2#L8243):**

  ```lm2
  ui.nuklear\nk_str_get(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:9252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9252) · [LMX adapter: ui.lm2:8237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8237)

  Источник: [nuklear.h:4523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4523) · [LMX adapter: ui.lm2:8237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8237) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:8237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8237)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_221c7ae77b2a0d45).

  <a id="reading-method-capi_221c7ae77b2a0d45"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_get_const`](../../docs/core_catalog/bindings/ui.lm2#L7840)

  **Форма вызова [`nk_str_get_const`](../../docs/core_catalog/bindings/ui.lm2#L7840):**

  ```lm2
  ui.nuklear\nk_str_get_const(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:9259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9259) · [LMX adapter: ui.lm2:7834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7834)

  Источник: [nuklear.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4524) · [LMX adapter: ui.lm2:7834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7834) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7834)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8c5438742e7f03ec).

  <a id="reading-method-capi_8c5438742e7f03ec"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_init`](../../docs/core_catalog/bindings/ui.lm2#L7343)

  **Форма вызова [`nk_str_init`](../../docs/core_catalog/bindings/ui.lm2#L7343):**

  ```lm2
  ui.nuklear\nk_str_init(input_arg1 input_arg2 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:8867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8867) · [LMX adapter: ui.lm2:7333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7333)

  Источник: [nuklear.h:4490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4490) · [LMX adapter: ui.lm2:7333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7333) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7333)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5648aa1b78e6d76e).

  <a id="reading-method-capi_5648aa1b78e6d76e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8264)

  **Форма вызова [`nk_str_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8264):**

  ```lm2
  ui.nuklear\nk_str_init_default(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:8855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8855) · [LMX adapter: ui.lm2:8247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8247)

  Источник: [nuklear.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4488) · [LMX adapter: ui.lm2:8247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8247) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:8247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8247)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8c7d9a8b063cae77).

  <a id="reading-method-capi_8c7d9a8b063cae77"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7300)

  **Форма вызова [`nk_str_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7300):**

  ```lm2
  ui.nuklear\nk_str_init_fixed(input_arg1 input_memory input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:8873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8873) · [LMX adapter: ui.lm2:7291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7291)

  Источник: [nuklear.h:4491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4491) · [LMX adapter: ui.lm2:7291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7291) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7291)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b447b950c2ca3d52).

  <a id="reading-method-capi_b447b950c2ca3d52"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

  <a id="scenario-more_systems_nuklear_utf8_edit"></a>
  **Удалить символ UTF-8 из редакторского буфера**

  Поместим строку «AéB» в строковый буфер Nuklear. В ней три символа, но четыре байта UTF-8: буква é занимает два байта.

  ```lm3
  include: "../bindings/ui.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsNuklearUtf8Edit:
      return: int
      run:
          memory :[32]char
          text :ui.nuklear\struct_nk_str
          ui.nuklear\nk_str_init_fixed(@text @memory[0] 32)
          standard.assert(ui.nuklear\nk_str_append_text_utf8(@text "AéB" 3) = 3)
          standard.assert(ui.nuklear\nk_str_len(@text) = 3 && ui.nuklear\nk_str_len_char(@text) = 4)
          ui.nuklear\nk_str_delete_runes(@text 1 1)
          standard.assert(ui.nuklear\nk_str_len(@text) = 2 && ui.nuklear\nk_str_len_char(@text) = 2)
          standard.assert(standard.memcmp(ui.nuklear\nk_str_get_const(@text) "AB" 2) = 0)
          ui.nuklear\nk_str_free(@text)
          standard.puts("Nuklear UTF-8 edit: A\u00e9B -> AB")
          return: 0
  ```

  Удаление символа с индексом 1 даёт «AB». Счётчики символов и байтов после удаления равны двум.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_nuklear_utf8_edit.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_nuklear_utf8_edit.lm3&lang=ru&ref=main#line-1)

- [`ui.nk_str_insert_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7189)

  **Форма вызова [`nk_str_insert_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7189):**

  ```lm2
  ui.nuklear\nk_str_insert_at_char(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:8958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8958) · [LMX adapter: ui.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7177)

  Источник: [nuklear.h:4502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4502) · [LMX adapter: ui.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7177) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7177)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d5dd134eaff9f054).

  <a id="reading-method-capi_d5dd134eaff9f054"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_insert_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7164)

  **Форма вызова [`nk_str_insert_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7164):**

  ```lm2
  ui.nuklear\nk_str_insert_str_char(input_arg1 input_pos input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:9017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9017) · [LMX adapter: ui.lm2:7154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7154)

  Источник: [nuklear.h:4506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4506) · [LMX adapter: ui.lm2:7154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7154) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7154)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6300bdbab0fb0972).

  <a id="reading-method-capi_6300bdbab0fb0972"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_insert_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7207)

  **Форма вызова [`nk_str_insert_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7207):**

  ```lm2
  ui.nuklear\nk_str_insert_text_char(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:9012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9012) · [LMX adapter: ui.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7177)

  Источник: [nuklear.h:4505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4505) · [LMX adapter: ui.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7177) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7177)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7019699817a0121f).

  <a id="reading-method-capi_7019699817a0121f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_len`](../../docs/core_catalog/bindings/ui.lm2#L7850)

  **Форма вызова [`nk_str_len`](../../docs/core_catalog/bindings/ui.lm2#L7850):**

  ```lm2
  ui.nuklear\nk_str_len(input_arg1)
  ```

  <a id="worked-capi_0d50edddd812c115"></a>
  **Пример на LMX · `nk_str_len`**

  Сравним результат `nk_str_len` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := ui.nuklear\nk_str_len(inputStructNkStr1), atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [nuklear.h:9266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9266) · [LMX adapter: ui.lm2:7844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7844)

  Источник: [nuklear.h:4525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4525) · [LMX adapter: ui.lm2:7844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7844) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7844)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0d50edddd812c115).

  <a id="reading-method-capi_0d50edddd812c115"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_len_char`](../../docs/core_catalog/bindings/ui.lm2#L7856)

  **Форма вызова [`nk_str_len_char`](../../docs/core_catalog/bindings/ui.lm2#L7856):**

  ```lm2
  ui.nuklear\nk_str_len_char(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:9273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9273) · [LMX adapter: ui.lm2:7844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7844)

  Источник: [nuklear.h:4526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4526) · [LMX adapter: ui.lm2:7844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7844) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7844)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6d099b19ea273bb1).

  <a id="reading-method-capi_6d099b19ea273bb1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_remove_chars`](../../docs/core_catalog/bindings/ui.lm2#L7126)

  **Форма вызова [`nk_str_remove_chars`](../../docs/core_catalog/bindings/ui.lm2#L7126):**

  ```lm2
  ui.nuklear\nk_str_remove_chars(input_arg1 input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9086) · [LMX adapter: ui.lm2:7119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7119)

  Источник: [nuklear.h:4512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4512) · [LMX adapter: ui.lm2:7119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7119) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7119)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_41ded7d6bd659bac).

  <a id="reading-method-capi_41ded7d6bd659bac"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_stricmp`](../../docs/core_catalog/bindings/ui.lm2#L933)

  **Форма вызова [`nk_stricmp`](../../docs/core_catalog/bindings/ui.lm2#L933):**

  ```lm2
  ui.nuklear\nk_stricmp(input_s1 input_s2)
  ```

  **Реализация в заголовке:** [nuklear.h:7101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7101) · [LMX adapter: ui.lm2:927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-927)

  Источник: [nuklear.h:4069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4069) · [LMX adapter: ui.lm2:927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-927) · [nuklear.h:4069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4069) · [LMX adapter: ui.lm2:927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-927)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_528ac2690a93368c).

  <a id="reading-method-capi_528ac2690a93368c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_stricmpn`](../../docs/core_catalog/bindings/ui.lm2#L1271)

  **Форма вызова [`nk_stricmpn`](../../docs/core_catalog/bindings/ui.lm2#L1271):**

  ```lm2
  ui.nuklear\nk_stricmpn(input_s1 input_s2 input_n)
  ```

  **Реализация в заголовке:** [nuklear.h:7123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7123) · [LMX adapter: ui.lm2:1263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1263)

  Источник: [nuklear.h:4070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4070) · [LMX adapter: ui.lm2:1263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1263) · [nuklear.h:4070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4070) · [LMX adapter: ui.lm2:1263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1263)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_41dd82314cc43c2f).

  <a id="reading-method-capi_41dd82314cc43c2f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_strlen`](../../docs/core_catalog/bindings/ui.lm2#L942)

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

  **Форма вызова [`nk_strlen`](../../docs/core_catalog/bindings/ui.lm2#L942):**

  ```lm2
  ui.nuklear\nk_strlen(input_str)
  ```

  **Реализация в заголовке:** [nuklear.h:7001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7001) · [LMX adapter: ui.lm2:937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-937)

  Источник: [nuklear.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4068) · [LMX adapter: ui.lm2:937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-937) · [overview.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-1148)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_de420af4d5515780).

  <a id="reading-method-capi_de420af4d5515780"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_strmatch_fuzzy_string`](../../docs/core_catalog/bindings/ui.lm2#L1284)

  **Форма вызова [`nk_strmatch_fuzzy_string`](../../docs/core_catalog/bindings/ui.lm2#L1284):**

  ```lm2
  ui.nuklear\nk_strmatch_fuzzy_string(input_str input_pattern input_out_score)
  ```

  **Реализация в заголовке:** [nuklear.h:7308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7308) · [LMX adapter: ui.lm2:1276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1276)

  Источник: [nuklear.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4079) · [LMX adapter: ui.lm2:1276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1276) · [nuklear.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4079) · [LMX adapter: ui.lm2:1276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1276)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4d1435ccfb2d161b).

  <a id="reading-method-capi_4d1435ccfb2d161b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_strmatch_fuzzy_text`](../../docs/core_catalog/bindings/ui.lm2#L1312)

  **Форма вызова [`nk_strmatch_fuzzy_text`](../../docs/core_catalog/bindings/ui.lm2#L1312):**

  ```lm2
  ui.nuklear\nk_strmatch_fuzzy_text(input_txt input_txt_len input_pattern input_out_score)
  ```

  **Реализация в заголовке:** [nuklear.h:7187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7187) · [LMX adapter: ui.lm2:1301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1301)

  Источник: [nuklear.h:4080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4080) · [LMX adapter: ui.lm2:1301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1301) · [nuklear.h:4080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4080) · [LMX adapter: ui.lm2:1301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1301)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_303abd7fd70b68e9).

  <a id="reading-method-capi_303abd7fd70b68e9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_strtod`](../../docs/core_catalog/bindings/ui.lm2#L1355)

  **Форма вызова [`nk_strtod`](../../docs/core_catalog/bindings/ui.lm2#L1355):**

  ```lm2
  ui.nuklear\nk_strtod(input_str input_endptr)
  ```

  **Реализация в заголовке:** [nuklear.h:7034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7034) · [LMX adapter: ui.lm2:1348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1348)

  Источник: [nuklear.h:4076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4076) · [LMX adapter: ui.lm2:1348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1348) · [nuklear.h:4076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4076) · [LMX adapter: ui.lm2:1348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1348)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_15c7c28291af5bbc).

  <a id="reading-method-capi_15c7c28291af5bbc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_strtof`](../../docs/core_catalog/bindings/ui.lm2#L1366)

  **Форма вызова [`nk_strtof`](../../docs/core_catalog/bindings/ui.lm2#L1366):**

  ```lm2
  ui.nuklear\nk_strtof(input_str input_endptr)
  ```

  **Реализация в заголовке:** [nuklear.h:7092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7092) · [LMX adapter: ui.lm2:1359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1359)

  Источник: [nuklear.h:4072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4072) · [LMX adapter: ui.lm2:1359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1359) · [nuklear.h:4072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4072) · [LMX adapter: ui.lm2:1359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1359)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a99b60b3fa344e95).

  <a id="reading-method-capi_a99b60b3fa344e95"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_strtoi`](../../docs/core_catalog/bindings/ui.lm2#L1377)

  **Форма вызова [`nk_strtoi`](../../docs/core_catalog/bindings/ui.lm2#L1377):**

  ```lm2
  ui.nuklear\nk_strtoi(input_str input_endptr)
  ```

  **Реализация в заголовке:** [nuklear.h:7009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7009) · [LMX adapter: ui.lm2:1370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1370)

  Источник: [nuklear.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4071) · [LMX adapter: ui.lm2:1370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1370) · [nuklear.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4071) · [LMX adapter: ui.lm2:1370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1370)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3beaea7a9d583664).

  <a id="reading-method-capi_3beaea7a9d583664"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

<a id="example-capi_de420af4d5515780"></a>
#### Пример на LMX · `nk_strlen`

Для подписи `LMX` в виде строки C найдём размер буфера копии с завершающим нулём.

```lm2
CaptionStorage:
    const: text :@char
    return: int
    run:
        length :int ui.nuklear\nk_strlen(text)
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

- [`ui.nk_str_append_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7313)

  **Форма вызова [`nk_str_append_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7313):**

  ```lm2
  ui.nuklear\nk_str_append_str_runes(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:8943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8943) · [LMX adapter: ui.lm2:7305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7305)

  Источник: [nuklear.h:4500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4500) · [LMX adapter: ui.lm2:7305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7305) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7305)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_67f3750148e9ab0d).

  <a id="reading-method-capi_67f3750148e9ab0d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_append_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7091)

  **Форма вызова [`nk_str_append_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7091):**

  ```lm2
  ui.nuklear\nk_str_append_str_utf8(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:8909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8909) · [LMX adapter: ui.lm2:7076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7076)

  Источник: [nuklear.h:4498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4498) · [LMX adapter: ui.lm2:7076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7076) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7076)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ab44dee372834552).

  <a id="reading-method-capi_ab44dee372834552"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_append_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7328)

  **Форма вызова [`nk_str_append_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7328):**

  ```lm2
  ui.nuklear\nk_str_append_text_runes(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:8927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8927) · [LMX adapter: ui.lm2:7318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7318)

  Источник: [nuklear.h:4499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4499) · [LMX adapter: ui.lm2:7318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7318) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7318)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d18ecd9a1ba2b650).

  <a id="reading-method-capi_d18ecd9a1ba2b650"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_append_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7114)

  **Форма вызова [`nk_str_append_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7114):**

  ```lm2
  ui.nuklear\nk_str_append_text_utf8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:8897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8897) · [LMX adapter: ui.lm2:7096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7096)

  Источник: [nuklear.h:4497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4497) · [LMX adapter: ui.lm2:7096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7096) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7096)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b944ea843a35d78a).

  <a id="reading-method-capi_b944ea843a35d78a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7286)

  **Форма вызова [`nk_str_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7286):**

  ```lm2
  ui.nuklear\nk_str_at_rune(input_arg1 input_pos input_unicode input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9165) · [LMX adapter: ui.lm2:7274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7274)

  Источник: [nuklear.h:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4518) · [LMX adapter: ui.lm2:7274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7274) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7274)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b0efcf5327eee886).

  <a id="reading-method-capi_b0efcf5327eee886"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_delete_runes`](../../docs/core_catalog/bindings/ui.lm2#L7237)

  **Форма вызова [`nk_str_delete_runes`](../../docs/core_catalog/bindings/ui.lm2#L7237):**

  ```lm2
  ui.nuklear\nk_str_delete_runes(input_arg1 input_pos input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9134) · [LMX adapter: ui.lm2:7221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7221)

  Источник: [nuklear.h:4515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4515) · [LMX adapter: ui.lm2:7221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7221) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7221)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d03bf49accdd465c).

  <a id="reading-method-capi_d03bf49accdd465c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_insert_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7198)

  **Форма вызова [`nk_str_insert_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7198):**

  ```lm2
  ui.nuklear\nk_str_insert_at_rune(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:8993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8993) · [LMX adapter: ui.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7177)

  Источник: [nuklear.h:4503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4503) · [LMX adapter: ui.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7177) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7177)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b50effded4a6df5f).

  <a id="reading-method-capi_b50effded4a6df5f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_insert_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7252)

  **Форма вызова [`nk_str_insert_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7252):**

  ```lm2
  ui.nuklear\nk_str_insert_str_runes(input_arg1 input_pos input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:9071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9071) · [LMX adapter: ui.lm2:7242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7242)

  Источник: [nuklear.h:4510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4510) · [LMX adapter: ui.lm2:7242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7242) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7242)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_bf437a01d4c32765).

  <a id="reading-method-capi_bf437a01d4c32765"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_insert_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7172)

  **Форма вызова [`nk_str_insert_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7172):**

  ```lm2
  ui.nuklear\nk_str_insert_str_utf8(input_arg1 input_pos input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:9037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9037) · [LMX adapter: ui.lm2:7154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7154)

  Источник: [nuklear.h:4508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4508) · [LMX adapter: ui.lm2:7154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7154) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7154)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cfba6f4d0a574645).

  <a id="reading-method-capi_cfba6f4d0a574645"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_insert_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7269)

  **Форма вызова [`nk_str_insert_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7269):**

  ```lm2
  ui.nuklear\nk_str_insert_text_runes(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:9055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9055) · [LMX adapter: ui.lm2:7257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7257)

  Источник: [nuklear.h:4509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4509) · [LMX adapter: ui.lm2:7257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7257) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7257)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_55515f68e834d37b).

  <a id="reading-method-capi_55515f68e834d37b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_insert_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7216)

  **Форма вызова [`nk_str_insert_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7216):**

  ```lm2
  ui.nuklear\nk_str_insert_text_utf8(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:9022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9022) · [LMX adapter: ui.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7177)

  Источник: [nuklear.h:4507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4507) · [LMX adapter: ui.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7177) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7177)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d4ae6936700f7362).

  <a id="reading-method-capi_d4ae6936700f7362"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_remove_runes`](../../docs/core_catalog/bindings/ui.lm2#L7149)

  **Форма вызова [`nk_str_remove_runes`](../../docs/core_catalog/bindings/ui.lm2#L7149):**

  ```lm2
  ui.nuklear\nk_str_remove_runes(input_str input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:9096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9096) · [LMX adapter: ui.lm2:7142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7142)

  Источник: [nuklear.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4513) · [LMX adapter: ui.lm2:7142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7142) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:7142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7142)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_84984517c89e8617).

  <a id="reading-method-capi_84984517c89e8617"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_str_rune_at`](../../docs/core_catalog/bindings/ui.lm2#L2091)

  **Форма вызова [`nk_str_rune_at`](../../docs/core_catalog/bindings/ui.lm2#L2091):**

  ```lm2
  ui.nuklear\nk_str_rune_at(input_arg1 input_pos)
  ```

  **Реализация в заголовке:** [nuklear.h:9244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-9244) · [LMX adapter: ui.lm2:2083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2083)

  Источник: [nuklear.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4519) · [LMX adapter: ui.lm2:2083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2083) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4482) · [LMX adapter: ui.lm2:2083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2083)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c799a8f91cfdb4be).

  <a id="reading-method-capi_c799a8f91cfdb4be"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_utf_at`](../../docs/core_catalog/bindings/ui.lm2#L1329)

  **Форма вызова [`nk_utf_at`](../../docs/core_catalog/bindings/ui.lm2#L1329):**

  ```lm2
  ui.nuklear\nk_utf_at(input_buffer input_length input_index input_unicode input_len)
  ```

  **Реализация в заголовке:** [nuklear.h:8530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8530) · [LMX adapter: ui.lm2:1317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1317)

  Источник: [nuklear.h:4089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4089) · [LMX adapter: ui.lm2:1317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1317) · [nuklear.h:4089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4089) · [LMX adapter: ui.lm2:1317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1317)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ccef0908ebf2c811).

  <a id="reading-method-capi_ccef0908ebf2c811"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_utf_decode`](../../docs/core_catalog/bindings/ui.lm2#L1343)

  **Форма вызова [`nk_utf_decode`](../../docs/core_catalog/bindings/ui.lm2#L1343):**

  ```lm2
  ui.nuklear\nk_utf_decode(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:8459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8459) · [LMX adapter: ui.lm2:1334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1334)

  Источник: [nuklear.h:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4086) · [LMX adapter: ui.lm2:1334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1334) · [nuklear.h:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4086) · [LMX adapter: ui.lm2:1334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1334)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_27724940f9cd028a).

  <a id="reading-method-capi_27724940f9cd028a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_utf_encode`](../../docs/core_catalog/bindings/ui.lm2#L1505)

  **Форма вызова [`nk_utf_encode`](../../docs/core_catalog/bindings/ui.lm2#L1505):**

  ```lm2
  ui.nuklear\nk_utf_encode(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:8492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8492) · [LMX adapter: ui.lm2:1496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1496)

  Источник: [nuklear.h:4087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4087) · [LMX adapter: ui.lm2:1496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1496) · [nuklear.h:4087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4087) · [LMX adapter: ui.lm2:1496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1496)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_40dc31df401139f1).

  <a id="reading-method-capi_40dc31df401139f1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_utf_len`](../../docs/core_catalog/bindings/ui.lm2#L1296)

  **Форма вызова [`nk_utf_len`](../../docs/core_catalog/bindings/ui.lm2#L1296):**

  ```lm2
  ui.nuklear\nk_utf_len(input_arg1 input_byte_len)
  ```

  <a id="worked-capi_a9639d1458ff17a8"></a>
  **Пример на LMX · `nk_utf_len`**

  Сравним результат `nk_utf_len` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := ui.nuklear\nk_utf_len(inputCharPtr1 byte_len)
      atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [nuklear.h:8507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8507) · [LMX adapter: ui.lm2:1289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1289)

  Источник: [nuklear.h:4088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4088) · [LMX adapter: ui.lm2:1289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1289) · [nuklear.h:8507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8507) · [LMX adapter: ui.lm2:1289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1289)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a9639d1458ff17a8).

  <a id="reading-method-capi_a9639d1458ff17a8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
