# Элементы управления

Элементы управления — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `ui`.

Элемент управления получает текущее состояние и возвращает результат взаимодействия. Разместите его в активном окне или контейнере, передайте редактируемое значение и обработайте изменение; выпадающие списки и popup добавляют собственную область содержимого.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L8) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L899) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

<a id="purpose-widgets"></a>
## Элементы управления

### Деревья и раскрываемые разделы

Узел дерева или заголовок раскрывает вложенную область элементов.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст дерева; каждому успешному push/begin соответствует pop/end. |
| `label`, `opt`, `arg2` (`type`), `title` | Текст узла и вид элемента дерева; opt задаёт параметры Microui. |
| `initial_state`, `selected`, `state` | Initial_state задаёт начальную свёрнутость. State и selected передаются указателями: элемент читает и обновляет раскрытие и выделение. |
| `hash`, `len`, `seed`, `seed` (`line`) | Входные len байтов hash и seed формируют стабильный ID узла, независимый от отображаемого заголовка. |

- [`ui.mu_begin_treenode_ex`](../../docs/core_catalog/bindings/ui.lm2#L111)

  **Форма вызова [`mu_begin_treenode_ex`](../../docs/core_catalog/bindings/ui.lm2#L111):**

  ```lm2
  ui.microui\mu_begin_treenode_ex(input_ctx input_label input_opt)
  ```

  **Реализация C:** [microui.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-972)

  Источник: [microui.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-286) · [LMX adapter: ui.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-102) · [microui.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-286) · [LMX adapter: ui.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_0a37f6f91a932946).

  <a id="reading-method-capi_0a37f6f91a932946"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_end_treenode`](../../docs/core_catalog/bindings/ui.lm2#L660)

  **Форма вызова [`mu_end_treenode`](../../docs/core_catalog/bindings/ui.lm2#L660):**

  ```lm2
  ui.microui\mu_end_treenode(input_ctx)
  ```

  **Реализация C:** [microui.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-982)

  Источник: [microui.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-287) · [LMX adapter: ui.lm2:636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-636)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_d8c8b7ec74853b0a).

  <a id="reading-method-capi_d8c8b7ec74853b0a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_header_ex`](../../docs/core_catalog/bindings/ui.lm2#L118)

  **Форма вызова [`mu_header_ex`](../../docs/core_catalog/bindings/ui.lm2#L118):**

  ```lm2
  ui.microui\mu_header_ex(input_ctx input_label input_opt)
  ```

  **Реализация C:** [microui.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-967)

  Источник: [microui.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-285) · [LMX adapter: ui.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-102) · [microui.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-285) · [LMX adapter: ui.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_db951bd3d78f0130).

  <a id="reading-method-capi_db951bd3d78f0130"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_tree_element_pop`](../../docs/core_catalog/bindings/ui.lm2#L8132)

  **Фрагмент исходного примера:**

  ```c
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
  nk_tree_pop(ctx);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_tree_element_pop`](../../docs/core_catalog/bindings/ui.lm2#L8132):**

  ```lm2
  ui.nuklear\nk_tree_element_pop(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:23364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23364) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3286) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [overview.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-1123)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1e7d4b45c273d94c).

  <a id="reading-method-capi_1e7d4b45c273d94c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_tree_element_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L4960)

  **Форма вызова [`nk_tree_element_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L4960):**

  ```lm2
  ui.nuklear\nk_tree_element_push_hashed(input_arg1 input_arg2 input_title input_initial_state input_selected input_hash input_len input_seed)
  ```

  **Реализация в заголовке:** [nuklear.h:23350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23350) · [LMX adapter: ui.lm2:4941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4941)

  Источник: [nuklear.h:3284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3284) · [LMX adapter: ui.lm2:4941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4941) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:4941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4941)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ccecac541ae04e23).

  <a id="reading-method-capi_ccecac541ae04e23"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_tree_pop`](../../docs/core_catalog/bindings/ui.lm2#L8139)

  # # nk_tree_pop Завершает складную секцию UI ```c void nk_tree_pop(struct nk_context*); ```

  **Фрагмент исходного примера:**

  ```c
      nk_menu_item_label(ctx, "New", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Open", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Save", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Close", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Exit", NK_TEXT_LEFT);
      nk_tree_pop(ctx);
  } else menu_state = (menu_state == MENU_FILE) ? MENU_NONE: menu_state;

  state = (menu_state == MENU_EDIT) ? NK_MAXIMIZED: NK_MINIMIZED;
  if (nk_tree_state_push(ctx, NK_TREE_TAB, "EDIT", &state)) {
      menu_state = MENU_EDIT;
      nk_menu_item_label(ctx, "Copy", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Delete", NK_TEXT_LEFT);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_tree_pop`](../../docs/core_catalog/bindings/ui.lm2#L8139):**

  ```lm2
  ui.nuklear\nk_tree_pop(input_arg1)
  ```

  <a id="worked-capi_32608a5b40f2167e"></a>
  **Пример на LMX · `nk_tree_pop`**

  Посчитаем вызовы `nk_tree_pop` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui.nuklear\nk_tree_pop(inputStructNkContext1)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:23207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23207) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3219) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [nuklear.h:3230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3230) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_32608a5b40f2167e).

  <a id="reading-method-capi_32608a5b40f2167e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_tree_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L4936)

  # # nk_tree_push_hashed Запуск свертываемого раздела UI с внутренним управлением состоянием с полным контролем над внутренним уникальным ID, используемым для хранения состояния ```c nk_bool nk_tree_push_hashed(struct nk_context*, enum nk_tree_type, const char *title, enum nk_collapse_states initial_state, const char *hash, int len,int seed); ```.

  **Результат:** `true(1)`, если отображается и заполняется виджетами, или `false(0)` в противном случае.

  **Форма вызова [`nk_tree_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L4936):**

  ```lm2
  ui.nuklear\nk_tree_push_hashed(input_arg1 input_arg2 input_title input_initial_state input_hash input_len input_seed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:23193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23193) · [LMX adapter: ui.lm2:4914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4914)

  Источник: [nuklear.h:3129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3129) · [LMX adapter: ui.lm2:4914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4914) · [nuklear.h:3149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3149) · [LMX adapter: ui.lm2:4914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4914)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_efd02c6a1e819926).

  <a id="reading-method-capi_efd02c6a1e819926"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_tree_state_pop`](../../docs/core_catalog/bindings/ui.lm2#L8146)

  # # nk_tree_state_pop Завершает складную секцию UI ```c void nk_tree_state_pop(struct nk_context*); ```

  **Форма вызова [`nk_tree_state_pop`](../../docs/core_catalog/bindings/ui.lm2#L8146):**

  ```lm2
  ui.nuklear\nk_tree_state_pop(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:23174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23174) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3269) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [nuklear.h:3280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3280) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ba3a825a2699b783).

  <a id="reading-method-capi_ba3a825a2699b783"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_tree_state_push`](../../docs/core_catalog/bindings/ui.lm2#L4982)

  # # nk_tree_state_push Запуск складного раздела UI с внешним управлением состоянием ```c nk_bool nk_tree_state_push(struct nk_context*, enum nk_tree_type, const char *title, enum nk_collapse_states *state); ```

  **Результат:** `true(1)`, если отображается и заполняется виджетами, или `false(0)` в противном случае.

  **Фрагмент исходного примера:**

  ```c
  enum menu_state {MENU_NONE,MENU_FILE, MENU_EDIT,MENU_VIEW,MENU_CHART};
  static enum menu_state menu_state = MENU_NONE;
  enum nk_collapse_states state;

  state = (menu_state == MENU_FILE) ? NK_MAXIMIZED: NK_MINIMIZED;
  if (nk_tree_state_push(ctx, NK_TREE_TAB, "FILE", &state)) {
      menu_state = MENU_FILE;
      nk_menu_item_label(ctx, "New", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Open", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Save", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Close", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Exit", NK_TEXT_LEFT);
      nk_tree_pop(ctx);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_tree_state_push`](../../docs/core_catalog/bindings/ui.lm2#L4982):**

  ```lm2
  ui.nuklear\nk_tree_state_push(input_arg1 input_arg2 input_title input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:23162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23162) · [LMX adapter: ui.lm2:4965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4965)

  Источник: [nuklear.h:3232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3232) · [LMX adapter: ui.lm2:4965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4965) · [nuklear.h:3248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3248) · [LMX adapter: ui.lm2:4965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4965)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2ab42c87768c7937).

  <a id="reading-method-capi_2ab42c87768c7937"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Кнопки и переключатели

Кнопка сообщает об активации, а переключатель редактирует состояние выбора.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст, в котором создаётся кнопка или учитывается событие мыши. |
| `label`, `icon`, `opt`, `state`, `arg2` (`color`) | Microui получает подпись, ID значка и параметры; checkbox обновляет state через указатель. Nk_button_color получает цвет кнопки. |
| `arg2` (`behavior`) | Режим реакции кнопок NK_BUTTON_DEFAULT или NK_BUTTON_REPEATER; push/pop временно меняет его. |
| `arg2` (`id`), `x`, `y`, `down` | Input_button получает ID кнопки мыши, координаты и новое состояние down. |

