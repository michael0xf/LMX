# Пользовательский интерфейс

Пользовательский интерфейс — библиотеки microui, Nuklear, SDL 3 и tinyfiledialogs.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Интерфейс собирается из окон, размещения и элементов управления. В каждом кадре передают события ввода, строят нужные элементы и получают команды рисования; диалоги и буфер обмена связывают интерфейс с окружением пользователя.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| tinyfiledialogs | [Справка](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L11817) | Системные диалоги сообщений, выбора файла, папки и цвета. |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L9) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L816) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L9059) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Связанные группы

- [Терминал](ui-terminal.ru.md) — `ui\terminal`.
- [Окна](ui-window.ru.md) — `ui\window`.

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Размещение и размеры](ui--layout.ru.md) | 57 |
| [Стили и цвета](ui--styles.ru.md) | 68 |
| [Текст, шрифты и редактирование](ui--text.ru.md) | 162 |
| [Элементы управления](ui--widgets.ru.md) | 84 |
| [Рисование и draw lists](ui--drawing.ru.md) | 154 |

## Содержание

- [Контексты, буферы и диагностика](#purpose-resources)
- [Окна, popup и фокус](#purpose-windows)
- [Мышь, клавиатура и ввод](#purpose-input)
- [Диалоги](#purpose-dialogs)
- [Буфер обмена](#purpose-clipboard)
- [Область уведомлений](#purpose-tray)

<a id="purpose-resources"></a>
## Контексты, буферы и диагностика

Контекст удерживает состояние кадра и рабочие буферы интерфейса.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `puserdata` | GetAssertionHandler записывает данные установленного обработчика проверок через этот выходной указатель. |
| `ctx`, `data`, `size` | Mu_get_id читает size байтов data и вычисляет ID с учётом текущего стека ID в ctx. |
| `items`, `len`, `id` | Mu_pool_get ищет id в массиве items из len элементов и возвращает индекс найденной записи либо -1. |

Запросы отчёта проверок, стандартного обработчика и имени платформы вызываются без аргументов.

- [`ui\GetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L9637)

  Get the current assertion handler.

  **Результат:** the SDL_AssertionHandler that is called when an assert triggers.

  **Форма вызова:**

  ```lm2
  ui\sdl\GetAssertionHandler(puserdata := input_puserdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_assert.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L627) · [SDL_assert.h:650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L650)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73664eb88905c6fc).

- [`ui\GetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L9459)

  Get a list of all assertion failures.

  **Результат:** a list of all failed assertions or NULL if the list is empty. This
  memory should not be modified or freed by the application. This
  pointer remains valid until the next call to SDL_Quit() or
  SDL_ResetAssertionReport().

  **Форма вызова:**

  ```lm2
  ui\sdl\GetAssertionReport()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_assert.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L652) · [SDL_assert.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L684)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_544d63b3f2934987).

- [`ui\GetDefaultAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L9423)

  Get the default assertion handler.

  **Результат:** the default SDL_AssertionHandler that is called when an assert
  triggers.

  **Форма вызова:**

  ```lm2
  ui\sdl\GetDefaultAssertionHandler()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_assert.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L608) · [SDL_assert.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L625)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ccf9af9e3080c93).

- [`ui\GetPlatform`](../../docs/core_catalog/bindings/ui.lm2#L9470)

  Get the name of the platform.

  **Результат:** the name of the platform. If the correct platform name is not
  available, returns a string beginning with the text "Unknown".

  **Форма вызова:**

  ```lm2
  ui\sdl\GetPlatform()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL.c:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL.c#L760) · [SDL_platform.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_platform.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3160bae6e7be0a26).

- [`ui\mu_get_id`](../../docs/core_catalog/bindings/ui.lm2#L214)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_get_id(ctx := input_ctx; data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:224](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_e77b5d299ed23b20).

- [`ui\mu_pool_get`](../../docs/core_catalog/bindings/ui.lm2#L527)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_pool_get(ctx := input_ctx; items := input_items; len := input_len; id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:236](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_8ba51ec2cbb04ab7).

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `url` | Адрес, который SDL_OpenURL передаёт системному обработчику ссылок. |
| `data`, `func`, `file`, `line` | ReportAssertion получает описание проверки и место её срабатывания: функцию, файл и номер строки. |
| `ctx`, `arg1` (`ctx`) | Рабочий контекст интерфейса для команд, стека ID и завершения кадра. |
| `cmd`, `type`, `size`, `arg2` (`cmd`) | Mu_next_command обновляет cmd, указывая следующую команду; mu_push_command резервирует команду заданного type и размера size в байтах. Nk__next читает текущую cmd и возвращает следующую. |
| `items`, `idx` | Mu_pool_update отмечает запись items[idx] как использованную в текущем кадре. |
| `data`, `size` | Mu_push_id читает size байтов data и добавляет вычисленный ID в стек. |
| `arg1` (`b`), `arg2` (`b`), `arg1` (`buffer`) | Буфер Nuklear для очистки, отметки позиции, добавления данных или запроса памяти и размера. |
| `arg1` (`s`) | Выходное описание состояния памяти, которое заполняет nk_buffer_info. |
| `type`, `memory`, `size`, `align` | Nk_buffer_push копирует size входных байтов memory в сторону буфера, выбранную type, с выравниванием align. Nk_buffer_mark запоминает позицию указанной стороны. |
| `cmds`, `vertices`, `elements`, `arg5` (`config`) | Nk_convert заполняет заранее подготовленные буферы команд, вершин и индексов; config задаёт формат вершин и параметры преобразования. |
| `arg1` (`id`), `arg1` (`ptr`) | Nk_handle_id/ptr создаёт handle из входного целого ID либо указателя. |
| `key`, `len`, `seed` | Murmur hash читает len байтов key; seed задаёт начальное значение хеша. |
| `x`, `y`, `xy` | Конструкторы vec2 получают две координаты либо читают их из массива xy из двух элементов. |

- [`ui\OpenURL`](../../docs/core_catalog/bindings/ui.lm2#L9098)

  Open a URL/URI in the browser or other appropriate external application.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  ui\sdl\OpenURL(url := input_url)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_misc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_misc.h#L41) · [SDL_misc.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_misc.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3a20e04451eefcd).

- [`ui\ReportAssertion`](../../docs/core_catalog/bindings/ui.lm2#L9290)

  Never call this directly.

  **Результат:** assert state.

  **Форма вызова:**

  ```lm2
  ui\sdl\ReportAssertion(data := input_data; func := input_func; file := input_file; line := input_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_assert.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L348) · [SDL_assert.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c59cc7769ad5c05).

- [`ui\mu_next_command`](../../docs/core_catalog/bindings/ui.lm2#L625)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_next_command(ctx := input_ctx; cmd := input_cmd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:248](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_9f68b93aeeb0db4e).

- [`ui\mu_pool_update`](../../docs/core_catalog/bindings/ui.lm2#L511)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_pool_update(ctx := input_ctx; items := input_items; idx := input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:237](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_0345c61b95e44f04).

- [`ui\mu_pop_id`](../../docs/core_catalog/bindings/ui.lm2#L707)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_pop_id(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:226](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_2b3284adfe27f1ea).

- [`ui\mu_push_command`](../../docs/core_catalog/bindings/ui.lm2#L443)

  ============================================================================ * commandlist *============================================================================

  **Форма вызова:**

  ```lm2
  ui\microui\mu_push_command(ctx := input_ctx; type := input_type; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.c:423](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L423) · [microui.h:247](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_07cc2a8d0a5d8757).

- [`ui\mu_push_id`](../../docs/core_catalog/bindings/ui.lm2#L226)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_push_id(ctx := input_ctx; data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:225](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_7665d6b05cc96eb8).

- [`ui\mu_vec2`](../../docs/core_catalog/bindings/ui.lm2#L34)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_vec2(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:216](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_1b7eb576f0330764).

- [`ui\nk__next`](../../docs/core_catalog/bindings/ui.lm2#L4488)

  Returns draw command pointer pointing to the next command inside the draw command list

  **Результат:** draw command pointer pointing to the next command inside the draw command list

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk__next(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:1241](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1241) · [nuklear.h:1254](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1254)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e1d2945d4acfb543).

- [`ui\nk_buffer_clear`](../../docs/core_catalog/bindings/ui.lm2#L1329)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_buffer_clear(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4466](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4466)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e76474596bd4cfc3).

- [`ui\nk_buffer_info`](../../docs/core_catalog/bindings/ui.lm2#L7213)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_buffer_info(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4462](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4462)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_99edc7a4026c9623).

- [`ui\nk_buffer_mark`](../../docs/core_catalog/bindings/ui.lm2#L2757)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_buffer_mark(arg1 := input_arg1; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4464](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4464)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_89300d788921dd2e).

- [`ui\nk_buffer_memory`](../../docs/core_catalog/bindings/ui.lm2#L1321)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_buffer_memory(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4468](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4468)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_13e4844b579162fe).

- [`ui\nk_buffer_memory_const`](../../docs/core_catalog/bindings/ui.lm2#L1036)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_buffer_memory_const(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4469](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4469)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_64ee602cbaa3f5d6).

- [`ui\nk_buffer_push`](../../docs/core_catalog/bindings/ui.lm2#L2746)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_buffer_push(arg1 := input_arg1; type := input_type; memory := input_memory; size := input_size; align := input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4463](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4463)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fea6a344238ea4a7).

- [`ui\nk_buffer_total`](../../docs/core_catalog/bindings/ui.lm2#L1045)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_buffer_total(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4470](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4470)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e0d237b60e208c44).

- [`ui\nk_clear`](../../docs/core_catalog/bindings/ui.lm2#L1447)

  Resets the context state at the end of the frame.

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_clear(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:667](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L667) · [nuklear.h:680](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L680)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_51d1989995c3a660).

- [`ui\nk_convert`](../../docs/core_catalog/bindings/ui.lm2#L5751)

  Converts all internal draw commands into vertex draw commands and fills three buffers with vertices, vertex draw commands and vertex indices.

  **Результат:** one of enum nk_convert_result error codes

  Parameter                       | Description
  --------------------------------|-----------------------------------------------------------
  NK_CONVERT_SUCCESS              | Signals a successful draw command to vertex buffer conversion
  NK_CONVERT_INVALID_PARAM        | An invalid argument was passed in the function call
  NK_CONVERT_COMMAND_BUFFER_FULL  | The provided buffer for storing draw commands is full or failed to allocate more memory
  NK_CONVERT_VERTEX_BUFFER_FULL   | The provided buffer for storing vertices is full or failed to allocate more memory
  NK_CONVERT_ELEMENT_BUFFER_FULL  | The provided buffer for storing indices is full or failed to allocate more memory

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_convert(arg1 := input_arg1; cmds := input_cmds; vertices := input_vertices; elements := input_elements; arg5 := input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:1270](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1270) · [nuklear.h:1299](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1299)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1b1696673d6f64fd).

- [`ui\nk_handle_id`](../../docs/core_catalog/bindings/ui.lm2#L1950)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_handle_id(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4022](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4022)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ac516eef22e79533).

- [`ui\nk_handle_ptr`](../../docs/core_catalog/bindings/ui.lm2#L8065)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_handle_ptr(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4021](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4021)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e63e7ddb46512735).

- [`ui\nk_murmur_hash`](../../docs/core_catalog/bindings/ui.lm2#L2716)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_murmur_hash(key := input_key; len := input_len; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4047](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4047)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ab616455116cd9c1).

- [`ui\nk_vec2`](../../docs/core_catalog/bindings/ui.lm2#L1916)

  **Фрагмент исходного примера:**

  ```c
  canvas->panel_padding = ctx->style.window.padding;
  canvas->item_spacing = ctx->style.window.spacing;
  canvas->window_background = ctx->style.window.fixed_background;

  /* use the complete window space and set background */
  ctx->style.window.spacing = nk_vec2(0,0);
  ctx->style.window.padding = nk_vec2(0,0);
  ctx->style.window.fixed_background = nk_style_item_color(background_color);

  /* create/update window and set position + size */
  if (!nk_begin(ctx, "Canvas", nk_rect(x, y, width, height), NK_WINDOW_NO_SCROLLBAR|flags))
      return nk_false;

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  Источник: [nuklear.h:4050](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4050) · [canvas.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b428487a7d4e1d0f).

- [`ui\nk_vec2i`](../../docs/core_catalog/bindings/ui.lm2#L2017)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_vec2i(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4051](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4051)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_26d1a063be19cc6d).

- [`ui\nk_vec2iv`](../../docs/core_catalog/bindings/ui.lm2#L980)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_vec2iv(xy := input_xy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4053](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4053)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fa456cd26b908126).

- [`ui\nk_vec2v`](../../docs/core_catalog/bindings/ui.lm2#L925)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_vec2v(xy := input_xy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4052](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4052)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_90960ed95cbdea23).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Память контекста интерфейса, который подготавливает init. |
| `items`, `len`, `id` | Mu_pool_init выбирает запись в пуле items длиной len и назначает ей id. |
| `arg1` (`b`), `arg1` (`buffer`), `type` | Буфер Nuklear для init или reset; type у reset выбирает сторону буфера, возвращаемую к сохранённой отметке. |
| `arg2` (`a`), `size` (`initial_size`), `arg2` (`alloc`) | Средство выделения памяти и начальная ёмкость буфера в байтах; init_default использует стандартное средство выделения памяти. |
| `memory` (`m`), `size`, `memory` | Fixed-формы используют переданную память на size байтов; она должна сохраняться всё время использования буфера/контекста. |
| `arg3` (`font`), `arg4` (`font`), `arg2` (`font`) | Описание шрифта для измерения и отображения текста интерфейса. |
| `cmds`, `pool` | Init_custom получает заранее созданные буферы команд и памяти для элементов интерфейса. |

ResetAssertionReport вызывается без аргументов и очищает накопленный отчёт проверок.

- [`ui\ResetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L9497)

  Clear the list of all assertion failures.

  **Форма вызова:**

  ```lm2
  ui\sdl\ResetAssertionReport()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_assert.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L686) · [SDL_assert.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L702)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86308883e385fc95).

- [`ui\mu_init`](../../docs/core_catalog/bindings/ui.lm2#L687)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:220](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L220)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_1369b8d08ade99f6).

- [`ui\mu_pool_init`](../../docs/core_catalog/bindings/ui.lm2#L537)

  ============================================================================ * pool *============================================================================

  **Форма вызова:**

  ```lm2
  ui\microui\mu_pool_init(ctx := input_ctx; items := input_items; len := input_len; id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.c:342](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L342) · [microui.h:235](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_6e65f834d74a240c).

- [`ui\nk_buffer_init`](../../docs/core_catalog/bindings/ui.lm2#L2729)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_buffer_init(arg1 := input_arg1; arg2 := input_arg2; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4460](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4460)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_02a7b11c0ca4fdf3).

- [`ui\nk_buffer_init_default`](../../docs/core_catalog/bindings/ui.lm2#L1339)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_buffer_init_default(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4458](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4458)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5896db6b37bc2a1c).

- [`ui\nk_buffer_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L2776)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_buffer_init_fixed(arg1 := input_arg1; memory := input_memory; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4461](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4461)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_46ccd7f699686cfc).

- [`ui\nk_buffer_reset`](../../docs/core_catalog/bindings/ui.lm2#L2763)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_buffer_reset(arg1 := input_arg1; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4465](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4465)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_73b1e58aecc9daae).

- [`ui\nk_init`](../../docs/core_catalog/bindings/ui.lm2#L5041)

  # nk_init Initializes a `nk_context` struct with memory allocation callbacks for nuklear to allocate memory from. Used internally for `nk_init_default` and provides a kitchen sink allocation interface to nuklear. Can be useful for cases like monitoring memory consumption.

  **Результат:** either `false(0)` on failure or `true(1)` on success.

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_init(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:627](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L627) · [nuklear.h:645](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L645)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_49f6b38ad3558d85).

- [`ui\nk_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L3693)

  Initializes a `nk_context` struct from two different either fixed or growing buffers.

  **Результат:** either `false(0)` on failure or `true(1)` on success.

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_init_custom(arg1 := input_arg1; cmds := input_cmds; pool := input_pool; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:647](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L647) · [nuklear.h:665](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L665)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0d577a8be5aa08e0).

- [`ui\nk_init_default`](../../docs/core_catalog/bindings/ui.lm2#L4917)

  # nk_init_default Initializes a `nk_context` struct with a default standard library allocator. Should be used if you don't want to be bothered with memory management in nuklear.

  **Результат:** either `false(0)` on failure or `true(1)` on success.

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_init_default(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:584](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L584) · [nuklear.h:600](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_24bfb7f80e50d418).

- [`ui\nk_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L6614)

  # nk_init_fixed Initializes a `nk_context` struct from single fixed size memory block Should be used if you want complete control over nuklear's memory management. Especially recommended for system with little memory or systems with virtual memory. For the later case you can just allocate for example 16MB of virtual memory and only the required amount of memory will actually be committed.

  **Результат:** either `false(0)` on failure or `true(1)` on success.

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_init_fixed(arg1 := input_arg1; memory := input_memory; size := input_size; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:602](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L602) · [nuklear.h:625](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L625)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_08f70698b1f2d195).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `handler`, `userdata` | SDL получает новый обработчик проверок и данные, которые будет передавать ему. |
| `arg1` (`ctx`), `handle` | Nk_set_user_data сохраняет handle в контексте Nuklear для последующих команд отрисовки. |

- [`ui\SetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L9111)

  Set an application-defined assertion handler.

  **Форма вызова:**

  ```lm2
  ui\sdl\SetAssertionHandler(handler := input_handler; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_assert.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L581) · [SDL_assert.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea4710800147be40).

- [`ui\nk_set_user_data`](../../docs/core_catalog/bindings/ui.lm2#L6241)

  Sets the currently passed userdata passed down into each draw command.

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_set_user_data(arg1 := input_arg1; handle := input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:695](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L695) · [nuklear.h:706](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L706)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a6ec798f94be84f4).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Arg1 — буфер b у nk_buffer_free или контекст ctx у nk_free. Соответствующая функция освобождает принадлежащую объекту память.

- [`ui\nk_buffer_free`](../../docs/core_catalog/bindings/ui.lm2#L1334)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_buffer_free(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4467](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4467)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_62b3da4a532fcdc9).

- [`ui\nk_free`](../../docs/core_catalog/bindings/ui.lm2#L1478)

  Frees all memory allocated by nuklear; Not needed if context was initialized with `nk_init_fixed`.

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_free(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:682](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L682) · [nuklear.h:692](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L692)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8d121012a0f9d66e).

<a id="purpose-windows"></a>
## Окна, popup и фокус

Окно или popup создаёт область интерфейса; фокус выбирает получателя ввода.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст, в котором начинается/завершается кадр, окно, группа или всплывающее окно. |
| `name`, `title`, `name` (`id`), `id` (`title`), `arg3` (`title`) | Name/id выбирает окно или группу, title задаёт отображаемый заголовок. В list_view_begin поле адаптера id хранит title списка. |
| `rect`, `opt`, `bounds`, `flags`, `arg3` (`flags`), `arg4` (`flags`), `arg2` (`type`), `bounds` (`rect`) | Прямоугольник задаёт положение и размер; flags/opt — свойства окна/группы. Type у popup_begin выбирает вид всплывающего окна. |
| `cnt` | Mu_bring_to_front получает контейнер, который следует поднять над другими. |
| `out` (`view`), `row_height`, `row_count`, `arg1` (`view`) | List_view_begin заполняет описание видимой части списка: row_height — высота строки, row_count — общее число строк. List_view_end завершает работу с этим view. |
| `state`, `cond` | State задаёт collapsed/expanded либо shown/hidden. Форма *_if применяет изменение при ненулевом cond. |

- [`ui\mu_begin`](../../docs/core_catalog/bindings/ui.lm2#L657)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_begin(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:221](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_cd5612ad9db98577).

- [`ui\mu_begin_popup`](../../docs/core_catalog/bindings/ui.lm2#L61)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_begin_popup(ctx := input_ctx; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:291](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_7f2c7a678beb9097).

- [`ui\mu_begin_window_ex`](../../docs/core_catalog/bindings/ui.lm2#L120)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_begin_window_ex(ctx := input_ctx; title := input_title; rect := input_rect; opt := input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:288](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_b96ef646545a947b).

- [`ui\mu_bring_to_front`](../../docs/core_catalog/bindings/ui.lm2#L498)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_bring_to_front(ctx := input_ctx; cnt := input_cnt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:233](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_b37e0f4a1dcce090).

- [`ui\mu_end`](../../docs/core_catalog/bindings/ui.lm2#L662)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_end(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:222](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_5aec43c5e9520547).

- [`ui\mu_end_popup`](../../docs/core_catalog/bindings/ui.lm2#L672)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_end_popup(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:292](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_78bd37124d0e84ff).

- [`ui\mu_end_window`](../../docs/core_catalog/bindings/ui.lm2#L682)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_end_window(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:289](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_4c3ba45c0ba43af6).

- [`ui\mu_open_popup`](../../docs/core_catalog/bindings/ui.lm2#L82)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_open_popup(ctx := input_ctx; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:290](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_bacfa7b7bef63452).

- [`ui\nk__begin`](../../docs/core_catalog/bindings/ui.lm2#L1394)

  Returns a draw command list iterator to iterate all draw commands accumulated over one frame.

  **Результат:** draw command pointer pointing to the first command inside the draw command list

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk__begin(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:1226](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1226) · [nuklear.h:1239](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1239)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4751e2be561dd940).

- [`ui\nk_begin`](../../docs/core_catalog/bindings/ui.lm2#L5488)

  # # nk_begin Starts a new window; needs to be called every frame for every window (unless hidden) or otherwise the window gets removed

  **Результат:** `true(1)` if the window can be filled up with widgets from this point
  until `nk_end` or `false(0)` otherwise for example if minimized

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  Источник: [nuklear.h:1539](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1539) · [nuklear.h:1559](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1559)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1781e192a863ac77).

- [`ui\nk_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L4213)

  # # nk_begin_titled Extended window start with separated title and identifier to allow multiple windows with same title but not name

  **Результат:** `true(1)` if the window can be filled up with widgets from this point
  until `nk_end` or `false(0)` otherwise for example if minimized

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_begin_titled(ctx := input_ctx; name := input_name; title := input_title; bounds := input_bounds; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:1561](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1561) · [nuklear.h:1582](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1582)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_401c05d6bc0b40fc).

- [`ui\nk_end`](../../docs/core_catalog/bindings/ui.lm2#L1615)

  # # nk_end Needs to be called at the end of the window building process to process scaling, scrollbars and general cleanup. All widget calls after this functions will result in asserts or no state changes

  **Фрагмент исходного примера:**

  ```c
              current = &a;
              if (set) current = &b;
              b = 0; set = 0;
          }
      }
      nk_end(ctx);
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  Источник: [nuklear.h:1584](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1584) · [nuklear.h:1598](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1598)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_497ecf63b66acc89).

- [`ui\nk_group_begin`](../../docs/core_catalog/bindings/ui.lm2#L5210)

  Starts a new widget group. Requires a previous layouting function to specify a pos/size. ```c nk_bool nk_group_begin(struct nk_context*, const char *title, nk_flags); ```

  **Результат:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

  **Фрагмент исходного примера:**

  ```c
  /* calculate scrolled node window position and size */
  nk_layout_space_push(ctx, nk_rect(it->bounds.x - nodedit->scrolling.x,
      it->bounds.y - nodedit->scrolling.y, it->bounds.w, it->bounds.h));

  /* execute node window */
  if (nk_group_begin(ctx, it->name, NK_WINDOW_MOVABLE|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_BORDER|NK_WINDOW_TITLE))
  {
      /* always have last selected node on top */

      node = nk_window_get_panel(ctx);
      if (nk_input_mouse_clicked(in, NK_BUTTON_LEFT, node->bounds) &&
          (!(it->prev && nk_input_mouse_clicked(in, NK_BUTTON_LEFT,
          nk_layout_space_rect_to_screen(ctx, node->bounds)))) &&
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  Источник: [nuklear.h:2889](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2889) · [nuklear.h:2903](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2903)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cb04848447116e60).

- [`ui\nk_group_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3853)

  Starts a new widget group. Requires a previous layouting function to specify a pos/size. ```c nk_bool nk_group_begin_titled(struct nk_context*, const char *name, const char *title, nk_flags); ```

  **Результат:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_group_begin_titled(arg1 := input_arg1; name := input_name; title := input_title; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:2905](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2905) · [nuklear.h:2918](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2918)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e0cdf75283f456e4).

- [`ui\nk_group_end`](../../docs/core_catalog/bindings/ui.lm2#L1484)

  # # nk_group_end Ends a widget group ```c void nk_group_end(struct nk_context*); ```

  **Фрагмент исходного примера:**

  ```c
      it->color.r = (nk_byte)nk_propertyi(ctx, "#R:", 0, it->color.r, 255, 1,1);
      it->color.g = (nk_byte)nk_propertyi(ctx, "#G:", 0, it->color.g, 255, 1,1);
      it->color.b = (nk_byte)nk_propertyi(ctx, "#B:", 0, it->color.b, 255, 1,1);
      it->color.a = (nk_byte)nk_propertyi(ctx, "#A:", 0, it->color.a, 255, 1,1);
      /* ====================================================*/
      nk_group_end(ctx);
  }
  {
      /* node connector and linking */
      float space;
      struct nk_rect bounds;
      bounds = nk_layout_space_rect_to_local(ctx, node->bounds);
      bounds.x += nodedit->scrolling.x;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  Источник: [nuklear.h:2920](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2920) · [nuklear.h:2931](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2931)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e72ff9a24cc37db1).

- [`ui\nk_input_begin`](../../docs/core_catalog/bindings/ui.lm2#L1498)

  Begins the input mirroring process by resetting text, scroll mouse, previous mouse position and movement as well as key state transitions.

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_input_begin(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:835](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L835) · [nuklear.h:846](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L846)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ed63e76093658728).

- [`ui\nk_input_end`](../../docs/core_catalog/bindings/ui.lm2#L1505)

  End the input mirroring process by resetting mouse grabbing state to ensure the mouse cursor is not grabbed indefinitely.

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_input_end(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:957](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L957) · [nuklear.h:968](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L968)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_21e730ebd98c38d0).

- [`ui\nk_list_view_begin`](../../docs/core_catalog/bindings/ui.lm2#L3753)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_list_view_begin(arg1 := input_arg1; out := input_out; id := input_id; arg4 := input_arg4; row_height := input_row_height; row_count := input_row_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:3302](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3302)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8351092d0cc2791f).

- [`ui\nk_list_view_end`](../../docs/core_catalog/bindings/ui.lm2#L1695)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_list_view_end(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:3303](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3303)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1a59149d7f1a8fbd).

- [`ui\nk_popup_begin`](../../docs/core_catalog/bindings/ui.lm2#L3531)

  **Фрагмент исходного примера:**

  ```c

  if (show_app_about)
  {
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
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  Источник: [nuklear.h:3780](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3780) · [overview.c:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cb19a20e33be4fe6).

- [`ui\nk_popup_end`](../../docs/core_catalog/bindings/ui.lm2#L1568)

  **Фрагмент исходного примера:**

  ```c
              {
                  nk_layout_row_dynamic(ctx, 20, 1);
                  nk_label(ctx, "Nuklear", NK_TEXT_LEFT);
                  nk_label(ctx, "By Micha Mettke", NK_TEXT_LEFT);
                  nk_label(ctx, "nuklear is licensed under the public domain License.",  NK_TEXT_LEFT);
                  nk_popup_end(ctx);
              } else show_app_about = nk_false;
          }

  #ifdef INCLUDE_STYLE
          /* style selector */
          nk_layout_row_dynamic(ctx, 0, 2);
          {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  Источник: [nuklear.h:3782](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3782) · [overview.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ac5885985bc8ee3e).

- [`ui\nk_style_hide_cursor`](../../docs/core_catalog/bindings/ui.lm2#L1578)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_style_hide_cursor(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:3937](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3937)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c5a0c684f76a5114).

- [`ui\nk_style_item_hide`](../../docs/core_catalog/bindings/ui.lm2#L8046)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_style_item_hide()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [nuklear.h:5654](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5654)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7db956857cc70ed3).

- [`ui\nk_style_show_cursor`](../../docs/core_catalog/bindings/ui.lm2#L1583)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_style_show_cursor(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:3936](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3936)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2442a1e628b1408d).

- [`ui\nk_window_collapse`](../../docs/core_catalog/bindings/ui.lm2#L4948)

  # # nk_window_collapse Updates collapse state of a window with given name ```c void nk_window_collapse(struct nk_context*, const char *name, enum nk_collapse_states state); ```

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_collapse(ctx := input_ctx; name := input_name; state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:2086](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2086) · [nuklear.h:2100](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2100)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_01b1405ed6a0267e).

- [`ui\nk_window_collapse_if`](../../docs/core_catalog/bindings/ui.lm2#L3995)

  # # nk_window_collapse_if Updates collapse state of a window with given name if given condition is met ```c void nk_window_collapse_if(struct nk_context*, const char *name, enum nk_collapse_states, int cond); ```

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_collapse_if(ctx := input_ctx; name := input_name; state := input_state; cond := input_cond)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:2102](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2102) · [nuklear.h:2117](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2117)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b3372cc955e56e13).

- [`ui\nk_window_find`](../../docs/core_catalog/bindings/ui.lm2#L2253)

  # # nk_window_find Finds and returns a window from passed name

  **Результат:** a `nk_window` struct pointing to the identified window or NULL if
  no window with the given name was found

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_find(ctx := input_ctx; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:1600](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1600) · [nuklear.h:1616](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1616)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_39b2c246ebed4243).

- [`ui\nk_window_show`](../../docs/core_catalog/bindings/ui.lm2#L4516)

  # # nk_window_show updates visibility state of a window with given name ```c void nk_window_show(struct nk_context*, const char *name, enum nk_show_states); ```

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_show(ctx := input_ctx; name := input_name; state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:2119](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2119) · [nuklear.h:2132](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2132)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_025f17053cb97ace).

- [`ui\nk_window_show_if`](../../docs/core_catalog/bindings/ui.lm2#L3276)

  # # nk_window_show_if Updates visibility state of a window with given name if a given condition is met ```c void nk_window_show_if(struct nk_context*, const char *name, enum nk_show_states, int cond); ```

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_show_if(ctx := input_ctx; name := input_name; state := input_state; cond := input_cond)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:2134](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2134) · [nuklear.h:2149](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2149)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5d38556863a2f341).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx` | Контекст текущего окна для запроса размеров, области содержимого, фокуса и активности. |
| `name` | Имя конкретного контейнера или окна для запроса его состояния. |

- [`ui\mu_get_container`](../../docs/core_catalog/bindings/ui.lm2#L72)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_get_container(ctx := input_ctx; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:232](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_d263b1f54cb7ebdf).

- [`ui\mu_get_current_container`](../../docs/core_catalog/bindings/ui.lm2#L649)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_get_current_container(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:231](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_f3759cab1bd9548c).

- [`ui\nk_item_is_any_active`](../../docs/core_catalog/bindings/ui.lm2#L1215)

  # # nk_item_is_any_active

  **Результат:** if the any window is being hovered or any widget is currently active.
  Can be used to decide if input should be processed by UI or your specific input handling.
  Example could be UI and 3D camera to move inside a 3D space.
  ```c
  nk_bool nk_item_is_any_active(struct nk_context*);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------
  `true(1)` if any window is hovered or any item is active or `false(0)` otherwise

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_item_is_any_active(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:1972](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1972) · [nuklear.h:1988](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1988)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c39c3e6581821802).

- [`ui\nk_window_get_content_region`](../../docs/core_catalog/bindings/ui.lm2#L1154)

  # # nk_window_get_content_region

  **Результат:** the position and size of the currently visible and non-clipped space
  inside the currently processed window.

  `nk_rect` struct with screen position and size (no scrollbar offset)
  of the visible space inside the current window

  **Фрагмент исходного примера:**

  ```c
          return nk_false;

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
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  Источник: [nuklear.h:1733](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1733) · [nuklear.h:1752](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1752)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2ff381b020e1590f).

- [`ui\nk_window_get_content_region_max`](../../docs/core_catalog/bindings/ui.lm2#L1167)

  # # nk_window_get_content_region_max

  **Результат:** the lower right screen position of the currently visible and
  non-clipped space inside the currently processed window.

  `nk_vec2` struct with lower right screen position (no scrollbar offset)
  of the visible space inside the current window

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_get_content_region_max(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:1775](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1775) · [nuklear.h:1794](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1794)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9cc8bcbc39b46d05).

- [`ui\nk_window_get_content_region_min`](../../docs/core_catalog/bindings/ui.lm2#L1177)

  # # nk_window_get_content_region_min

  **Результат:** the upper left position of the currently visible and non-clipped
  space inside the currently processed window.

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_get_content_region_min(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:1754](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1754) · [nuklear.h:1773](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1773)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f57870da2e627d6c).

- [`ui\nk_window_get_height`](../../docs/core_catalog/bindings/ui.lm2#L1250)

  # # nk_window_get_height

  **Результат:** the height of the currently processed window.

  the current window height

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_get_height(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:1693](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1693) · [nuklear.h:1710](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1710)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bdfa85cb93b0793e).

- [`ui\nk_window_get_width`](../../docs/core_catalog/bindings/ui.lm2#L1257)

  nk_window_get_width

  **Результат:** the width of the currently processed window.

  the current window width

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_get_width(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:1675](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1675) · [nuklear.h:1691](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1691)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7bec1053f7d2c881).

- [`ui\nk_window_has_focus`](../../docs/core_catalog/bindings/ui.lm2#L1223)

  # # nk_window_has_focus

  **Результат:** if the currently processed window is currently active
  `false(0)` if current window is not active or `true(1)` if it is

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_has_focus(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:1853](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1853) · [nuklear.h:1869](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1869)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_22bbcc1e9c6fa228).

- [`ui\nk_window_is_active`](../../docs/core_catalog/bindings/ui.lm2#L2267)

  # # nk_window_is_active Same as nk_window_has_focus for some reason ```c nk_bool nk_window_is_active(struct nk_context *ctx, const char *name); ```

  **Результат:** `true(1)` if current window is active or `false(0)` window not found or not active

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_is_active(ctx := input_ctx; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:1941](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1941) · [nuklear.h:1955](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1955)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_14f0c6c51a7d24c8).

- [`ui\nk_window_is_any_hovered`](../../docs/core_catalog/bindings/ui.lm2#L1232)

  # # nk_window_is_any_hovered

  **Результат:** if the any window is being hovered
  ```c
  nk_bool nk_window_is_any_hovered(struct nk_context*);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------
  `true(1)` if any window is hovered or `false(0)` otherwise

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_is_any_hovered(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:1957](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1957) · [nuklear.h:1970](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1970)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c15626a7b4bdf484).

- [`ui\nk_window_is_collapsed`](../../docs/core_catalog/bindings/ui.lm2#L2289)

  # # nk_window_is_collapsed

  **Результат:** if the window with given name is currently minimized/collapsed
  ```c
  nk_bool nk_window_is_collapsed(struct nk_context *ctx, const char *name);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------
  `true(1)` if current window is minimized and `false(0)` if window not
  found or is not minimized

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_is_collapsed(ctx := input_ctx; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:1889](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1889) · [nuklear.h:1905](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1905)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_46cda6dda97548c5).

- [`ui\nk_window_is_hidden`](../../docs/core_catalog/bindings/ui.lm2#L2300)

  # # nk_window_is_hidden

  **Результат:** if the window with given name is hidden
  ```c
  nk_bool nk_window_is_hidden(struct nk_context *ctx, const char *name);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------
  `true(1)` if current window is hidden or `false(0)` window not found or visible

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_is_hidden(ctx := input_ctx; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:1924](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1924) · [nuklear.h:1939](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1939)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a5c0017a31a4ea13).

- [`ui\nk_window_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L1239)

  # # nk_window_is_hovered Return if the current window is being hovered

  **Результат:** `true(1)` if current window is hovered or `false(0)` otherwise

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_is_hovered(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:1871](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1871) · [nuklear.h:1887](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1887)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d1653c6c04ea3c32).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx` | Контекст, в котором меняется фокус. |
| `id`, `name` | Mu_set_focus выбирает элемент по id; nk_window_set_focus — окно по name. |

- [`ui\mu_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L256)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_set_focus(ctx := input_ctx; id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:223](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_df77cc2472027e23).

- [`ui\nk_window_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L5996)

  # # nk_window_set_focus Sets the window with given name as active ```c void nk_window_set_focus(struct nk_context*, const char *name); ```

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_set_focus(ctx := input_ctx; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:2038](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2038) · [nuklear.h:2051](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2051)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8ffda1c85d951b9d).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`), `ctx` | Контекст текущего всплывающего окна либо содержащий именованные окна. |
| `name` | Имя окна для закрытия или проверки is_closed. |

- [`ui\nk_popup_close`](../../docs/core_catalog/bindings/ui.lm2#L1563)

  **Фрагмент исходного примера:**

  ```c
      nk_layout_row_dynamic(ctx, 25, 1);
      nk_label(ctx, "A terrible error as occurred", NK_TEXT_LEFT);
      nk_layout_row_dynamic(ctx, 25, 2);
      if (nk_button_label(ctx, "OK")) {
          popup_active = 0;
          nk_popup_close(ctx);
      }
      if (nk_button_label(ctx, "Cancel")) {
          popup_active = 0;
          nk_popup_close(ctx);
      }
      nk_popup_end(ctx);
  } else popup_active = nk_false;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  Источник: [nuklear.h:3781](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3781) · [overview.c:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L867)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f25c3740b48aa74f).

- [`ui\nk_window_close`](../../docs/core_catalog/bindings/ui.lm2#L5988)

  # # nk_window_close Closes a window and marks it for being freed at the end of the frame ```c void nk_window_close(struct nk_context *ctx, const char *name); ```

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_window_close(ctx := input_ctx; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:2071](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2071) · [nuklear.h:2084](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2084)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_81682c171170f2e5).

- [`ui\nk_window_is_closed`](../../docs/core_catalog/bindings/ui.lm2#L2278)

  # # nk_window_is_closed

  **Результат:** if the window with given name was closed by calling `nk_close`
  ```c
  nk_bool nk_window_is_closed(struct nk_context *ctx, const char *name);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------
  `true(1)` if current window was closed or `false(0)` window not found or not closed

  **Фрагмент исходного примера:**

  ```c
              nodedit->scrolling.x += in->mouse.delta.x;
              nodedit->scrolling.y += in->mouse.delta.y;
          }
      }
      nk_end(ctx);
      return !nk_window_is_closed(ctx, "NodeEdit");
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  Источник: [nuklear.h:1907](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1907) · [nuklear.h:1922](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1922)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_76a3eaa3ba1ebda7).

<a id="purpose-input"></a>
## Мышь, клавиатура и ввод

Передавайте изменения ввода в контекст интерфейса до построения зависящих от них элементов.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст, которому передаются события клавиатуры и мыши. |
| `key`, `btn`, `arg2` (`key`), `down` | Key/btn выбирает клавишу или кнопку; down у nk_input_key задаёт нажатие или отпускание. В Microui это выбирается именем keydown/keyup/mousedown/mouseup. |
| `x`, `y` | Входные координаты нового положения мыши в пространстве интерфейса. |
| `arg2` (`c`), `arg2` (`unicode`) | Ввод одного символа: c — char, unicode — кодовая точка nk_rune. |
| `rect`, `arg1` (`i`), `arg2` (`id`), `arg3` (`rect`) | Проверки получают сохранённый ввод i, кнопку id и прямоугольник rect. Mu_mouse_over проверяет свой rect в контексте ctx. |

- [`ui\mu_input_keydown`](../../docs/core_catalog/bindings/ui.lm2#L381)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_input_keydown(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:243](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_eedd50edf66365f2).

- [`ui\mu_input_keyup`](../../docs/core_catalog/bindings/ui.lm2#L387)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_input_keyup(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:244](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_042c8cf174be87d0).

- [`ui\mu_input_mousedown`](../../docs/core_catalog/bindings/ui.lm2#L479)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_input_mousedown(ctx := input_ctx; x := input_x; y := input_y; btn := input_btn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:240](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_8613e02d94caf006).

- [`ui\mu_input_mousemove`](../../docs/core_catalog/bindings/ui.lm2#L457)

  ============================================================================ * input handlers *============================================================================

  **Форма вызова:**

  ```lm2
  ui\microui\mu_input_mousemove(ctx := input_ctx; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.c:376](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L376) · [microui.h:239](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_1d0c0b2ac3a89ace).

- [`ui\mu_input_mouseup`](../../docs/core_catalog/bindings/ui.lm2#L487)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_input_mouseup(ctx := input_ctx; x := input_x; y := input_y; btn := input_btn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:241](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_82c3ed0e056e3cf9).

- [`ui\mu_mouse_over`](../../docs/core_catalog/bindings/ui.lm2#L311)

  **Форма вызова:**

  ```lm2
  ui\microui\mu_mouse_over(ctx := input_ctx; rect := input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [microui.h:265](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_c0803dc311e54d6c).

- [`ui\nk_input_char`](../../docs/core_catalog/bindings/ui.lm2#L6307)

  Copies a single ASCII character into an internal text buffer

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_input_char(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:908](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L908) · [nuklear.h:924](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L924)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_97c6f2dfbb6c9b56).

- [`ui\nk_input_key`](../../docs/core_catalog/bindings/ui.lm2#L4009)

  Mirrors the state of a specific key to nuklear

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_input_key(arg1 := input_arg1; arg2 := input_arg2; down := input_down)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:862](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L862) · [nuklear.h:874](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L874)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9aa49e8dcd45ec22).

- [`ui\nk_input_motion`](../../docs/core_catalog/bindings/ui.lm2#L6535)

  Mirrors current mouse position to nuklear

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_input_motion(arg1 := input_arg1; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:848](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L848) · [nuklear.h:860](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L860)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4c23222a9cbe76be).

- [`ui\nk_input_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L2584)

  **Фрагмент исходного примера:**

  ```c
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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  Источник: [nuklear.h:4974](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4974) · [node_editor.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c75069b08a92e28c).

- [`ui\nk_input_unicode`](../../docs/core_catalog/bindings/ui.lm2#L6253)

  Converts a unicode rune into UTF-8 and copies the result into an internal text buffer.

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_input_unicode(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:941](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L941) · [nuklear.h:955](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L955)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_588a399f23546598).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`i`) | Сохранённое состояние ввода Nuklear, которое читают проверки. |
| `arg2` (`id`), `arg2` (`key`) | Id выбирает кнопку мыши, key — клавишу. Pressed/released проверяет переход состояния, down — текущее нажатие. |

- [`ui\nk_input_has_mouse_click`](../../docs/core_catalog/bindings/ui.lm2#L2476)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_input_has_mouse_click(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4960](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4960)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f583d75d667aab78).

- [`ui\nk_input_is_key_down`](../../docs/core_catalog/bindings/ui.lm2#L2506)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_input_is_key_down(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4980](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4980)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4e8dd2f6a89c5a4a).

- [`ui\nk_input_is_key_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2512)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_input_is_key_pressed(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4978](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4978)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9e704cbe91da003f).

- [`ui\nk_input_is_key_released`](../../docs/core_catalog/bindings/ui.lm2#L2518)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_input_is_key_released(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4979](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4979)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9d2de3c33ee982fd).

- [`ui\nk_input_is_mouse_down`](../../docs/core_catalog/bindings/ui.lm2#L2482)

  **Фрагмент исходного примера:**

  ```c
          }
          nk_layout_space_end(ctx);

          /* window content scrolling */
          if (nk_input_is_mouse_hovering_rect(in, nk_window_get_bounds(ctx)) &&
              nk_input_is_mouse_down(in, NK_BUTTON_MIDDLE)) {
              nodedit->scrolling.x += in->mouse.delta.x;
              nodedit->scrolling.y += in->mouse.delta.y;
          }
      }
      nk_end(ctx);
      return !nk_window_is_closed(ctx, "NodeEdit");
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  Источник: [nuklear.h:4975](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4975) · [node_editor.c:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_74362c17943e7200).

- [`ui\nk_input_is_mouse_moved`](../../docs/core_catalog/bindings/ui.lm2#L1277)

  **Форма вызова:**

  ```lm2
  ui\nuklear\nk_input_is_mouse_moved(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nuklear.h:4973](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4973)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_528c2ca2d5124a46).

- [`ui\nk_input_is_mouse_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2488)

  **Фрагмент исходного примера:**

  ```c
  nk_layout_row_dynamic(ctx, 30, 1);
  nk_label(ctx, "Mouse Buttons", NK_TEXT_LEFT);
  nk_layout_row_dynamic(ctx, 20, 2);
  for (i = 0; i < NK_BUTTON_MAX; i++) {
      nk_label(ctx, button_names[i], NK_TEXT_LEFT);
      if (nk_input_is_mouse_pressed(in, (enum nk_buttons)i))
          nk_label(ctx, "Pressed", NK_TEXT_LEFT);
      else if (nk_input_is_mouse_down(in, (enum nk_buttons)i))
          nk_label(ctx, "Down", NK_TEXT_LEFT);
      else if (nk_input_is_mouse_released(in, (enum nk_buttons)i))
          nk_label(ctx, "Released", NK_TEXT_LEFT);
      else
          nk_label(ctx, "Up", NK_TEXT_LEFT);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  Источник: [nuklear.h:4976](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4976) · [overview.c:1498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1498)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_68c2fd4c63cab2fa).

- [`ui\nk_input_is_mouse_released`](../../docs/core_catalog/bindings/ui.lm2#L2494)

  **Фрагмент исходного примера:**

  ```c
      struct nk_rect circle;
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
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  Источник: [nuklear.h:4977](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4977) · [node_editor.c:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6c29172f4ff28a2b).

<a id="purpose-dialogs"></a>
## Диалоги

Диалог получает подпись, параметры выбора и начальное значение; результат отражает сделанный пользователем выбор.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `type`, `callback`, `userdata`, `props` | Файловый диалог SDL получает тип, свойства и обработчик, которому передаются выбранные пути и userdata. |
| `window`, `filters`, `nfilters`, `default_location`, `allow_many` | Window — родительское окно; filters/nfilters — список фильтров; default_location — начальный путь; allow_many разрешает выбрать несколько файлов/папок. |
| `messageboxdata`, `buttonid`, `flags`, `title`, `message` | SDL message box получает готовое описание или flags/title/message. Buttonid — выходной ID выбранной кнопки. |
| `aTitle`, `aMessage`, `aDefaultInput`, `aDialogType`, `aIconType`, `aDefaultButton` | Tinyfiledialogs получает заголовок, сообщение, вид диалога/значка и выбранную по умолчанию кнопку либо текст ввода. |
| `aDefaultPathAndOrFile`, `aNumOfFilterPatterns`, `aFilterPatterns`, `aSingleFilterDescription`, `aAllowMultipleSelects`, `aDefaultPath` | Начальный путь, массив шаблонов файлов с числом элементов и пояснением; aAllowMultipleSelects включает множественный выбор. |
| `aDefaultHexRGB`, `aDefaultRGB`, `aoResultRGB` | Начальный цвет задаётся строкой #RRGGBB либо тремя RGB-байтами; aoResultRGB принимает три байта выбранного цвета. |
| `aMbcsString`, `aUtf16string`, `aUtf8string` | Входная строка для преобразования кодировки, указанной именем функции. Функция возвращает преобразованную строку. |

- [`ui\ShowFileDialogWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L9224)

  Create and launch a file dialog with the specified properties.

  **Форма вызова:**

  ```lm2
  ui\sdl\ShowFileDialogWithProperties(type := input_type; callback := input_callback; userdata := input_userdata; props := input_props)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_dialog.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L279) · [SDL_dialog.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L326)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8badd6c6b18d578).

- [`ui\ShowMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L9257)

  Create a modal message box.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  ui\sdl\ShowMessageBox(messageboxdata := input_messageboxdata; buttonid := input_buttonid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_messagebox.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_messagebox.h#L141) · [SDL_messagebox.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_messagebox.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02c36f684424171f).

- [`ui\ShowOpenFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L9207)

  Displays a dialog that lets the user select a file on their filesystem.

  **Форма вызова:**

  ```lm2
  ui\sdl\ShowOpenFileDialog(callback := input_callback; userdata := input_userdata; window := input_window; filters := input_filters; nfilters := input_nfilters; default_location := input_default_location; allow_many := input_allow_many)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_dialog.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L115) · [SDL_dialog.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2287105fb45b2c39).

- [`ui\ShowOpenFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L9153)

  Displays a dialog that lets the user select a folder on their filesystem.

  **Форма вызова:**

  ```lm2
  ui\sdl\ShowOpenFolderDialog(callback := input_callback; userdata := input_userdata; window := input_window; default_location := input_default_location; allow_many := input_allow_many)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_dialog.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L217) · [SDL_dialog.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d1bdfdf185259ed).

- [`ui\ShowSaveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L9178)

  Displays a dialog that lets the user choose a new or existing file on their filesystem.

  **Форма вызова:**

  ```lm2
  ui\sdl\ShowSaveFileDialog(callback := input_callback; userdata := input_userdata; window := input_window; filters := input_filters; nfilters := input_nfilters; default_location := input_default_location)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_dialog.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L168) · [SDL_dialog.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d899c41dee1cde08).

- [`ui\ShowSimpleMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L9242)

  Display a simple modal message box.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  ui\sdl\ShowSimpleMessageBox(flags := input_flags; title := input_title; message := input_message; window := input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_messagebox.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_messagebox.h#L179) · [SDL_messagebox.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_messagebox.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_faab0f52fdcc3ee2).

- [`ui\tinyfd_beep`](../../docs/core_catalog/bindings/ui.lm2#L12145)

  if you pass "tinyfd_query" as aTitle, the functions will not display the dialogs but will return 0 for console mode, 1 for graphic mode. tinyfd_response is then filled with the retain solution. possible values for tinyfd_response are (all lowercase) for graphic mode: windows_wchar windows applescript kdialog zenity zenity3 yad matedialog shellementary qarma shanty boxer python2-tkinter python3-tkinter python-dbus perl-dbus gxmessage gmessage xmessage xdialog gdialog dunst for console mode: dialog whiptail basicinput no_solution

  **Фрагмент исходного примера:**

  ```c
  FILE * lIn;
  wchar_t lWcharBuff[1024];
  wchar_t lBuffer[1024];
  wchar_t const * lFilterPatterns[2] = { L"*.txt", L"*.text" };

  tinyfd_beep();

  /* we query tinyfiledialogs version number */
  lWillBeGraphicMode = tinyfd_inputBoxW(L"tinyfd_query", NULL, NULL);

  wcscpy(lBuffer, L"v");
  mbstowcs(lWcharBuff, tinyfd_version, strlen(tinyfd_version) + 1);
  wcscat(lBuffer, lWcharBuff);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Win32 system dialogs.

  Источник: [tinyfiledialogs.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L120) · [tinyfiledialogs.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_b0dfe54c34813926).

- [`ui\tinyfd_colorChooser`](../../docs/core_catalog/bindings/ui.lm2#L12044)

  returns NULL on cancel

  **Фрагмент исходного примера:**

  ```c
          return 1;
  }

  tinyfd_messageBox("The selected folder is", lTheSelectFolderName, "ok", "info", 1);

  lTheHexColor = tinyfd_colorChooser(
          "choose a nice color",
          "#FF0077",
          lRgbColor,
          lRgbColor);

  if (!lTheHexColor)
  {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Windows system dialogs либо внешние POSIX dialog tools/console fallback.

  Источник: [tinyfiledialogs.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L175) · [tinyfiledialogs.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_e09d422fd0a1f36f).

- [`ui\tinyfd_colorChooserW`](../../docs/core_catalog/bindings/ui.lm2#L12133)

  windows only - utf-16 version

  **Фрагмент исходного примера:**

  ```c
  }

  tinyfd_messageBoxW(L"The selected folder is",
          lTheSelectFolderName, L"ok", L"info", 1);

  lTheHexColor = tinyfd_colorChooserW(
          L"choose a nice color",
          L"#FF0077",
          lRgbColor,
          lRgbColor);

  if (!lTheHexColor)
  {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Win32 system dialogs.

  Источник: [tinyfiledialogs.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L239) · [tinyfiledialogs.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_21a08e64e3f97f8b).

- [`ui\tinyfd_inputBox`](../../docs/core_catalog/bindings/ui.lm2#L11880)

  0 for cancel/no , 1 for ok/yes , 2 for no in yesnocancel

  **Фрагмент исходного примера:**

  ```c
  #endif

          tinyfd_beep();

          /* we query tinyfiledialogs version number */
          lWillBeGraphicMode = tinyfd_inputBox("tinyfd_query", NULL, NULL);

          strcpy(lBuffer, "tinyfiledialogs\nv");
          strcat(lBuffer, tinyfd_version);
          if (lWillBeGraphicMode)
          {
                  strcat(lBuffer, "\ngraphic mode: ");
          }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Windows system dialogs либо внешние POSIX dialog tools/console fallback.

  Источник: [tinyfiledialogs.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L146) · [tinyfiledialogs.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_bcc1bd1be52c7ed5).

- [`ui\tinyfd_inputBoxW`](../../docs/core_catalog/bindings/ui.lm2#L11940)

  windows only - utf-16 version

  **Фрагмент исходного примера:**

  ```c
  wchar_t const * lFilterPatterns[2] = { L"*.txt", L"*.text" };

  tinyfd_beep();

  /* we query tinyfiledialogs version number */
  lWillBeGraphicMode = tinyfd_inputBoxW(L"tinyfd_query", NULL, NULL);

  wcscpy(lBuffer, L"v");
  mbstowcs(lWcharBuff, tinyfd_version, strlen(tinyfd_version) + 1);
  wcscat(lBuffer, lWcharBuff);
  if (lWillBeGraphicMode)
  {
          wcscat(lBuffer, L"\ngraphic mode: ");
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Win32 system dialogs.

  Источник: [tinyfiledialogs.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L207) · [tinyfiledialogs.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_4353dd9aa618a7a4).

- [`ui\tinyfd_mbcsTo16`](../../docs/core_catalog/bindings/ui.lm2#L11845)

  **Форма вызова:**

  ```lm2
  ui\tinyfiledialogs\tinyfd_mbcsTo16(aMbcsString := input_aMbcsString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyfiledialogs.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_20fbeff760ac15fe).

- [`ui\tinyfd_mbcsTo8`](../../docs/core_catalog/bindings/ui.lm2#L11854)

  **Форма вызова:**

  ```lm2
  ui\tinyfiledialogs\tinyfd_mbcsTo8(aMbcsString := input_aMbcsString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyfiledialogs.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_2c675eb71d39ace1).

- [`ui\tinyfd_messageBox`](../../docs/core_catalog/bindings/ui.lm2#L12006)

  return has only meaning for tinyfd_query

  **Фрагмент исходного примера:**

  ```c
          else
          {
                  strcat(lBuffer, "\nconsole mode: ");
          }
          strcat(lBuffer, tinyfd_response);
          tinyfd_messageBox("hello", lBuffer, "ok", "info", 0);

          tinyfd_notifyPopup("the title", "the message\n\tfrom outer-space", "info");

          if ( lWillBeGraphicMode && ! tinyfd_forceConsole )
          {
  #if 0
                  lIntValue = tinyfd_messageBox("Hello World", "\
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Windows system dialogs либо внешние POSIX dialog tools/console fallback.

  Источник: [tinyfiledialogs.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L138) · [tinyfiledialogs.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_02ea26d88014973f).

- [`ui\tinyfd_messageBoxW`](../../docs/core_catalog/bindings/ui.lm2#L12076)

  windows only - utf-16 version

  **Фрагмент исходного примера:**

  ```c
  wcscat(lBuffer, lWcharBuff);
  wcscat(lBuffer, L"\n");
  mbstowcs(lWcharBuff, tinyfd_needs + 78, strlen(tinyfd_needs + 78) + 1);
  wcscat(lBuffer, lWcharBuff);

  tinyfd_messageBoxW(L"hello", lBuffer, L"ok", L"info", 0);

  tinyfd_notifyPopupW(L"the title", L"the message\n\tfrom outer-space", L"info");

  lPassword = tinyfd_inputBoxW(
          L"a password box", L"your password will be revealed later", NULL);

  if (!lPassword) return 1;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Win32 system dialogs.

  Источник: [tinyfiledialogs.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L198) · [tinyfiledialogs.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_f5ec86f33f5034dc).

- [`ui\tinyfd_notifyPopup`](../../docs/core_catalog/bindings/ui.lm2#L11894)

  "info" "warning" "error"

  **Фрагмент исходного примера:**

  ```c
                  strcat(lBuffer, "\nconsole mode: ");
          }
          strcat(lBuffer, tinyfd_response);
          tinyfd_messageBox("hello", lBuffer, "ok", "info", 0);

          tinyfd_notifyPopup("the title", "the message\n\tfrom outer-space", "info");

          if ( lWillBeGraphicMode && ! tinyfd_forceConsole )
          {
  #if 0
                  lIntValue = tinyfd_messageBox("Hello World", "\
  graphic dialogs [Yes]\n\
  console mode [No]\n\
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Windows system dialogs либо внешние POSIX dialog tools/console fallback.

  Источник: [tinyfiledialogs.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L134) · [tinyfiledialogs.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_e012504a5eed87b3).

- [`ui\tinyfd_notifyPopupW`](../../docs/core_catalog/bindings/ui.lm2#L11954)

  windows only - utf-16 version

  **Фрагмент исходного примера:**

  ```c
  mbstowcs(lWcharBuff, tinyfd_needs + 78, strlen(tinyfd_needs + 78) + 1);
  wcscat(lBuffer, lWcharBuff);

  tinyfd_messageBoxW(L"hello", lBuffer, L"ok", L"info", 0);

  tinyfd_notifyPopupW(L"the title", L"the message\n\tfrom outer-space", L"info");

  lPassword = tinyfd_inputBoxW(
          L"a password box", L"your password will be revealed later", NULL);

  if (!lPassword) return 1;

  lTheSaveFileName = tinyfd_saveFileDialogW(
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Win32 system dialogs.

  Источник: [tinyfiledialogs.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L192) · [tinyfiledialogs.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_d760b37f9c1e3d0a).

- [`ui\tinyfd_openFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L12027)

  returns NULL on cancel

  **Фрагмент исходного примера:**

  ```c
          return 1 ;
  }
  fputs(lPassword, lIn);
  fclose(lIn);

  lTheOpenFileName = tinyfd_openFileDialog(
          "let us read the password back",
          "../",
          2,
          lFilterPatterns,
          "text files",
          1);

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Windows system dialogs либо внешние POSIX dialog tools/console fallback.

  Источник: [tinyfiledialogs.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L160) · [tinyfiledialogs.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_41c6386fe1198ce8).

- [`ui\tinyfd_openFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L12116)

  windows only - utf-16 version

  **Фрагмент исходного примера:**

  ```c
          return 1 ;
  }
  fputws(lPassword, lIn);
  fclose(lIn);

  lTheOpenFileName = tinyfd_openFileDialogW(
          L"let us read the password back",
          L"",
          2,
          lFilterPatterns,
          NULL,
          0);

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Win32 system dialogs.

  Источник: [tinyfiledialogs.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L222) · [tinyfiledialogs.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_333133fe17df35b0).

- [`ui\tinyfd_saveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L11987)

  returns NULL on cancel

  **Фрагмент исходного примера:**

  ```c

  if (!lPassword) return 1;

  tinyfd_messageBox("your password as read", lPassword, "ok", "info", 1);

  lTheSaveFileName = tinyfd_saveFileDialog(
          "let us save this password",
          "./passwordFile.txt",
          2,
          lFilterPatterns,
          NULL);

  if (! lTheSaveFileName)
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Windows system dialogs либо внешние POSIX dialog tools/console fallback.

  Источник: [tinyfiledialogs.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L152) · [tinyfiledialogs.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_e20e409a0e200ba2).

- [`ui\tinyfd_saveFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L12095)

  windows only - utf-16 version

  **Фрагмент исходного примера:**

  ```c
  lPassword = tinyfd_inputBoxW(
          L"a password box", L"your password will be revealed later", NULL);

  if (!lPassword) return 1;

  lTheSaveFileName = tinyfd_saveFileDialogW(
          L"let us save this password",
          L"passwordFile.txt",
          2,
          lFilterPatterns,
          NULL);

  if (! lTheSaveFileName)
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Win32 system dialogs.

  Источник: [tinyfiledialogs.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L213) · [tinyfiledialogs.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_29af67c2bc7f1e25).

- [`ui\tinyfd_selectFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L11866)

  returns NULL on cancel

  **Фрагмент исходного примера:**

  ```c
  fgets(lBuffer, sizeof(lBuffer), lIn);
  fclose(lIn);

  tinyfd_messageBox("your password as it was saved", lBuffer, "ok", "info", 1);

  lTheSelectFolderName = tinyfd_selectFolderDialog(
          "let us just select a directory", "../../");

  if (!lTheSelectFolderName)
  {
          tinyfd_messageBox(
                  "Error",
                  "Select folder name is NULL",
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Windows system dialogs либо внешние POSIX dialog tools/console fallback.

  Источник: [tinyfiledialogs.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L170) · [tinyfiledialogs.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_b64f9f1d81d3e561).

- [`ui\tinyfd_selectFolderDialogW`](../../docs/core_catalog/bindings/ui.lm2#L11926)

  windows only - utf-16 version

  **Фрагмент исходного примера:**

  ```c
  fclose(lIn);

  tinyfd_messageBoxW(L"your password is",
                  lBuffer, L"ok", L"info", 1);

  lTheSelectFolderName = tinyfd_selectFolderDialogW(
          L"let us just select a directory", L"C:\\");

  if (!lTheSelectFolderName)
  {
          tinyfd_messageBoxW(
                  L"Error",
                  L"Select folder name is NULL",
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Win32 system dialogs.

  Источник: [tinyfiledialogs.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L233) · [tinyfiledialogs.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_36a58701e7a7ff56).

- [`ui\tinyfd_utf16to8`](../../docs/core_catalog/bindings/ui.lm2#L11963)

  **Форма вызова:**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf16to8(aUtf16string := input_aUtf16string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyfiledialogs.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_9747372ede1a9e45).

- [`ui\tinyfd_utf16toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L11968)

  **Форма вызова:**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf16toMbcs(aUtf16string := input_aUtf16string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyfiledialogs.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_fc4e34a691923208).

- [`ui\tinyfd_utf8to16`](../../docs/core_catalog/bindings/ui.lm2#L11903)

  **Фрагмент исходного примера:**

  ```c
                  return 1 ;
          }

  #ifdef _WIN32
          if (tinyfd_winUtf8)
                  lIn = _wfopen(tinyfd_utf8to16(lTheSaveFileName), L"w"); /* the UTF-8 filename is converted to UTF-16 to open the file*/
          else
  #endif
          lIn = fopen(lTheSaveFileName, "w");

          if (!lIn)
          {
                  tinyfd_messageBox(
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Windows system dialogs либо внешние POSIX dialog tools/console fallback.

  Источник: [tinyfiledialogs.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L83) · [hello.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_a20e1a759424b96a).

- [`ui\tinyfd_utf8toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L11913)

  Here are some functions to help you convert between UTF-16 UTF-8 MBSC

  **Форма вызова:**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf8toMbcs(aUtf8string := input_aUtf8string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyfiledialogs.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L78) · [tinyfiledialogs.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_a2874539e7fd246d).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

ACharVariableName или aIntVariableName — имя глобального строкового или целочисленного параметра tinyfiledialogs, значение которого запрашивается.

- [`ui\tinyfd_getGlobalChar`](../../docs/core_catalog/bindings/ui.lm2#L11826)

  ********** 3 funtions for C# (you don't need this in C or C++) :

  **Форма вызова:**

  ```lm2
  ui\tinyfiledialogs\tinyfd_getGlobalChar(aCharVariableName := input_aCharVariableName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyfiledialogs.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L90) · [tinyfiledialogs.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_2f500e747cc363d4).

- [`ui\tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L11836)

  returns -1 on error

  **Форма вызова:**

  ```lm2
  ui\tinyfiledialogs\tinyfd_getGlobalInt(aIntVariableName := input_aIntVariableName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyfiledialogs.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L92) · [tinyfiledialogs.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_5ac89950768b6cae).

<a id="example-capi_5ac89950768b6cae"></a>
#### Шаблон вызова: `ui\tinyfd_getGlobalInt`

Отклонение неизвестного ключа целочисленной настройки.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_extras_tinyfiledialogs_char_const_6c240ac963: aIntVariableName
        return: int
        run:
            return: ui\tinyfd_getGlobalInt(aIntVariableName := aIntVariableName)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `aIntVariableName` | NUL-terminated string "lmx_unknown_option"; it is not one of the recognized global names. |

Проверка ожидает нативный результат: `-1`.

[Пример LMX](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2#L45) · [Проверка LMX](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2#L58)

Статус исполнения проверок: `NOT_RUN`.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

AIntVariableName — имя глобального целочисленного параметра tinyfiledialogs; aValue — новое значение.

- [`ui\tinyfd_setGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L12057)

  returns -1 on error

  **Форма вызова:**

  ```lm2
  ui\tinyfiledialogs\tinyfd_setGlobalInt(aIntVariableName := input_aIntVariableName; aValue := input_aValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyfiledialogs.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L93) · [tinyfiledialogs.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.md#method-capi_320c029b6afce95d).

<a id="purpose-clipboard"></a>
## Буфер обмена

Операции передают данные между приложением и системным буфером обмена.

| Аргументы | Назначение и применение |
| --- | --- |
| `mime_type`, `size` | Mime_type выбирает формат данных; GetClipboardData возвращает буфер и записывает его длину в байтах через size. |
| `callback`, `cleanup`, `userdata` | Callback предоставляет данные по запросу, cleanup освобождает принадлежащие приложению ресурсы; оба получают userdata. |
| `num_mime_types`, `mime_types` | При SetClipboardData это входной список форматов и число элементов. В GetClipboardMimeTypes num_mime_types — выходная длина возвращённого списка. |
| `text` | Входной текст, помещаемый в буфер обмена или primary selection. |

- [`ui\ClearClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L9433)

  Clear the clipboard data.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  ui\sdl\ClearClipboardData()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_clipboard.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L257) · [SDL_clipboard.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9fea59071df487bc).

- [`ui\GetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L9272)

  Get the data from the clipboard for a given mime type.

  **Результат:** the retrieved data buffer or NULL on failure; call SDL_GetError()
  for more information. This should be freed with SDL_free() when it
  is no longer needed.

  **Форма вызова:**

  ```lm2
  ui\sdl\GetClipboardData(mime_type := input_mime_type; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_clipboard.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L271) · [SDL_clipboard.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d4626bc4f00b44b4).

- [`ui\GetClipboardMimeTypes`](../../docs/core_catalog/bindings/ui.lm2#L9650)

  Retrieve the list of mime types available in the clipboard.

  **Результат:** a null-terminated array of strings with mime types, or NULL on
  failure; call SDL_GetError() for more information. This should be
  freed with SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  ui\sdl\GetClipboardMimeTypes(num_mime_types := input_num_mime_types)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_clipboard.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L308) · [SDL_clipboard.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0661b3006e44e296).

- [`ui\GetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L9481)

  Get UTF-8 text from the clipboard.

  **Результат:** the clipboard text on success or an empty string on failure; call
  SDL_GetError() for more information. This should be freed with
  SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  ui\sdl\GetClipboardText()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_clipboard.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L106) · [SDL_clipboard.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9544d9e73ce07f5).

- [`ui\GetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L9489)

  Get UTF-8 text from the primary selection.

  **Результат:** the primary selection text on success or an empty string on
  failure; call SDL_GetError() for more information. This should be
  freed with SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  ui\sdl\GetPrimarySelectionText()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_clipboard.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L155) · [SDL_clipboard.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ab9496296345ea8).

- [`ui\HasClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L9069)

  Query whether there is data in the clipboard for the provided mime type.

  **Результат:** true if data exists in the clipboard for the provided mime type,
  false if it does not.

  **Форма вызова:**

  ```lm2
  ui\sdl\HasClipboardData(mime_type := input_mime_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_clipboard.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L292) · [SDL_clipboard.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e638e5dbaeef4456).

- [`ui\HasClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L9440)

  Query whether the clipboard exists and contains a non-empty text string.

  **Результат:** true if the clipboard has text, or false if it does not.

  **Форма вызова:**

  ```lm2
  ui\sdl\HasClipboardText()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_clipboard.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L125) · [SDL_clipboard.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8c0e017ed255deb).

- [`ui\HasPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L9447)

  Query whether the primary selection exists and contains a non-empty text string.

  **Результат:** true if the primary selection has text, or false if it does not.

  **Форма вызова:**

  ```lm2
  ui\sdl\HasPrimarySelectionText()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_clipboard.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L174) · [SDL_clipboard.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5b3ee6e4002f4dbd).

- [`ui\SetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L9131)

  Offer clipboard data to the OS.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  ui\sdl\SetClipboardData(callback := input_callback; cleanup := input_cleanup; userdata := input_userdata; mime_types := input_mime_types; num_mime_types := input_num_mime_types)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_clipboard.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L224) · [SDL_clipboard.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ada8f6ba9992000).

- [`ui\SetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L9080)

  Put UTF-8 text into the clipboard.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  ui\sdl\SetClipboardText(text := input_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_clipboard.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L90) · [SDL_clipboard.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_970dffee0f3123f1).

- [`ui\SetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L9087)

  Put UTF-8 text into the primary selection.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  ui\sdl\SetPrimarySelectionText(text := input_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_clipboard.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_clipboard.c#L419) · [SDL_clipboard.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8a3eff3adfa3d1c).

<a id="purpose-tray"></a>
## Область уведомлений

Значок и меню связывают приложение с областью уведомлений рабочего окружения.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `entry` | Пункт системного tray menu для вызова действия или удаления. |
| `menu`, `pos`, `label`, `flags` | Menu — назначение нового пункта; pos — индекс вставки, -1 добавляет в конец. Label — UTF-8 подпись либо NULL для разделителя; flags задаёт вид и состояние пункта. |

- [`ui\ClickTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L9595)

  Simulate a click on a tray entry.

  **Форма вызова:**

  ```lm2
  ui\sdl\ClickTrayEntry(entry := input_entry)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L443) · [SDL_tray.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_230a5b09d3b76da9).

- [`ui\InsertTrayEntryAt`](../../docs/core_catalog/bindings/ui.lm2#L9373)

  Insert a tray entry at a given position.

  **Результат:** the newly created entry, or NULL if pos is out of bounds.

  **Форма вызова:**

  ```lm2
  ui\sdl\InsertTrayEntryAt(menu := input_menu; pos := input_pos; label := input_label; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L284) · [SDL_tray.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_308f7972024f983d).

- [`ui\RemoveTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L9601)

  Removes a tray entry.

  **Форма вызова:**

  ```lm2
  ui\sdl\RemoveTrayEntry(entry := input_entry)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L269) · [SDL_tray.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa29e6af81bb8d3c).

- [`ui\UpdateTrays`](../../docs/core_catalog/bindings/ui.lm2#L9503)

  Update the trays.

  **Форма вызова:**

  ```lm2
  ui\sdl\UpdateTrays()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_tray.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L526) · [SDL_tray.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L536)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c1910ac07e6f653).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `icon`, `tooltip` | Изображение и подсказка нового значка в системном tray. |
| `tray`, `entry` | Tray владеет корневым menu, entry — создаваемым submenu. |

- [`ui\CreateTray`](../../docs/core_catalog/bindings/ui.lm2#L9305)

  Create an icon to be placed in the operating system's tray, or equivalent.

  **Результат:** The newly created system tray icon.

  **Форма вызова:**

  ```lm2
  ui\sdl\CreateTray(icon := input_icon; tooltip := input_tooltip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L99) · [SDL_tray.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a15d25fef74406e3).

- [`ui\CreateTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L9515)

  Create a menu for a system tray.

  **Результат:** the newly created menu.

  **Форма вызова:**

  ```lm2
  ui\sdl\CreateTrayMenu(tray := input_tray)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L153) · [SDL_tray.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_edf31518af32e891).

- [`ui\CreateTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L9572)

  Create a submenu for a system tray entry.

  **Результат:** the newly created menu.

  **Форма вызова:**

  ```lm2
  ui\sdl\CreateTraySubmenu(entry := input_entry)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L177) · [SDL_tray.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8a61631a186ff30).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Tray — значок системного tray; DestroyTray освобождает его вместе с принадлежащими ему menu и пунктами.

- [`ui\DestroyTray`](../../docs/core_catalog/bindings/ui.lm2#L9531)

  Destroys a tray object.

  **Форма вызова:**

  ```lm2
  ui\sdl\DestroyTray(tray := input_tray)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L455) · [SDL_tray.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3799887095b125bf).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `menu`, `entry`, `tray` | Объект, чьи подпись, состояние, родитель или вложенное menu запрашиваются. |
| `count` | Выходное число пунктов в массиве, возвращаемом GetTrayEntries. |

- [`ui\GetTrayEntries`](../../docs/core_catalog/bindings/ui.lm2#L9388)

  Returns a list of entries in the menu, in order.

  **Результат:** a NULL-terminated list of entries within the given menu. The
  pointer becomes invalid when any function that inserts or deletes
  entries in the menu is called.

  **Форма вызова:**

  ```lm2
  ui\sdl\GetTrayEntries(menu := input_menu; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L249) · [SDL_tray.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52d5000c1990d9ef).

- [`ui\GetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L9543)

  Gets whether or not an entry is checked.

  **Результат:** true if the entry is checked; false otherwise.

  **Форма вызова:**

  ```lm2
  ui\sdl\GetTrayEntryChecked(entry := input_entry)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L372) · [SDL_tray.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a2d477ff57362d6).

- [`ui\GetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L9550)

  Gets whether or not an entry is enabled.

  **Результат:** true if the entry is enabled; false otherwise.

  **Форма вызова:**

  ```lm2
  ui\sdl\GetTrayEntryEnabled(entry := input_entry)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L408) · [SDL_tray.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40961cf49c36b7c3).

- [`ui\GetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L9561)

  Gets the label of an entry.

  **Результат:** the label of the entry in UTF-8 encoding.

  **Форма вызова:**

  ```lm2
  ui\sdl\GetTrayEntryLabel(entry := input_entry)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L334) · [SDL_tray.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dca80692455025f).

- [`ui\GetTrayEntryParent`](../../docs/core_catalog/bindings/ui.lm2#L9579)

  Gets the menu containing a certain tray entry.

  **Результат:** the parent menu.

  **Форма вызова:**

  ```lm2
  ui\sdl\GetTrayEntryParent(entry := input_entry)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L471) · [SDL_tray.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17ab70f30e0d21c8).

- [`ui\GetTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L9522)

  Gets a previously created tray menu.

  **Результат:** the newly created menu.

  **Форма вызова:**

  ```lm2
  ui\sdl\GetTrayMenu(tray := input_tray)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L201) · [SDL_tray.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eb0e8ad859b8d7cb).

- [`ui\GetTrayMenuParentEntry`](../../docs/core_catalog/bindings/ui.lm2#L9624)

  Gets the entry for which the menu is a submenu, if the current menu is a submenu.

  **Результат:** the parent entry, or NULL if this menu is not a submenu.

  **Форма вызова:**

  ```lm2
  ui\sdl\GetTrayMenuParentEntry(menu := input_menu)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L486) · [SDL_tray.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ec22f6f28c236c1).

- [`ui\GetTrayMenuParentTray`](../../docs/core_catalog/bindings/ui.lm2#L9613)

  Gets the tray for which this menu is the first-level menu, if the current menu isn't a submenu.

  **Результат:** the parent tray, or NULL if this menu is a submenu.

  **Форма вызова:**

  ```lm2
  ui\sdl\GetTrayMenuParentTray(menu := input_menu)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L506) · [SDL_tray.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L524)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b669bef41cb8cf07).

- [`ui\GetTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L9586)

  Gets a previously created tray entry submenu.

  **Результат:** the newly created menu.

  **Форма вызова:**

  ```lm2
  ui\sdl\GetTraySubmenu(entry := input_entry)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L225) · [SDL_tray.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7490c721bb8c01b).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `entry`, `checked`, `enabled`, `label` | Entry — пункт tray menu; setters задают отметку checked, доступность enabled или подпись label. |
| `callback`, `userdata` | Обработчик выбора пункта и данные для его вызова. |
| `tray`, `icon`, `tooltip` | Tray — изменяемый значок; icon заменяет изображение, tooltip — текст подсказки. |

- [`ui\SetTrayEntryCallback`](../../docs/core_catalog/bindings/ui.lm2#L9319)

  Sets a callback to be invoked when the entry is selected.

  **Форма вызова:**

  ```lm2
  ui\sdl\SetTrayEntryCallback(entry := input_entry; callback := input_callback; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L425) · [SDL_tray.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L441)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d14e02d37a6d4bb7).

- [`ui\SetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L9331)

  Sets whether or not an entry is checked.

  **Форма вызова:**

  ```lm2
  ui\sdl\SetTrayEntryChecked(entry := input_entry; checked := input_checked)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L353) · [SDL_tray.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_389d3166311dabee).

- [`ui\SetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L9342)

  Sets whether or not an entry is enabled.

  **Форма вызова:**

  ```lm2
  ui\sdl\SetTrayEntryEnabled(entry := input_entry; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L391) · [SDL_tray.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f4937470efccb31).

- [`ui\SetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L9354)

  Sets the label of an entry.

  **Форма вызова:**

  ```lm2
  ui\sdl\SetTrayEntryLabel(entry := input_entry; label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L312) · [SDL_tray.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee54994fe95c8c01).

- [`ui\SetTrayIcon`](../../docs/core_catalog/bindings/ui.lm2#L9412)

  Updates the system tray icon's icon.

  **Форма вызова:**

  ```lm2
  ui\sdl\SetTrayIcon(tray := input_tray; icon := input_icon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L123) · [SDL_tray.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_18d42047e0c17b7c).

- [`ui\SetTrayTooltip`](../../docs/core_catalog/bindings/ui.lm2#L9400)

  Updates the system tray icon's tooltip.

  **Форма вызова:**

  ```lm2
  ui\sdl\SetTrayTooltip(tray := input_tray; tooltip := input_tooltip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_tray.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L138) · [SDL_tray.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80281af0ef82c1a7).

[Все группы операторов](../operators.ru.md)