- [`ui.mu_button_ex`](../../docs/core_catalog/bindings/ui.lm2#L145)

  **Форма вызова [`mu_button_ex`](../../docs/core_catalog/bindings/ui.lm2#L145):**

  ```lm2
  ui.microui\mu_button_ex(input_ctx input_label input_icon input_opt)
  ```

  **Реализация C:** [microui.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-732)

  Источник: [microui.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-279) · [LMX adapter: ui.lm2:135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-135) · [microui.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-279) · [LMX adapter: ui.lm2:135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-135)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_bb254a3d1f6ce65d).

  <a id="reading-method-capi_bb254a3d1f6ce65d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_checkbox`](../../docs/core_catalog/bindings/ui.lm2#L191)

  **Форма вызова [`mu_checkbox`](../../docs/core_catalog/bindings/ui.lm2#L191):**

  ```lm2
  ui.microui\mu_checkbox(input_ctx input_label input_state)
  ```

  **Реализация C:** [microui.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-750)

  Источник: [microui.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-280) · [LMX adapter: ui.lm2:182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-182) · [microui.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-280) · [LMX adapter: ui.lm2:182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-182)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_45100e8e7c3ae024).

  <a id="reading-method-capi_45100e8e7c3ae024"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_button_color`](../../docs/core_catalog/bindings/ui.lm2#L6145)

  **Фрагмент исходного примера:**

  ```c
          updated = it;
      }

      /* ================= NODE CONTENT =====================*/
      nk_layout_row_dynamic(ctx, 25, 1);
      nk_button_color(ctx, it->color);
      it->color.r = (nk_byte)nk_propertyi(ctx, "#R:", 0, it->color.r, 255, 1,1);
      it->color.g = (nk_byte)nk_propertyi(ctx, "#G:", 0, it->color.g, 255, 1,1);
      it->color.b = (nk_byte)nk_propertyi(ctx, "#B:", 0, it->color.b, 255, 1,1);
      it->color.a = (nk_byte)nk_propertyi(ctx, "#A:", 0, it->color.a, 255, 1,1);
      /* ====================================================*/
      nk_group_end(ctx);
  }
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_button_color`](../../docs/core_catalog/bindings/ui.lm2#L6145):**

  ```lm2
  ui.nuklear\nk_button_color(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:25420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25420) · [LMX adapter: ui.lm2:6137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6137)

  Источник: [nuklear.h:3407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3407) · [LMX adapter: ui.lm2:6137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6137) · [node_editor.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-207)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b2aadb8d339da16d).

  <a id="reading-method-capi_b2aadb8d339da16d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_button_pop_behavior`](../../docs/core_catalog/bindings/ui.lm2#L7899)

  **Форма вызова [`nk_button_pop_behavior`](../../docs/core_catalog/bindings/ui.lm2#L7899):**

  ```lm2
  ui.nuklear\nk_button_pop_behavior(input_arg1)
  ```

  <a id="worked-capi_d2e8a8b76dcd5aee"></a>
  **Пример на LMX · `nk_button_pop_behavior`**

  Сохраним ответ `nk_button_pop_behavior` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :ui.nuklear\nk_bool ui.nuklear\nk_button_pop_behavior(inputStructNkContext1)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [nuklear.h:25359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25359) · [LMX adapter: ui.lm2:7893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7893)

  Источник: [nuklear.h:3424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3424) · [LMX adapter: ui.lm2:7893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7893) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:7893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7893)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d2e8a8b76dcd5aee).

  <a id="reading-method-capi_d2e8a8b76dcd5aee"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_button_push_behavior`](../../docs/core_catalog/bindings/ui.lm2#L4463)

  **Форма вызова [`nk_button_push_behavior`](../../docs/core_catalog/bindings/ui.lm2#L4463):**

  ```lm2
  ui.nuklear\nk_button_push_behavior(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:25339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25339) · [LMX adapter: ui.lm2:4455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4455)

  Источник: [nuklear.h:3423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3423) · [LMX adapter: ui.lm2:4455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4455) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:4455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4455)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_29170fb70026f651).

  <a id="reading-method-capi_29170fb70026f651"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_button_set_behavior`](../../docs/core_catalog/bindings/ui.lm2#L4474)

  **Фрагмент исходного примера:**

  ```c
  {
      /* Buttons Widgets */
      nk_layout_row_static(ctx, 30, 100, 3);
      if (nk_button_label(ctx, "Button"))
          fprintf(stdout, "Button pressed!\n");
      nk_button_set_behavior(ctx, NK_BUTTON_REPEATER);
      if (nk_button_label(ctx, "Repeater"))
          fprintf(stdout, "Repeater is being pressed!\n");
      nk_button_set_behavior(ctx, NK_BUTTON_DEFAULT);
      nk_button_color(ctx, nk_rgb(0,0,255));

      nk_layout_row_static(ctx, 25, 25, 8);
      nk_button_symbol(ctx, NK_SYMBOL_CIRCLE_SOLID);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_button_set_behavior`](../../docs/core_catalog/bindings/ui.lm2#L4474):**

  ```lm2
  ui.nuklear\nk_button_set_behavior(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:25332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-25332) · [LMX adapter: ui.lm2:4467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4467)

  Источник: [nuklear.h:3422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3422) · [LMX adapter: ui.lm2:4467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4467) · [overview.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-222)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_42dd631e3aa3ca11).

  <a id="reading-method-capi_42dd631e3aa3ca11"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_input_button`](../../docs/core_catalog/bindings/ui.lm2#L4491)

  Отражает состояние определенной кнопки мыши в nuklear.

  **Форма вызова [`nk_input_button`](../../docs/core_catalog/bindings/ui.lm2#L4491):**

  ```lm2
  ui.nuklear\nk_input_button(input_arg1 input_arg2 input_x input_y input_down)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_input_button(struct nk_context *ctx, enum nk_buttons btn, int x, int y, nk_bool down);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:18352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18352) · [LMX adapter: ui.lm2:4479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4479)

  Источник: [nuklear.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-876) · [LMX adapter: ui.lm2:4479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4479) · [nuklear.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-890) · [LMX adapter: ui.lm2:4479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4479)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b4630e8e1da6baa5).

  <a id="reading-method-capi_b4630e8e1da6baa5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Числовые значения

Элемент задаёт диапазон и шаг изменения редактируемого значения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст числового элемента или выбора цвета. |
| `value`, `val` (`value`), `val`, `cur` | В *_slider, knob, property_* и progress указатель содержит текущее значение и принимает новое. Slide/propertyf/i/d/prog принимает значение напрямую и возвращает изменённое. |
| `step`, `low`, `high`, `min` (`min_value`), `max` (`max_value`), `step` (`value_step`), `min`, `max` | Границы допустимого диапазона и шаг изменения в единицах самого значения. |
| `fmt`, `opt`, `arg3` (`fmt`), `name` | Name — подпись property; fmt в Microui — формат числа, opt — параметры. Fmt у выбора цвета — NK_RGB или NK_RGBA. |
| `zero_direction`, `dead_zone_degrees`, `inc_per_pixel` | Inc_per_pixel — изменение значения на пиксель движения. Zero_direction задаёт направление нуля knob, dead_zone_degrees — размер неактивного сектора в градусах. |
| `arg2` (`color`) | Color_picker принимает цвет значением и возвращает выбранный; color_pick читает и обновляет цвет через указатель. Компоненты nk_colorf нормированы от 0 до 1. |
| `modifyable`, `modifyable` (`is_modifyable`) | Разрешает пользователю менять значение индикатора progress. |

- [`ui.mu_number_ex`](../../docs/core_catalog/bindings/ui.lm2#L576)

  **Форма вызова [`mu_number_ex`](../../docs/core_catalog/bindings/ui.lm2#L576):**

  ```lm2
  ui.microui\mu_number_ex(input_ctx input_value input_step input_fmt input_opt)
  ```

  <a id="worked-capi_583ebf2abbe13ba1"></a>
  **Пример на LMX · `mu_number_ex`**

  Покажем числовое поле с шагом 0,5. Перерисовывать зависимый график нужно только при изменении значения.

  ```lm2
  step :ui.microui\mu_Real 0.5
  int:
      flags := ui.microui\mu_number_ex(ctx amount step format options), redraw := flags = 4
  ```

  При изменении числа перетаскиванием функция устанавливает флаг `MU_RES_CHANGE` со значением 4. Тогда `redraw` равно 1.

  **Реализация C:** [microui.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-894)

  Источник: [microui.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-284) · [LMX adapter: ui.lm2:563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-563) · [microui.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-284) · [LMX adapter: ui.lm2:563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-563)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_583ebf2abbe13ba1).

  <a id="reading-method-capi_583ebf2abbe13ba1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_slider_ex`](../../docs/core_catalog/bindings/ui.lm2#L596)

  **Форма вызова [`mu_slider_ex`](../../docs/core_catalog/bindings/ui.lm2#L596):**

  ```lm2
  ui.microui\mu_slider_ex(input_ctx input_value input_low input_high input_step input_fmt input_opt)
  ```

  **Реализация C:** [microui.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-852)

  Источник: [microui.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-283) · [LMX adapter: ui.lm2:581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-581) · [microui.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-283) · [LMX adapter: ui.lm2:581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-581)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_f31ff2ffb4c9cfce).

  <a id="reading-method-capi_f31ff2ffb4c9cfce"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_color_pick`](../../docs/core_catalog/bindings/ui.lm2#L6061)

  **Форма вызова [`nk_color_pick`](../../docs/core_catalog/bindings/ui.lm2#L6061):**

  ```lm2
  ui.nuklear\nk_color_pick(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:30284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30284) · [LMX adapter: ui.lm2:6051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6051)

  Источник: [nuklear.h:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3505) · [LMX adapter: ui.lm2:6051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6051) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:6051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6051)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_72a025a7ef8ba719).

  <a id="reading-method-capi_72a025a7ef8ba719"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_color_picker`](../../docs/core_catalog/bindings/ui.lm2#L6206)

  **Фрагмент исходного примера:**

  ```c
  if (nk_combo_begin_color(ctx, nk_rgb_cf(combo_color2), nk_vec2(200,400))) {
      enum color_mode {COL_RGB, COL_HSV};
      static int col_mode = COL_RGB;
      #ifndef DEMO_DO_NOT_USE_COLOR_PICKER
      nk_layout_row_dynamic(ctx, 120, 1);
      combo_color2 = nk_color_picker(ctx, combo_color2, NK_RGBA);
      #endif

      nk_layout_row_dynamic(ctx, 25, 2);
      col_mode = nk_option_label(ctx, "RGB", col_mode == COL_RGB) ? COL_RGB : col_mode;
      col_mode = nk_option_label(ctx, "HSV", col_mode == COL_HSV) ? COL_HSV : col_mode;

      nk_layout_row_dynamic(ctx, 25, 1);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_color_picker`](../../docs/core_catalog/bindings/ui.lm2#L6206):**

  ```lm2
  ui.nuklear\nk_color_picker(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:30312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30312) · [LMX adapter: ui.lm2:6196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6196)

  Источник: [nuklear.h:3504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3504) · [LMX adapter: ui.lm2:6196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6196) · [overview.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-452)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_bf1da5449abed81a).

  <a id="reading-method-capi_bf1da5449abed81a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_knob_float`](../../docs/core_catalog/bindings/ui.lm2#L5272)

  **Фрагмент исходного примера:**

  ```c

  nk_layout_row(ctx, NK_STATIC, 40, 2, ratio);
  nk_labelf(ctx, NK_TEXT_LEFT, "Knob int: %d", int_knob);
  nk_knob_int(ctx, 0, &int_knob, 10, 1, NK_DOWN, 60.0f);
  nk_labelf(ctx, NK_TEXT_LEFT, "Knob float: %.2f", float_knob);
  nk_knob_float(ctx, 0, &float_knob, 5.0, 0.5f, NK_DOWN, 60.0f);

  nk_layout_row(ctx, NK_STATIC, 25, 2, ratio);
  nk_label(ctx, "Property float:", NK_TEXT_LEFT);
  nk_property_float(ctx, "Float:", 0, &property_float, 64.0f, 0.1f, 0.2f);
  nk_label(ctx, "Property int:", NK_TEXT_LEFT);
  nk_property_int(ctx, "Int:", 0, &property_int, 100, 1, 1);
  nk_label(ctx, "Property neg:", NK_TEXT_LEFT);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_knob_float`](../../docs/core_catalog/bindings/ui.lm2#L5272):**

  ```lm2
  ui.nuklear\nk_knob_float(input_arg1 input_min input_val input_max input_step input_zero_direction input_dead_zone_degrees)
  ```

  **Реализация в заголовке:** [nuklear.h:26852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26852) · [LMX adapter: ui.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5255)

  Источник: [nuklear.h:3488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3488) · [LMX adapter: ui.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5255) · [overview.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-308)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d1a5123aba165859).

  <a id="reading-method-capi_d1a5123aba165859"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_knob_int`](../../docs/core_catalog/bindings/ui.lm2#L5353)

  **Фрагмент исходного примера:**

  ```c
  nk_labelf(ctx, NK_TEXT_LEFT, "Progressbar: %u" , (int)prog_value);
  nk_progress(ctx, &prog_value, 100, NK_MODIFIABLE);

  nk_layout_row(ctx, NK_STATIC, 40, 2, ratio);
  nk_labelf(ctx, NK_TEXT_LEFT, "Knob int: %d", int_knob);
  nk_knob_int(ctx, 0, &int_knob, 10, 1, NK_DOWN, 60.0f);
  nk_labelf(ctx, NK_TEXT_LEFT, "Knob float: %.2f", float_knob);
  nk_knob_float(ctx, 0, &float_knob, 5.0, 0.5f, NK_DOWN, 60.0f);

  nk_layout_row(ctx, NK_STATIC, 25, 2, ratio);
  nk_label(ctx, "Property float:", NK_TEXT_LEFT);
  nk_property_float(ctx, "Float:", 0, &property_float, 64.0f, 0.1f, 0.2f);
  nk_label(ctx, "Property int:", NK_TEXT_LEFT);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_knob_int`](../../docs/core_catalog/bindings/ui.lm2#L5353):**

  ```lm2
  ui.nuklear\nk_knob_int(input_arg1 input_min input_val input_max input_step input_zero_direction input_dead_zone_degrees)
  ```

  **Реализация в заголовке:** [nuklear.h:26888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26888) · [LMX adapter: ui.lm2:5336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5336)

  Источник: [nuklear.h:3489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3489) · [LMX adapter: ui.lm2:5336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5336) · [overview.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-306)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3a1adb3d0c8396ac).

  <a id="reading-method-capi_3a1adb3d0c8396ac"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_prog`](../../docs/core_catalog/bindings/ui.lm2#L5559)

  **Форма вызова [`nk_prog`](../../docs/core_catalog/bindings/ui.lm2#L5559):**

  ```lm2
  ui.nuklear\nk_prog(input_arg1 input_cur input_max input_modifyable)
  ```

  **Реализация в заголовке:** [nuklear.h:27050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27050) · [LMX adapter: ui.lm2:5548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5548)

  Источник: [nuklear.h:3497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3497) · [LMX adapter: ui.lm2:5548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5548) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5548)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ba299f9dd1b55b4a).

  <a id="reading-method-capi_ba299f9dd1b55b4a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_progress`](../../docs/core_catalog/bindings/ui.lm2#L5959)

  **Фрагмент исходного примера:**

  ```c
      nk_layout_row_dynamic(ctx, 25, 1);
      if (nk_menu_item_label(ctx, "Hide", NK_TEXT_LEFT))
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
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_progress`](../../docs/core_catalog/bindings/ui.lm2#L5959):**

  ```lm2
  ui.nuklear\nk_progress(input_arg1 input_cur input_max input_modifyable)
  ```

  **Реализация в заголовке:** [nuklear.h:27019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-27019) · [LMX adapter: ui.lm2:5947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5947)

  Источник: [nuklear.h:3496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3496) · [LMX adapter: ui.lm2:5947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5947) · [overview.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-56)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a3f157ba6e1ee000).

  <a id="reading-method-capi_a3f157ba6e1ee000"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_property_double`](../../docs/core_catalog/bindings/ui.lm2#L2969)

  # # nk_property_double Свойство Double, непосредственно изменяющее переданное значение

  **Результат:** `true(1)`, если значение изменилось

  **Форма вызова [`nk_property_double`](../../docs/core_catalog/bindings/ui.lm2#L2969):**

  ```lm2
  ui.nuklear\nk_property_double(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: Чтобы создать уникальное свойство ID с использованием той же метки, обязательно вставьте `#` в начале. Это не будет показано, но гарантирует правильное поведение.

  ```c
  nk_bool nk_property_double(struct nk_context *ctx, const char *name, double min, double *val, double max, double step, double inc_per_pixel);
  ```

  parameter | Описание
  --------------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:29722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29722) · [LMX adapter: ui.lm2:2950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2950)

  Источник: [nuklear.h:3630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3630) · [LMX adapter: ui.lm2:2950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2950) · [nuklear.h:3652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3652) · [LMX adapter: ui.lm2:2950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2950)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0ba32387f8b34bce).

  <a id="reading-method-capi_0ba32387f8b34bce"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_property_float`](../../docs/core_catalog/bindings/ui.lm2#L3139)

  # # nk_property_float Свойство Float, непосредственно изменяющее переданное значение

  **Результат:** `true(1)`, если значение изменилось

  **Фрагмент исходного примера:**

  ```c
  nk_labelf(ctx, NK_TEXT_LEFT, "Knob float: %.2f", float_knob);
  nk_knob_float(ctx, 0, &float_knob, 5.0, 0.5f, NK_DOWN, 60.0f);

  nk_layout_row(ctx, NK_STATIC, 25, 2, ratio);
  nk_label(ctx, "Property float:", NK_TEXT_LEFT);
  nk_property_float(ctx, "Float:", 0, &property_float, 64.0f, 0.1f, 0.2f);
  nk_label(ctx, "Property int:", NK_TEXT_LEFT);
  nk_property_int(ctx, "Int:", 0, &property_int, 100, 1, 1);
  nk_label(ctx, "Property neg:", NK_TEXT_LEFT);
  nk_property_int(ctx, "Neg:", -10, &property_neg, 10, 1, 1);

  nk_layout_row_dynamic(ctx, 25, 1);
  nk_label(ctx, "Range:", NK_TEXT_LEFT);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_property_float`](../../docs/core_catalog/bindings/ui.lm2#L3139):**

  ```lm2
  ui.nuklear\nk_property_float(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: Чтобы создать уникальное свойство ID с использованием той же метки, обязательно вставьте `#` в начале. Оно не будет отображаться, но гарантирует правильное поведение.

  ```c
  nk_bool nk_property_float(struct nk_context *ctx, const char *name, float min, float *val, float max, float step, float inc_per_pixel);
  ```

  parameter | Описание
  --------------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:29705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29705) · [LMX adapter: ui.lm2:3121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3121)

  Источник: [nuklear.h:3606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3606) · [LMX adapter: ui.lm2:3121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3121) · [nuklear.h:3628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3628) · [LMX adapter: ui.lm2:3121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3121)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_388c0dbb79f3c57b).

  <a id="reading-method-capi_388c0dbb79f3c57b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_property_int`](../../docs/core_catalog/bindings/ui.lm2#L3603)

  Свойства Свойства — это основные виджеты изменения значений в Nuklear. Изменить значение можно путем перетаскивания, добавления/удаления дополнительных шагов при нажатии кнопки или путем непосредственного ввода числа.

  **Результат:** `true(1)`, если значение изменилось

  **Фрагмент исходного примера:**

  ```c

  nk_layout_row(ctx, NK_STATIC, 25, 2, ratio);
  nk_label(ctx, "Property float:", NK_TEXT_LEFT);
  nk_property_float(ctx, "Float:", 0, &property_float, 64.0f, 0.1f, 0.2f);
  nk_label(ctx, "Property int:", NK_TEXT_LEFT);
  nk_property_int(ctx, "Int:", 0, &property_int, 100, 1, 1);
  nk_label(ctx, "Property neg:", NK_TEXT_LEFT);
  nk_property_int(ctx, "Neg:", -10, &property_neg, 10, 1, 1);

  nk_layout_row_dynamic(ctx, 25, 1);
  nk_label(ctx, "Range:", NK_TEXT_LEFT);
  nk_layout_row_dynamic(ctx, 25, 3);
  nk_property_float(ctx, "#min:", 0, &range_float_min, range_float_max, 1.0f, 0.2f);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_property_int`](../../docs/core_catalog/bindings/ui.lm2#L3603):**

  ```lm2
  ui.nuklear\nk_property_int(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  # Использование Каждому свойству требуется уникальное имя для идентификации, которое также используется для отображения метки. Если вы хотите использовать одно и то же имя несколько раз, обязательно добавьте '#' перед своим именем. '#' не будет отображаться, но создаст уникальный ID. Каждое свойство также принимает минимальное и максимальное значение. Если вы хотите использовать полный диапазон номеров type, просто используйте предоставленные ограничения type из `limits.h`. Например `INT_MIN` и `INT_MAX` для `nk_property_int` и `nk_propertyi`. Кроме того, каждое свойство принимает значение приращения, которое будет добавлено или вычтено при нажатии кнопки увеличения или уменьшения. Наконец, есть значение приращения на перетаскиваемый пиксель, которое добавляется или вычитается из значения.

  ```c
  int value = 0;
  struct nk_context ctx;
  nk_init_xxx(&ctx, ...);
  while (1) {
  // Input
  Event evt;
  nk_input_begin(&ctx);
  while (GetEvent(&evt)) {
  if (evt.type == MOUSE_MOVE)
  nk_input_motion(&ctx, evt.motion.x, evt.motion.y);
  else if (evt.type == [...]) {
  nk_input_xxx(...);
  }
  }
  nk_input_end(&ctx);
  //
  // Window
  if (nk_begin_xxx(...) {
  // Property
  nk_layout_row_dynamic(...);
  nk_property_int(ctx, "ID", INT_MIN, &value, INT_MAX, 1, 1);
  }
  nk_end(ctx);
  //
  // Draw
  const struct nk_command *cmd = 0;
  nk_foreach(cmd, &ctx) {
  switch (cmd->type) {
  case NK_COMMAND_LINE:
  your_draw_line_function(...)
  break;
  case NK_COMMAND_RECT
  your_draw_rect_function(...)
  break;
  case ...:
  // [...]
  }
  nk_clear(&ctx);
  }
  nk_free(&ctx);
  ```

  # Справочная function | Описание
  --------------------|------------------------------------------- nk_property_int | integer свойство, непосредственно изменяющее переданное значение nk_property_float | Свойство Float, непосредственно изменяющее переданное значение nk_property_double | Двойное свойство, напрямую изменяющее переданное значение nk_propertyi | integer свойство, возвращающее измененное значение int nk_propertyf | Свойство Float, возвращающее измененное значение float nk_propertyd | Двойное свойство, возвращающее измененное значение double.

  # # nk_property_int integer свойство, напрямую изменяющее переданное значение

  предупреждение: Чтобы создать уникальное свойство ID с использованием той же метки, обязательно вставьте `#` в начале. Это не будет показано, но гарантирует правильное поведение.

  ```c
  nk_bool nk_property_int(struct nk_context *ctx, const char *name, int min, int *val, int max, int step, float inc_per_pixel);
  ```

  parameter | Описание
  --------------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:29688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29688) · [LMX adapter: ui.lm2:3583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3583)

  Источник: [nuklear.h:3511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3511) · [LMX adapter: ui.lm2:3583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3583) · [nuklear.h:3604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3604) · [LMX adapter: ui.lm2:3583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3583)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ab3d76a2782a8fc3).

  <a id="reading-method-capi_ab3d76a2782a8fc3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_propertyd`](../../docs/core_catalog/bindings/ui.lm2#L2945)

  # # nk_propertyd Свойство Float, изменяющее переданное значение и возвращающее новое значение

  **Результат:** новое измененное значение double

  **Форма вызова [`nk_propertyd`](../../docs/core_catalog/bindings/ui.lm2#L2945):**

  ```lm2
  ui.nuklear\nk_propertyd(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: Чтобы создать уникальное свойство ID с использованием той же метки, обязательно вставьте `#` в начале. Это не будет показано, но гарантирует правильное поведение.

  ```c
  float nk_propertyd(struct nk_context *ctx, const char *name, double min, double val, double max, double step, double inc_per_pixel);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:29767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29767) · [LMX adapter: ui.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2928)

  Источник: [nuklear.h:3698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3698) · [LMX adapter: ui.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2928) · [nuklear.h:3718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3718) · [LMX adapter: ui.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2928)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_55bed1b9610e37be).

  <a id="reading-method-capi_55bed1b9610e37be"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_propertyf`](../../docs/core_catalog/bindings/ui.lm2#L3116)

  # # nk_propertyf Свойство Float, изменяющее переданное значение и возвращающее новое значение

  **Результат:** новое измененное значение float

  **Фрагмент исходного примера:**

  ```c
  col_mode = nk_option_label(ctx, "RGB", col_mode == COL_RGB) ? COL_RGB : col_mode;
  col_mode = nk_option_label(ctx, "HSV", col_mode == COL_HSV) ? COL_HSV : col_mode;

  nk_layout_row_dynamic(ctx, 25, 1);
  if (col_mode == COL_RGB) {
      combo_color2.r = nk_propertyf(ctx, "#R:", 0, combo_color2.r, 1.0f, 0.01f,0.005f);
      combo_color2.g = nk_propertyf(ctx, "#G:", 0, combo_color2.g, 1.0f, 0.01f,0.005f);
      combo_color2.b = nk_propertyf(ctx, "#B:", 0, combo_color2.b, 1.0f, 0.01f,0.005f);
      combo_color2.a = nk_propertyf(ctx, "#A:", 0, combo_color2.a, 1.0f, 0.01f,0.005f);
  } else {
      float hsva[4];
      nk_colorf_hsva_fv(hsva, combo_color2);
      hsva[0] = nk_propertyf(ctx, "#H:", 0, hsva[0], 1.0f, 0.01f,0.05f);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_propertyf`](../../docs/core_catalog/bindings/ui.lm2#L3116):**

  ```lm2
  ui.nuklear\nk_propertyf(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: Чтобы создать уникальное свойство ID с использованием той же метки, обязательно вставьте `#` в начале. Оно не будет отображаться, но гарантирует правильное поведение.

  ```c
  float nk_propertyf(struct nk_context *ctx, const char *name, float min, float val, float max, float step, float inc_per_pixel);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:29753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29753) · [LMX adapter: ui.lm2:3100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3100)

  Источник: [nuklear.h:3676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3676) · [LMX adapter: ui.lm2:3100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3100) · [nuklear.h:3696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3696) · [LMX adapter: ui.lm2:3100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3100)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_659ec75029032d58).

  <a id="reading-method-capi_659ec75029032d58"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_propertyi`](../../docs/core_catalog/bindings/ui.lm2#L3229)

  # # nk_propertyi integer свойство, изменяющее переданное значение и возвращающее новое значение

  **Результат:** новое модифицированное integer значение

  **Фрагмент исходного примера:**

  ```c
      }

      /* ================= NODE CONTENT =====================*/
      nk_layout_row_dynamic(ctx, 25, 1);
      nk_button_color(ctx, it->color);
      it->color.r = (nk_byte)nk_propertyi(ctx, "#R:", 0, it->color.r, 255, 1,1);
      it->color.g = (nk_byte)nk_propertyi(ctx, "#G:", 0, it->color.g, 255, 1,1);
      it->color.b = (nk_byte)nk_propertyi(ctx, "#B:", 0, it->color.b, 255, 1,1);
      it->color.a = (nk_byte)nk_propertyi(ctx, "#A:", 0, it->color.a, 255, 1,1);
      /* ====================================================*/
      nk_group_end(ctx);
  }
  {
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_propertyi`](../../docs/core_catalog/bindings/ui.lm2#L3229):**

  ```lm2
  ui.nuklear\nk_propertyi(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: Чтобы создать уникальное свойство ID с использованием той же метки, обязательно вставьте `#` в начале. Это не будет показано, но гарантирует правильное поведение.

  ```c
  int nk_propertyi(struct nk_context *ctx, const char *name, int min, int val, int max, int step, float inc_per_pixel);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:29739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29739) · [LMX adapter: ui.lm2:3212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3212)

  Источник: [nuklear.h:3654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3654) · [LMX adapter: ui.lm2:3212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3212) · [nuklear.h:3674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3674) · [LMX adapter: ui.lm2:3212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3212)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_82aec9f2ce36c76b).

  <a id="reading-method-capi_82aec9f2ce36c76b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_slide_float`](../../docs/core_catalog/bindings/ui.lm2#L5185)

  **Форма вызова [`nk_slide_float`](../../docs/core_catalog/bindings/ui.lm2#L5185):**

  ```lm2
  ui.nuklear\nk_slide_float(input_arg1 input_min input_val input_max input_step)
  ```

  **Реализация в заголовке:** [nuklear.h:26623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26623) · [LMX adapter: ui.lm2:5174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5174)

  Источник: [nuklear.h:3478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3478) · [LMX adapter: ui.lm2:5174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5174) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5174)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5327ff951976f18c).

  <a id="reading-method-capi_5327ff951976f18c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_slide_int`](../../docs/core_catalog/bindings/ui.lm2#L5313)

  **Фрагмент исходного примера:**

  ```c
  /* slider color combobox */
  if (nk_combo_begin_color(ctx, combo_color, nk_vec2(200,200))) {
      float ratios[] = {0.15f, 0.85f};
      nk_layout_row(ctx, NK_DYNAMIC, 30, 2, ratios);
      nk_label(ctx, "R:", NK_TEXT_LEFT);
      combo_color.r = (nk_byte)nk_slide_int(ctx, 0, combo_color.r, 255, 5);
      nk_label(ctx, "G:", NK_TEXT_LEFT);
      combo_color.g = (nk_byte)nk_slide_int(ctx, 0, combo_color.g, 255, 5);
      nk_label(ctx, "B:", NK_TEXT_LEFT);
      combo_color.b = (nk_byte)nk_slide_int(ctx, 0, combo_color.b, 255, 5);
      nk_label(ctx, "A:", NK_TEXT_LEFT);
      combo_color.a = (nk_byte)nk_slide_int(ctx, 0, combo_color.a , 255, 5);
      nk_combo_end(ctx);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_slide_int`](../../docs/core_catalog/bindings/ui.lm2#L5313):**

  ```lm2
  ui.nuklear\nk_slide_int(input_arg1 input_min input_val input_max input_step)
  ```

  **Реализация в заголовке:** [nuklear.h:26628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26628) · [LMX adapter: ui.lm2:5302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5302)

  Источник: [nuklear.h:3479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3479) · [LMX adapter: ui.lm2:5302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5302) · [overview.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-437)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8e4737d20d182237).

  <a id="reading-method-capi_8e4737d20d182237"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_slider_float`](../../docs/core_catalog/bindings/ui.lm2#L5250)

  **Фрагмент исходного примера:**

  ```c
  nk_layout_row(ctx, NK_STATIC, 30, 2, ratio);
  nk_labelf(ctx, NK_TEXT_LEFT, "Slider int");
  nk_slider_int(ctx, 0, &int_slider, 10, 1);

  nk_label(ctx, "Slider float", NK_TEXT_LEFT);
  nk_slider_float(ctx, 0, &float_slider, 5.0, 0.5f);
  nk_labelf(ctx, NK_TEXT_LEFT, "Progressbar: %u" , (int)prog_value);
  nk_progress(ctx, &prog_value, 100, NK_MODIFIABLE);

  nk_layout_row(ctx, NK_STATIC, 40, 2, ratio);
  nk_labelf(ctx, NK_TEXT_LEFT, "Knob int: %d", int_knob);
  nk_knob_int(ctx, 0, &int_knob, 10, 1, NK_DOWN, 60.0f);
  nk_labelf(ctx, NK_TEXT_LEFT, "Knob float: %.2f", float_knob);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_slider_float`](../../docs/core_catalog/bindings/ui.lm2#L5250):**

  ```lm2
  ui.nuklear\nk_slider_float(input_arg1 input_min input_val input_max input_step)
  ```

  **Реализация в заголовке:** [nuklear.h:26589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26589) · [LMX adapter: ui.lm2:5237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5237)

  Источник: [nuklear.h:3480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3480) · [LMX adapter: ui.lm2:5237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5237) · [overview.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-300)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cc48ebd6850611ef).

  <a id="reading-method-capi_cc48ebd6850611ef"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_slider_int`](../../docs/core_catalog/bindings/ui.lm2#L5331)

  **Фрагмент исходного примера:**

  ```c
      if (nk_menu_item_label(ctx, "Hide", NK_TEXT_LEFT))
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
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_slider_int`](../../docs/core_catalog/bindings/ui.lm2#L5331):**

  ```lm2
  ui.nuklear\nk_slider_int(input_arg1 input_min input_val input_max input_step)
  ```

  **Реализация в заголовке:** [nuklear.h:26635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-26635) · [LMX adapter: ui.lm2:5318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5318)

  Источник: [nuklear.h:3481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3481) · [LMX adapter: ui.lm2:5318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5318) · [overview.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-57)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f0dc553455fd9bfe).

  <a id="reading-method-capi_f0dc553455fd9bfe"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Состояние и размеры элемента

Запросы читают область и взаимодействие с элементом; настройки управляют его доступностью.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg2` (`ctx`), `arg1` (`ctx`) | Контекст текущего элемента; disable_begin/end временно запрещает взаимодействие с вложенными элементами. |
| `id`, `rect`, `opt` | Mu_update_control получает ID, прямоугольник и параметры элемента для обновления взаимодействия с ним. |
| `arg1` (`bounds`) | Nk_widget записывает выделенный элементу прямоугольник в выходной bounds. |
| `arg2` (`btn`), `down` | Выбранная кнопка мыши и проверяемое состояние нажатия. |

- [`ui.mu_update_control`](../../docs/core_catalog/bindings/ui.lm2#L385)

  **Форма вызова [`mu_update_control`](../../docs/core_catalog/bindings/ui.lm2#L385):**

  ```lm2
  ui.microui\mu_update_control(input_ctx input_id input_rect input_opt)
  ```

  **Реализация C:** [microui.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-679)

  Источник: [microui.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-266) · [LMX adapter: ui.lm2:375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-375) · [microui.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-266) · [LMX adapter: ui.lm2:375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-375)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_d89900f84e1126cc).

  <a id="reading-method-capi_d89900f84e1126cc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_widget`](../../docs/core_catalog/bindings/ui.lm2#L7071)

  **Фрагмент исходного примера:**

  ```c
      /* allocate the complete window space for drawing */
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
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_widget`](../../docs/core_catalog/bindings/ui.lm2#L7071):**

  ```lm2
  ui.nuklear\nk_widget(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:23846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23846) · [LMX adapter: ui.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7063)

  Источник: [nuklear.h:3325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3325) · [LMX adapter: ui.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7063) · [canvas.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7137042199abccbc).

  <a id="reading-method-capi_7137042199abccbc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_widget_disable_begin`](../../docs/core_catalog/bindings/ui.lm2#L8169)

  **Фрагмент исходного примера:**

  ```c
      nk_checkbox_label(ctx, "Disable widgets", &disable_widgets);
      nk_tree_pop(ctx);
  }

  if (disable_widgets)
          nk_widget_disable_begin(ctx);

  if (nk_tree_push(ctx, NK_TREE_TAB, "Widgets", NK_MINIMIZED))
  {
      enum options {A,B,C};
      static nk_bool checkbox_left_text_left;
      static nk_bool checkbox_centered_text_right;
      static nk_bool checkbox_right_text_right;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_widget_disable_begin`](../../docs/core_catalog/bindings/ui.lm2#L8169):**

  ```lm2
  ui.nuklear\nk_widget_disable_begin(input_ctx)
  ```

  **Реализация в заголовке:** [nuklear.h:23927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23927) · [LMX adapter: ui.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8150)

  Источник: [nuklear.h:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3336) · [LMX adapter: ui.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8150) · [overview.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-165)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7e593afa9f63654c).

  <a id="reading-method-capi_7e593afa9f63654c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_widget_disable_end`](../../docs/core_catalog/bindings/ui.lm2#L8174)

  **Фрагмент исходного примера:**

  ```c
      nk_link_label(ctx, "Centered link", NK_TEXT_CENTERED);
      nk_link_label(ctx, "Right aligned link", NK_TEXT_RIGHT);

      nk_widget_disable_begin(ctx);
      nk_link_label(ctx, "Disabled link", NK_TEXT_LEFT);
      nk_widget_disable_end(ctx);
      nk_tree_pop(ctx);
  }

  if (nk_tree_push(ctx, NK_TREE_NODE, "Button", NK_MINIMIZED))
  {
      /* Buttons Widgets */
      nk_layout_row_static(ctx, 30, 100, 3);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_widget_disable_end`](../../docs/core_catalog/bindings/ui.lm2#L8174):**

  ```lm2
  ui.nuklear\nk_widget_disable_end(input_ctx)
  ```

  **Реализация в заголовке:** [nuklear.h:23991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23991) · [LMX adapter: ui.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8150)

  Источник: [nuklear.h:3337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3337) · [LMX adapter: ui.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8150) · [overview.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-212)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1e227fafbaafc8ad).

  <a id="reading-method-capi_1e227fafbaafc8ad"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_widget_has_mouse_click_down`](../../docs/core_catalog/bindings/ui.lm2#L1662)

  **Форма вызова [`nk_widget_has_mouse_click_down`](../../docs/core_catalog/bindings/ui.lm2#L1662):**

  ```lm2
  ui.nuklear\nk_widget_has_mouse_click_down(input_arg1 input_arg2 input_down)
  ```

  **Реализация в заголовке:** [nuklear.h:23823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23823) · [LMX adapter: ui.lm2:1652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1652)

  Источник: [nuklear.h:3334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3334) · [LMX adapter: ui.lm2:1652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1652) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:1652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1652)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6257222150e73413).

  <a id="reading-method-capi_6257222150e73413"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_widget_height`](../../docs/core_catalog/bindings/ui.lm2#L7590)

  **Форма вызова [`nk_widget_height`](../../docs/core_catalog/bindings/ui.lm2#L7590):**

  ```lm2
  ui.nuklear\nk_widget_height(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:23765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23765) · [LMX adapter: ui.lm2:7584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7584)

  Источник: [nuklear.h:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3331) · [LMX adapter: ui.lm2:7584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7584) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:7584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7584)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e1a3889ec7cf8385).

  <a id="reading-method-capi_e1a3889ec7cf8385"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_widget_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L7606)

  **Форма вызова [`nk_widget_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L7606):**

  ```lm2
  ui.nuklear\nk_widget_is_hovered(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:23777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23777) · [LMX adapter: ui.lm2:7600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7600)

  Источник: [nuklear.h:3332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3332) · [LMX adapter: ui.lm2:7600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7600) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:7600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7600)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7ea49e098da3ca97).

  <a id="reading-method-capi_7ea49e098da3ca97"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_widget_is_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L1647)

  **Форма вызова [`nk_widget_is_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L1647):**

  ```lm2
  ui.nuklear\nk_widget_is_mouse_clicked(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:23800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23800) · [LMX adapter: ui.lm2:1639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1639)

  Источник: [nuklear.h:3333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3333) · [LMX adapter: ui.lm2:1639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1639) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:1639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1639)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_10b6a923c4fc0907).

  <a id="reading-method-capi_10b6a923c4fc0907"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_widget_width`](../../docs/core_catalog/bindings/ui.lm2#L7596)

  **Форма вызова [`nk_widget_width`](../../docs/core_catalog/bindings/ui.lm2#L7596):**

  ```lm2
  ui.nuklear\nk_widget_width(input_arg1)
  ```

  <a id="worked-capi_a690eca7f174f7ec"></a>
  **Пример на LMX · `nk_widget_width`**

  Измерим отклонение результата `nk_widget_width` от опорного значения `reference`.

  ```lm2
  float:
      observed := ui.nuklear\nk_widget_width(inputStructNkContext1)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [nuklear.h:23753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23753) · [LMX adapter: ui.lm2:7584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7584)

  Источник: [nuklear.h:3330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3330) · [LMX adapter: ui.lm2:7584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7584) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:7584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7584)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a690eca7f174f7ec).

  <a id="reading-method-capi_a690eca7f174f7ec"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Графики и числовые индикаторы

График принимает последовательность значений, а индикатор отображает текущее значение.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст графика или текстового индикатора значения. |
| `arg2` (`type`), `count`, `min_value`, `max_value`, `num` (`count`), `min` (`min_value`), `max` (`max_value`) | Вид графика, число точек и границы шкалы. |
| `arg3` (`color`), `active` (`highlight`), `arg3` (`c`) | Цвет линии/столбцов и цвет активной точки; у value_color — выводимый цвет. |
| `arg2` (`value`), `arg3` (`slot`), `values`, `offset`, `arg3` (`value`) | Push добавляет одну точку value в slot; plot читает массив values. Offset задаёт начальную позицию циклического чтения массива. |
| `userdata`, `value_getter` | Plot_function вызывает value_getter с userdata и индексом точки вместо чтения готового массива. |
| `prefix`, `prefix` (`p`) | Текст перед выводимым значением. |

- [`ui.nk_chart_add_slot`](../../docs/core_catalog/bindings/ui.lm2#L4419)

  **Фрагмент исходного примера:**

  ```c
  }

  /* mixed chart */
  nk_layout_row_dynamic(ctx, 100, 1);
  if (nk_chart_begin(ctx, NK_CHART_COLUMN, 32, 0.0f, 1.0f)) {
      nk_chart_add_slot(ctx, NK_CHART_LINES, 32, -1.0f, 1.0f);
      nk_chart_add_slot(ctx, NK_CHART_LINES, 32, -1.0f, 1.0f);
      for (id = 0, i = 0; i < 32; ++i) {
          nk_chart_push_slot(ctx, (float)fabs(sin(id)), 0);
          nk_chart_push_slot(ctx, (float)cos(id), 1);
          nk_chart_push_slot(ctx, (float)sin(id), 2);
          id += step;
      }
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_chart_add_slot`](../../docs/core_catalog/bindings/ui.lm2#L4419):**

  ```lm2
  ui.nuklear\nk_chart_add_slot(input_ctx input_arg2 input_count input_min_value input_max_value)
  ```

  **Реализация в заголовке:** [nuklear.h:29893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29893) · [LMX adapter: ui.lm2:4408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4408)

  Источник: [nuklear.h:3768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3768) · [LMX adapter: ui.lm2:4408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4408) · [overview.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-769)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_27bd45722d95311d).

  <a id="reading-method-capi_27bd45722d95311d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_chart_add_slot_colored`](../../docs/core_catalog/bindings/ui.lm2#L4438)

  **Фрагмент исходного примера:**

  ```c
  nk_chart_end(ctx);

  /* mixed colored chart */
  nk_layout_row_dynamic(ctx, 100, 1);
  if (nk_chart_begin_colored(ctx, NK_CHART_LINES, nk_rgb(255,0,0), nk_rgb(150,0,0), 32, 0.0f, 1.0f)) {
      nk_chart_add_slot_colored(ctx, NK_CHART_LINES, nk_rgb(0,0,255), nk_rgb(0,0,150),32, -1.0f, 1.0f);
      nk_chart_add_slot_colored(ctx, NK_CHART_LINES, nk_rgb(0,255,0), nk_rgb(0,150,0), 32, -1.0f, 1.0f);
      for (id = 0, i = 0; i < 32; ++i) {
          nk_chart_push_slot(ctx, (float)fabs(sin(id)), 0);
          nk_chart_push_slot(ctx, (float)cos(id), 1);
          nk_chart_push_slot(ctx, (float)sin(id), 2);
          id += step;
      }
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_chart_add_slot_colored`](../../docs/core_catalog/bindings/ui.lm2#L4438):**

  ```lm2
  ui.nuklear\nk_chart_add_slot_colored(input_ctx input_arg2 input_arg3 input_active input_count input_min_value input_max_value)
  ```

  **Реализация в заголовке:** [nuklear.h:29865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29865) · [LMX adapter: ui.lm2:4424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4424)

  Источник: [nuklear.h:3769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3769) · [LMX adapter: ui.lm2:4424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4424) · [overview.c:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-783)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9b3316e9131ee8ee).

  <a id="reading-method-capi_9b3316e9131ee8ee"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_chart_begin`](../../docs/core_catalog/bindings/ui.lm2#L4526)

  **Фрагмент исходного примера:**

  ```c
      if (nk_tree_state_push(ctx, NK_TREE_TAB, "CHART", &state)) {
          size_t i = 0;
          const float values[]={26.0f,13.0f,30.0f,15.0f,25.0f,10.0f,20.0f,40.0f,12.0f,8.0f,22.0f,28.0f};
          menu_state = MENU_CHART;
          nk_layout_row_dynamic(ctx, 150, 1);
          nk_chart_begin(ctx, NK_CHART_COLUMN, NK_LEN(values), 0, 50);
          for (i = 0; i < NK_LEN(values); ++i)
              nk_chart_push(ctx, values[i]);
          nk_chart_end(ctx);
          nk_tree_pop(ctx);
      } else menu_state = (menu_state == MENU_CHART) ? MENU_NONE: menu_state;
      nk_menu_end(ctx);
  }
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_chart_begin`](../../docs/core_catalog/bindings/ui.lm2#L4526):**

  ```lm2
  ui.nuklear\nk_chart_begin(input_arg1 input_arg2 input_num input_min input_max)
  ```

  **Реализация в заголовке:** [nuklear.h:29858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29858) · [LMX adapter: ui.lm2:4513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4513)

  Источник: [nuklear.h:3766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3766) · [LMX adapter: ui.lm2:4513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4513) · [overview.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-105)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_865053a488ca5a0b).

  <a id="reading-method-capi_865053a488ca5a0b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_chart_begin_colored`](../../docs/core_catalog/bindings/ui.lm2#L4566)

  **Фрагмент исходного примера:**

  ```c
  }
  nk_chart_end(ctx);

  /* mixed colored chart */
  nk_layout_row_dynamic(ctx, 100, 1);
  if (nk_chart_begin_colored(ctx, NK_CHART_LINES, nk_rgb(255,0,0), nk_rgb(150,0,0), 32, 0.0f, 1.0f)) {
      nk_chart_add_slot_colored(ctx, NK_CHART_LINES, nk_rgb(0,0,255), nk_rgb(0,0,150),32, -1.0f, 1.0f);
      nk_chart_add_slot_colored(ctx, NK_CHART_LINES, nk_rgb(0,255,0), nk_rgb(0,150,0), 32, -1.0f, 1.0f);
      for (id = 0, i = 0; i < 32; ++i) {
          nk_chart_push_slot(ctx, (float)fabs(sin(id)), 0);
          nk_chart_push_slot(ctx, (float)cos(id), 1);
          nk_chart_push_slot(ctx, (float)sin(id), 2);
          id += step;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_chart_begin_colored`](../../docs/core_catalog/bindings/ui.lm2#L4566):**

  ```lm2
  ui.nuklear\nk_chart_begin_colored(input_arg1 input_arg2 input_arg3 input_active input_num input_min input_max)
  ```

  **Реализация в заголовке:** [nuklear.h:29791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-29791) · [LMX adapter: ui.lm2:4550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4550)

  Источник: [nuklear.h:3767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3767) · [LMX adapter: ui.lm2:4550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4550) · [overview.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-782)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_bed8b4f8030e3121).

  <a id="reading-method-capi_bed8b4f8030e3121"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_chart_end`](../../docs/core_catalog/bindings/ui.lm2#L7956)

  **Фрагмент исходного примера:**

  ```c
          menu_state = MENU_CHART;
          nk_layout_row_dynamic(ctx, 150, 1);
          nk_chart_begin(ctx, NK_CHART_COLUMN, NK_LEN(values), 0, 50);
          for (i = 0; i < NK_LEN(values); ++i)
              nk_chart_push(ctx, values[i]);
          nk_chart_end(ctx);
          nk_tree_pop(ctx);
      } else menu_state = (menu_state == MENU_CHART) ? MENU_NONE: menu_state;
      nk_menu_end(ctx);
  }
  /* menu widgets */
  nk_layout_row_push(ctx, 70);
  nk_progress(ctx, &mprog, 100, NK_MODIFIABLE);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_chart_end`](../../docs/core_catalog/bindings/ui.lm2#L7956):**

  ```lm2
  ui.nuklear\nk_chart_end(input_arg1)
  ```

  <a id="worked-capi_4b2713901acb3abe"></a>
  **Пример на LMX · `nk_chart_end`**

  Посчитаем вызовы `nk_chart_end` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui.nuklear\nk_chart_end(inputStructNkContext1)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [nuklear.h:30051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30051) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3772) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [overview.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-108)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4b2713901acb3abe).

  <a id="reading-method-capi_4b2713901acb3abe"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_chart_push`](../../docs/core_catalog/bindings/ui.lm2#L5076)

  **Фрагмент исходного примера:**

  ```c
          const float values[]={26.0f,13.0f,30.0f,15.0f,25.0f,10.0f,20.0f,40.0f,12.0f,8.0f,22.0f,28.0f};
          menu_state = MENU_CHART;
          nk_layout_row_dynamic(ctx, 150, 1);
          nk_chart_begin(ctx, NK_CHART_COLUMN, NK_LEN(values), 0, 50);
          for (i = 0; i < NK_LEN(values); ++i)
              nk_chart_push(ctx, values[i]);
          nk_chart_end(ctx);
          nk_tree_pop(ctx);
      } else menu_state = (menu_state == MENU_CHART) ? MENU_NONE: menu_state;
      nk_menu_end(ctx);
  }
  /* menu widgets */
  nk_layout_row_push(ctx, 70);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_chart_push`](../../docs/core_catalog/bindings/ui.lm2#L5076):**

  ```lm2
  ui.nuklear\nk_chart_push(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:30046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30046) · [LMX adapter: ui.lm2:5068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5068)

  Источник: [nuklear.h:3770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3770) · [LMX adapter: ui.lm2:5068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5068) · [overview.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-107)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_53730b20aa755b1a).

  <a id="reading-method-capi_53730b20aa755b1a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_chart_push_slot`](../../docs/core_catalog/bindings/ui.lm2#L5200)

  **Фрагмент исходного примера:**

  ```c
  nk_layout_row_dynamic(ctx, 100, 1);
  if (nk_chart_begin(ctx, NK_CHART_COLUMN, 32, 0.0f, 1.0f)) {
      nk_chart_add_slot(ctx, NK_CHART_LINES, 32, -1.0f, 1.0f);
      nk_chart_add_slot(ctx, NK_CHART_LINES, 32, -1.0f, 1.0f);
      for (id = 0, i = 0; i < 32; ++i) {
          nk_chart_push_slot(ctx, (float)fabs(sin(id)), 0);
          nk_chart_push_slot(ctx, (float)cos(id), 1);
          nk_chart_push_slot(ctx, (float)sin(id), 2);
          id += step;
      }
  }
  nk_chart_end(ctx);

  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_chart_push_slot`](../../docs/core_catalog/bindings/ui.lm2#L5200):**

  ```lm2
  ui.nuklear\nk_chart_push_slot(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:30020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30020) · [LMX adapter: ui.lm2:5190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5190)

  Источник: [nuklear.h:3771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3771) · [LMX adapter: ui.lm2:5190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5190) · [overview.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-772)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_15f8311bae7e4048).

  <a id="reading-method-capi_15f8311bae7e4048"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_plot`](../../docs/core_catalog/bindings/ui.lm2#L4508)

  **Форма вызова [`nk_plot`](../../docs/core_catalog/bindings/ui.lm2#L4508):**

  ```lm2
  ui.nuklear\nk_plot(input_arg1 input_arg2 input_values input_count input_offset)
  ```

  **Реализация в заголовке:** [nuklear.h:30067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30067) · [LMX adapter: ui.lm2:4496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4496)

  Источник: [nuklear.h:3773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3773) · [LMX adapter: ui.lm2:4496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4496) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:4496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4496)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_484044f824c0bad6).

  <a id="reading-method-capi_484044f824c0bad6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_plot_function`](../../docs/core_catalog/bindings/ui.lm2#L4545)

  **Форма вызова [`nk_plot_function`](../../docs/core_catalog/bindings/ui.lm2#L4545):**

  ```lm2
  ui.nuklear\nk_plot_function(input_arg1 input_arg2 input_userdata input_value_getter input_count input_offset)
  ```

  **Реализация в заголовке:** [nuklear.h:30092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30092) · [LMX adapter: ui.lm2:4531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4531)

  Источник: [nuklear.h:3774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3774) · [LMX adapter: ui.lm2:4531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4531) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:4531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4531)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_40482db08a3d1a60).

  <a id="reading-method-capi_40482db08a3d1a60"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_value_bool`](../../docs/core_catalog/bindings/ui.lm2#L3166)

  **Форма вызова [`nk_value_bool`](../../docs/core_catalog/bindings/ui.lm2#L3166):**

  ```lm2
  ui.nuklear\nk_value_bool(input_arg1 input_prefix input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24278) · [LMX adapter: ui.lm2:3157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3157)

  Источник: [nuklear.h:3375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3375) · [LMX adapter: ui.lm2:3157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3157) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3157)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2924798567e57118).

  <a id="reading-method-capi_2924798567e57118"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_value_color_byte`](../../docs/core_catalog/bindings/ui.lm2#L4194)

  **Форма вызова [`nk_value_color_byte`](../../docs/core_catalog/bindings/ui.lm2#L4194):**

  ```lm2
  ui.nuklear\nk_value_color_byte(input_arg1 input_prefix input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24299) · [LMX adapter: ui.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4185)

  Источник: [nuklear.h:3379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3379) · [LMX adapter: ui.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4185) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3f65388a67432577).

  <a id="reading-method-capi_3f65388a67432577"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_value_color_float`](../../docs/core_catalog/bindings/ui.lm2#L4202)

  **Форма вызова [`nk_value_color_float`](../../docs/core_catalog/bindings/ui.lm2#L4202):**

  ```lm2
  ui.nuklear\nk_value_color_float(input_arg1 input_prefix input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24304) · [LMX adapter: ui.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4185)

  Источник: [nuklear.h:3380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3380) · [LMX adapter: ui.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4185) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fb87ab334baf4aea).

  <a id="reading-method-capi_fb87ab334baf4aea"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_value_color_hex`](../../docs/core_catalog/bindings/ui.lm2#L4210)

  **Форма вызова [`nk_value_color_hex`](../../docs/core_catalog/bindings/ui.lm2#L4210):**

  ```lm2
  ui.nuklear\nk_value_color_hex(input_arg1 input_prefix input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24311) · [LMX adapter: ui.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4185)

  Источник: [nuklear.h:3381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3381) · [LMX adapter: ui.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4185) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b6fcbc01b4a3a433).

  <a id="reading-method-capi_b6fcbc01b4a3a433"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_value_float`](../../docs/core_catalog/bindings/ui.lm2#L3095)

  **Форма вызова [`nk_value_float`](../../docs/core_catalog/bindings/ui.lm2#L3095):**

  ```lm2
  ui.nuklear\nk_value_float(input_arg1 input_prefix input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24293) · [LMX adapter: ui.lm2:3086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3086)

  Источник: [nuklear.h:3378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3378) · [LMX adapter: ui.lm2:3086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3086) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3086)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4e5e2dadefae1841).

  <a id="reading-method-capi_4e5e2dadefae1841"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_value_int`](../../docs/core_catalog/bindings/ui.lm2#L3174)

  **Форма вызова [`nk_value_int`](../../docs/core_catalog/bindings/ui.lm2#L3174):**

  ```lm2
  ui.nuklear\nk_value_int(input_arg1 input_prefix input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24283) · [LMX adapter: ui.lm2:3157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3157)

  Источник: [nuklear.h:3376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3376) · [LMX adapter: ui.lm2:3157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3157) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3157)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a93ded5c6fc6d38c).

  <a id="reading-method-capi_a93ded5c6fc6d38c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_value_uint`](../../docs/core_catalog/bindings/ui.lm2#L4387)

  **Форма вызова [`nk_value_uint`](../../docs/core_catalog/bindings/ui.lm2#L4387):**

  ```lm2
  ui.nuklear\nk_value_uint(input_arg1 input_prefix input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:24288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24288) · [LMX adapter: ui.lm2:4378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4378)

  Источник: [nuklear.h:3377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3377) · [LMX adapter: ui.lm2:4378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4378) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:4378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4378)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0c820a467410a3b2).

  <a id="reading-method-capi_0c820a467410a3b2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Меню, popup и списки

Контейнер открывает область выбора и связывает её с текущим элементом интерфейса.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`), `ctx` | Контекст меню, раскрываемого списка или подсказки. |
| `items`, `count`, `items_separated_by_separator`, `separator` | Входные пункты: массив строк либо строка с separator. Count задаёт число пунктов. |
| `item_getter`, `userdata`, `arg3` (`userdata`) | Обработчик получает userdata и индекс, затем записывает указатель на текст пункта. |
| `selected` | Combo получает индекс значением и возвращает новый; combobox читает и обновляет selected через указатель. |
| `item_height`, `size`, `color` | Высота пункта и размер списка; combo_begin_color использует color для его свёрнутой кнопки. |
| `arg2` (`text`), `arg3` (`bounds`), `arg4` (`timer`), `timer`, `arg5` (`clicked`), `text` | Текст подсказки и область наведения. Delay-формы читают и обновляют timer между кадрами; clicked подавляет подсказку после нажатия и сбрасывается при движении мыши. |
| `width`, `arg2` (`width`), `arg3` (`position`), `arg4` (`offset`), `position`, `offset`, `arg2` (`position`), `arg3` (`offset`) | Ширина подсказки, её положение относительно опорной точки и дополнительное смещение. |
| `arg2` (`fmt`), `arg3` (`args`), `arg4` (`fmt`), `arg5` (`args`) | Формат и список значений для tooltipfv-форм. |
| `arg1`, `arg2`, `varargs` | Tooltipf: arg1 — контекст, arg2 — формат, varargs — значения. |
| `arg1`, `arg2`, `arg3`, `arg4`, `varargs` | Tooltipf_offset: arg1 — контекст, arg2 — положение, arg3 — смещение, arg4 — формат, varargs — значения. |

- [`ui.nk_combo`](../../docs/core_catalog/bindings/ui.lm2#L2902)

  **Фрагмент исходного примера:**

  ```c
          /* style selector */
          nk_layout_row_dynamic(ctx, 0, 2);
          {
              int new_theme;
              nk_label(ctx, "Style:", NK_TEXT_LEFT);
              new_theme = nk_combo(ctx, themes, NK_LEN(themes), current_theme, 25, nk_vec2(200, 200));
              if (new_theme != current_theme) {
                  current_theme = new_theme;
                  set_style(ctx, current_theme);
              }
          }
  #endif

  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_combo`](../../docs/core_catalog/bindings/ui.lm2#L2902):**

  ```lm2
  ui.nuklear\nk_combo(input_arg1 input_items input_count input_selected input_item_height input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:31040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31040) · [LMX adapter: ui.lm2:2888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2888)

  Источник: [nuklear.h:3790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3790) · [LMX adapter: ui.lm2:2888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2888) · [overview.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-141)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ca90941e8e168346).

  <a id="reading-method-capi_ca90941e8e168346"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_combo_begin_color`](../../docs/core_catalog/bindings/ui.lm2#L6191)

  **Фрагмент исходного примера:**

  ```c
  /* default combobox */
  nk_layout_row_static(ctx, 25, 200, 1);
  current_weapon = nk_combo(ctx, weapons, NK_LEN(weapons), current_weapon, 25, nk_vec2(200,200));

  /* slider color combobox */
  if (nk_combo_begin_color(ctx, combo_color, nk_vec2(200,200))) {
      float ratios[] = {0.15f, 0.85f};
      nk_layout_row(ctx, NK_DYNAMIC, 30, 2, ratios);
      nk_label(ctx, "R:", NK_TEXT_LEFT);
      combo_color.r = (nk_byte)nk_slide_int(ctx, 0, combo_color.r, 255, 5);
      nk_label(ctx, "G:", NK_TEXT_LEFT);
      combo_color.g = (nk_byte)nk_slide_int(ctx, 0, combo_color.g, 255, 5);
      nk_label(ctx, "B:", NK_TEXT_LEFT);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_combo_begin_color`](../../docs/core_catalog/bindings/ui.lm2#L6191):**

  ```lm2
  ui.nuklear\nk_combo_begin_color(input_arg1 input_color input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:30492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-30492) · [LMX adapter: ui.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6181)

  Источник: [nuklear.h:3805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3805) · [LMX adapter: ui.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6181) · [overview.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-433)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a69e5af71ed344d4).

  <a id="reading-method-capi_a69e5af71ed344d4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_combo_callback`](../../docs/core_catalog/bindings/ui.lm2#L5374)

  **Форма вызова [`nk_combo_callback`](../../docs/core_catalog/bindings/ui.lm2#L5374):**

  ```lm2
  ui.nuklear\nk_combo_callback(input_arg1 input_item_getter input_userdata input_selected input_count input_item_height input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:31114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31114) · [LMX adapter: ui.lm2:5358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5358)

  Источник: [nuklear.h:3793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3793) · [LMX adapter: ui.lm2:5358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5358) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5358)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_42f621e299bda0b9).

  <a id="reading-method-capi_42f621e299bda0b9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_combo_close`](../../docs/core_catalog/bindings/ui.lm2#L7968)

  **Фрагмент исходного примера:**

  ```c
      nk_chart_begin(ctx, NK_CHART_COLUMN, NK_LEN(values), 0, 50);
      for (i = 0; i < NK_LEN(values); ++i) {
          nk_flags res = nk_chart_push(ctx, values[i]);
          if (res & NK_CHART_CLICKED) {
              chart_selection = values[i];
              nk_combo_close(ctx);
          }
      }
      nk_chart_end(ctx);
      nk_combo_end(ctx);
  }

  {
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_combo_close`](../../docs/core_catalog/bindings/ui.lm2#L7968):**

  ```lm2
  ui.nuklear\nk_combo_close(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:31035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31035) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3818) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [overview.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-521)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d30abf6929b573d7).

  <a id="reading-method-capi_d30abf6929b573d7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_combo_end`](../../docs/core_catalog/bindings/ui.lm2#L7974)

  **Фрагмент исходного примера:**

  ```c
      combo_color.g = (nk_byte)nk_slide_int(ctx, 0, combo_color.g, 255, 5);
      nk_label(ctx, "B:", NK_TEXT_LEFT);
      combo_color.b = (nk_byte)nk_slide_int(ctx, 0, combo_color.b, 255, 5);
      nk_label(ctx, "A:", NK_TEXT_LEFT);
      combo_color.a = (nk_byte)nk_slide_int(ctx, 0, combo_color.a , 255, 5);
      nk_combo_end(ctx);
  }
  /* complex color combobox */
  if (nk_combo_begin_color(ctx, nk_rgb_cf(combo_color2), nk_vec2(200,400))) {
      enum color_mode {COL_RGB, COL_HSV};
      static int col_mode = COL_RGB;
      #ifndef DEMO_DO_NOT_USE_COLOR_PICKER
      nk_layout_row_dynamic(ctx, 120, 1);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_combo_end`](../../docs/core_catalog/bindings/ui.lm2#L7974):**

  ```lm2
  ui.nuklear\nk_combo_end(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:31031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31031) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3819) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [overview.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-444)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a35b8ffd64cc5f2c).

  <a id="reading-method-capi_a35b8ffd64cc5f2c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_combo_separator`](../../docs/core_catalog/bindings/ui.lm2#L3249)

  **Форма вызова [`nk_combo_separator`](../../docs/core_catalog/bindings/ui.lm2#L3249):**

  ```lm2
  ui.nuklear\nk_combo_separator(input_arg1 input_items_separated_by_separator input_separator input_selected input_count input_item_height input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:31065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31065) · [LMX adapter: ui.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3234)

  Источник: [nuklear.h:3791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3791) · [LMX adapter: ui.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3234) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3234)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d8e484dd41f90981).

  <a id="reading-method-capi_d8e484dd41f90981"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_combobox`](../../docs/core_catalog/bindings/ui.lm2#L2923)

  **Форма вызова [`nk_combobox`](../../docs/core_catalog/bindings/ui.lm2#L2923):**

  ```lm2
  ui.nuklear\nk_combobox(input_arg1 input_items input_count input_selected input_item_height input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:31141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31141) · [LMX adapter: ui.lm2:2907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2907)

  Источник: [nuklear.h:3794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3794) · [LMX adapter: ui.lm2:2907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2907) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:2907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2907)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_35209b56bf1d7a93).

  <a id="reading-method-capi_35209b56bf1d7a93"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_combobox_callback`](../../docs/core_catalog/bindings/ui.lm2#L5396)

  **Форма вызова [`nk_combobox_callback`](../../docs/core_catalog/bindings/ui.lm2#L5396):**

  ```lm2
  ui.nuklear\nk_combobox_callback(input_arg1 input_item_getter input_arg3 input_selected input_count input_item_height input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:31166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31166) · [LMX adapter: ui.lm2:5379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5379)

  Источник: [nuklear.h:3797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3797) · [LMX adapter: ui.lm2:5379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5379) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5379)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8557bd3d43426aec).

  <a id="reading-method-capi_8557bd3d43426aec"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_combobox_separator`](../../docs/core_catalog/bindings/ui.lm2#L3625)

  **Форма вызова [`nk_combobox_separator`](../../docs/core_catalog/bindings/ui.lm2#L3625):**

  ```lm2
  ui.nuklear\nk_combobox_separator(input_arg1 input_items_separated_by_separator input_separator input_selected input_count input_item_height input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:31157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31157) · [LMX adapter: ui.lm2:3608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3608)

  Источник: [nuklear.h:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3796) · [LMX adapter: ui.lm2:3608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3608) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:3608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3608)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cbea3c5b0d43875b).

  <a id="reading-method-capi_cbea3c5b0d43875b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_do_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L4259)

  **Форма вызова [`nk_do_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L4259):**

  ```lm2
  ui.nuklear\nk_do_tooltip(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:31285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31285) · [LMX adapter: ui.lm2:4250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4250)

  Источник: [nuklear.h:3841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3841) · [LMX adapter: ui.lm2:4250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4250) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:4250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4250)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c33651fc4f5b146f).

  <a id="reading-method-capi_c33651fc4f5b146f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_do_tooltip_delay`](../../docs/core_catalog/bindings/ui.lm2#L4312)

  **Фрагмент исходного примера:**

  ```c
      nk_tooltip(ctx, "This is a default tooltip");
  }

  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Hover motionless for a default delayed tooltip", NK_TEXT_LEFT);
  nk_do_tooltip_delay(ctx, "This is a delayed tooltip", bounds, &delay_timer);

  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Hover motionless longer a custom delayed tooltip", NK_TEXT_LEFT);
  if (nk_input_is_mouse_hovering_still_delay_rect(ctx, bounds, &delay_timer, 1.5)) {
      nk_tooltip(ctx, "This is a custom delayed tooltip");
  }

  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_do_tooltip_delay`](../../docs/core_catalog/bindings/ui.lm2#L4312):**

  ```lm2
  ui.nuklear\nk_do_tooltip_delay(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:31298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31298) · [LMX adapter: ui.lm2:4301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4301)

  Источник: [nuklear.h:3842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3842) · [LMX adapter: ui.lm2:4301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4301) · [overview.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-887)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_03820609ff2f353d).

  <a id="reading-method-capi_03820609ff2f353d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_do_tooltip_delay_clicked`](../../docs/core_catalog/bindings/ui.lm2#L4330)

  **Фрагмент исходного примера:**

  ```c

  bounds = nk_widget_bounds(ctx);
  if (nk_button_label(ctx, "Delayed tooltip with click sensitivity")) {
      clicked = nk_true;
  }
  nk_do_tooltip_delay_clicked(ctx, "disappears when clicked, timer starts when you move again", bounds, &delay_timer, &clicked);


  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Hover for Gnome-like tooltip", NK_TEXT_LEFT);
  if (nk_input_is_mouse_hovering_rect(in, bounds)) {
      struct nk_vec2 offset = { 0, -15 };
      nk_tooltip_offset(ctx, "Gnome bottom centers plus a -y offset", NK_BOTTOM_CENTER, offset);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_do_tooltip_delay_clicked`](../../docs/core_catalog/bindings/ui.lm2#L4330):**

  ```lm2
  ui.nuklear\nk_do_tooltip_delay_clicked(input_arg1 input_arg2 input_arg3 input_timer input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:31312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31312) · [LMX adapter: ui.lm2:4317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4317)

  Источник: [nuklear.h:3843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3843) · [LMX adapter: ui.lm2:4317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4317) · [overview.c:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-899)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_31de100e81900ee8).

  <a id="reading-method-capi_31de100e81900ee8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_menu_close`](../../docs/core_catalog/bindings/ui.lm2#L8072)

  **Форма вызова [`nk_menu_close`](../../docs/core_catalog/bindings/ui.lm2#L8072):**

  ```lm2
  ui.nuklear\nk_menu_close(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:22238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22238) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3874) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3df82973286b0ac0).

  <a id="reading-method-capi_3df82973286b0ac0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_menu_end`](../../docs/core_catalog/bindings/ui.lm2#L8078)

  **Фрагмент исходного примера:**

  ```c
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
      static enum menu_state menu_state = MENU_NONE;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_menu_end`](../../docs/core_catalog/bindings/ui.lm2#L8078):**

  ```lm2
  ui.nuklear\nk_menu_end(input_arg1)
  ```

  <a id="worked-capi_3009e3ae6440a38c"></a>
  **Пример на LMX · `nk_menu_end`**

  Посчитаем вызовы `nk_menu_end` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui.nuklear\nk_menu_end(inputStructNkContext1)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [nuklear.h:22243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-22243) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3875) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [overview.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-59)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3009e3ae6440a38c).

  <a id="reading-method-capi_3009e3ae6440a38c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_menubar_begin`](../../docs/core_catalog/bindings/ui.lm2#L8084)

  **Фрагмент исходного примера:**

  ```c
  /* menubar */
  enum menu_states {MENU_DEFAULT, MENU_WINDOWS};
  static nk_size mprog = 60;
  static int mslider = 10;
  static nk_bool mcheck = nk_true;
  nk_menubar_begin(ctx);

  /* menu #1 */
  nk_layout_row_begin(ctx, NK_STATIC, 25, 5);
  nk_layout_row_push(ctx, 45);
  if (nk_menu_begin_label(ctx, "MENU", NK_TEXT_LEFT, nk_vec2(120, 200)))
  {
      static size_t prog = 40;
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_menubar_begin`](../../docs/core_catalog/bindings/ui.lm2#L8084):**

  ```lm2
  ui.nuklear\nk_menubar_begin(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:21960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21960) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3858) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [overview.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-41)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_3baf14e597a549af).

  <a id="reading-method-capi_3baf14e597a549af"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_menubar_end`](../../docs/core_catalog/bindings/ui.lm2#L8090)

  **Фрагмент исходного примера:**

  ```c
      /* menu widgets */
      nk_layout_row_push(ctx, 70);
      nk_progress(ctx, &mprog, 100, NK_MODIFIABLE);
      nk_slider_int(ctx, 0, &mslider, 16, 1);
      nk_checkbox_label(ctx, "check", &mcheck);
      nk_menubar_end(ctx);
  }

  if (show_app_about)
  {
      /* about popup */
      static struct nk_rect s = {20, 100, 300, 190};
      if (nk_popup_begin(ctx, NK_POPUP_STATIC, "About", NK_WINDOW_CLOSABLE, s))
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_menubar_end`](../../docs/core_catalog/bindings/ui.lm2#L8090):**

  ```lm2
  ui.nuklear\nk_menubar_end(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:21997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21997) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3859) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [overview.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2b6f6c2b1ebb6941).

  <a id="reading-method-capi_2b6f6c2b1ebb6941"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L2808)

  **Фрагмент исходного примера:**

  ```c
  /* tooltips */
  nk_layout_row_static(ctx, 30, 400, 1);
  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Hover for default tooltip", NK_TEXT_LEFT);
  if (nk_input_is_mouse_hovering_rect(in, bounds)) {
      nk_tooltip(ctx, "This is a default tooltip");
  }

  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Hover motionless for a default delayed tooltip", NK_TEXT_LEFT);
  nk_do_tooltip_delay(ctx, "This is a delayed tooltip", bounds, &delay_timer);

  bounds = nk_widget_bounds(ctx);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L2808):**

  ```lm2
  ui.nuklear\nk_tooltip(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:31359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31359) · [LMX adapter: ui.lm2:2794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2794)

  Источник: [nuklear.h:3839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3839) · [LMX adapter: ui.lm2:2794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2794) · [overview.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-882)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_050a942ddf9b75c0).

  <a id="reading-method-capi_050a942ddf9b75c0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_tooltip_begin`](../../docs/core_catalog/bindings/ui.lm2#L5139)

  **Форма вызова [`nk_tooltip_begin`](../../docs/core_catalog/bindings/ui.lm2#L5139):**

  ```lm2
  ui.nuklear\nk_tooltip_begin(input_arg1 input_width)
  ```

  **Реализация в заголовке:** [nuklear.h:31184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31184) · [LMX adapter: ui.lm2:5131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5131)

  Источник: [nuklear.h:3850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3850) · [LMX adapter: ui.lm2:5131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5131) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5131)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_24b33a5b77607f00).

  <a id="reading-method-capi_24b33a5b77607f00"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_tooltip_begin_offset`](../../docs/core_catalog/bindings/ui.lm2#L5169)

  **Форма вызова [`nk_tooltip_begin_offset`](../../docs/core_catalog/bindings/ui.lm2#L5169):**

  ```lm2
  ui.nuklear\nk_tooltip_begin_offset(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:31191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31191) · [LMX adapter: ui.lm2:5157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5157)

  Источник: [nuklear.h:3851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3851) · [LMX adapter: ui.lm2:5157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5157) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5157)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6c42ef2bcd1775c5).

  <a id="reading-method-capi_6c42ef2bcd1775c5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_tooltip_end`](../../docs/core_catalog/bindings/ui.lm2#L8126)

  **Форма вызова [`nk_tooltip_end`](../../docs/core_catalog/bindings/ui.lm2#L8126):**

  ```lm2
  ui.nuklear\nk_tooltip_end(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:31271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31271) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3852) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a5c1dfa34906a8fb).

  <a id="reading-method-capi_a5c1dfa34906a8fb"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_tooltip_offset`](../../docs/core_catalog/bindings/ui.lm2#L3081)

  **Фрагмент исходного примера:**

  ```c

  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Hover for Gnome-like tooltip", NK_TEXT_LEFT);
  if (nk_input_is_mouse_hovering_rect(in, bounds)) {
      struct nk_vec2 offset = { 0, -15 };
      nk_tooltip_offset(ctx, "Gnome bottom centers plus a -y offset", NK_BOTTOM_CENTER, offset);
  }
  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Hover for a bottom left tooltip", NK_TEXT_LEFT);
  if (nk_input_is_mouse_hovering_rect(in, bounds)) {
      struct nk_vec2 offset = { 0, 0 };
      nk_tooltip_offset(ctx, "Bottom left positioning", NK_BOTTOM_LEFT, offset);
  }
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_tooltip_offset`](../../docs/core_catalog/bindings/ui.lm2#L3081):**

  ```lm2
  ui.nuklear\nk_tooltip_offset(input_ctx input_text input_position input_offset)
  ```

  **Реализация в заголовке:** [nuklear.h:31321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31321) · [LMX adapter: ui.lm2:3071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3071)

  Источник: [nuklear.h:3840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3840) · [LMX adapter: ui.lm2:3071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3071) · [overview.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-906)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6c0a3b5f6601844a).

  <a id="reading-method-capi_6c0a3b5f6601844a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_tooltipf`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b0309f1d9e234ef1)

  **Форма вызова `nk_tooltipf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Фрагмент исходного примера:**

  ```c
      }
      nk_chart_end(ctx);
  }

  if (index != -1)
      nk_tooltipf(ctx, "Value: %.2f", (float)cos((float)index*step));
  if (line_index != -1) {
      nk_layout_row_dynamic(ctx, 20, 1);
      nk_labelf(ctx, NK_TEXT_LEFT, "Selected value: %.2f", (float)cos((float)index*step));
  }

  /* column chart */
  nk_layout_row_dynamic(ctx, 100, 1);
  ```

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Реализация в заголовке:** [nuklear.h:31374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31374) · [Описание LMX: graphics_nuklear.lmx:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-964)

  Источник: [nuklear.h:3845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3845) · [Описание LMX: graphics_nuklear.lmx:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-964) · [overview.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-740)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b0309f1d9e234ef1).

  <a id="reading-method-capi_b0309f1d9e234ef1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_tooltipf_offset`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_40bb0246da276755)

  **Форма вызова `nk_tooltipf_offset`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [nuklear.h:31366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31366) · [Описание LMX: graphics_nuklear.lmx:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-965)

  Источник: [nuklear.h:3847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3847) · [Описание LMX: graphics_nuklear.lmx:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-965) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Описание LMX: graphics_nuklear.lmx:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=ru#line-965)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_40bb0246da276755).

  <a id="reading-method-capi_40bb0246da276755"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_tooltipfv`](../../docs/core_catalog/bindings/ui.lm2#L5606)

  **Форма вызова [`nk_tooltipfv`](../../docs/core_catalog/bindings/ui.lm2#L5606):**

  ```lm2
  ui.nuklear\nk_tooltipfv(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:31389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31389) · [LMX adapter: ui.lm2:5589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5589)

  Источник: [nuklear.h:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3846) · [LMX adapter: ui.lm2:5589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5589) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:5589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5589)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a08c719a748a7a68).

  <a id="reading-method-capi_a08c719a748a7a68"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_tooltipfv_offset`](../../docs/core_catalog/bindings/ui.lm2#L4909)

  **Форма вызова [`nk_tooltipfv_offset`](../../docs/core_catalog/bindings/ui.lm2#L4909):**

  ```lm2
  ui.nuklear\nk_tooltipfv_offset(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация в заголовке:** [nuklear.h:31382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-31382) · [LMX adapter: ui.lm2:4896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4896)

  Источник: [nuklear.h:3848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3848) · [LMX adapter: ui.lm2:4896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4896) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:4896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4896)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4d756c1bd6accc83).

  <a id="reading-method-capi_4d756c1bd6accc83"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
