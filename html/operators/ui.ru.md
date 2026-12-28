# Пользовательский интерфейс

Пользовательский интерфейс — библиотеки microui, Nuklear, SDL 3 и tinyfiledialogs.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `ui`.

Интерфейс собирается из окон, размещения и элементов управления. В каждом кадре передают события ввода, строят нужные элементы и получают команды рисования; диалоги и буфер обмена связывают интерфейс с окружением пользователя.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| tinyfiledialogs | [Справка](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L13392) | Системные диалоги сообщений, выбора файла, папки и цвета. |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L8) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L899) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L10079) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Связанные группы

- [Терминал](ui-terminal.ru.md) — `ui.terminal`.
- [Окна](ui-window.ru.md) — `ui.window`.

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

- [`ui.GetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10836)

  Получите текущий обработчик утверждений.

  **Результат:** SDL_AssertionHandler, который вызывается, когда срабатывает утверждение.

  **Форма вызова [`SDL_GetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10836):**

  ```lm2
  ui.sdl\GetAssertionHandler(input_puserdata)
  ```

  <a id="worked-capi_73664eb88905c6fc"></a>
  **Пример на LMX · `SDL_GetAssertionHandler`**

  Соберём входные данные для `GetAssertionHandler` в одном описании метода.

  ```lm2
  ReadGetAssertionHandler:
      puserdata :@@
      return: ui.sdl\SDL_AssertionHandler
      run:
          return: ui.sdl\GetAssertionHandler(puserdata)
  ```

  При вызове `run` получим значение типа `SDL_AssertionHandler`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это возвращает pointer function, которая вызывается при срабатывании утверждения. Это либо значение, последнее переданное в SDL_SetAssertionHandler(), либо, если function, указанная приложением, не установлена, это эквивалентно вызову SDL_GetDefaultAssertionHandler().

  parameter `puserdata` является pointer на void*, который будет хранить pointer "userdata", переданный в SDL_SetAssertionHandler(). Для обработчика по умолчанию это значение всегда будет NULL. Если вас не интересуют эти данные, можно безопасно передать этой function pointer NULL, чтобы игнорировать ее.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetAssertionHandler

  </details>

  **Реализация C:** [SDL_assert.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=ru#line-435)

  Источник: [SDL_assert.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-627) · [LMX adapter: ui.lm2:10828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10828) · [SDL_assert.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-650) · [LMX adapter: ui.lm2:10828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10828)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73664eb88905c6fc).

  <a id="reading-method-capi_73664eb88905c6fc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.GetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L10688)

  Получите список всех ошибок утверждений.

  **Результат:** список всех неудачных утверждений или NULL, если список пуст. Эта memory не должна изменяться или освобождаться приложением. Этот pointer остается действительным до следующего вызова SDL_Quit() или SDL_ResetAssertionReport().

  **Форма вызова [`SDL_GetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L10688):**

  ```lm2
  ui.sdl\GetAssertionReport()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function получает все утверждения, вызванные с момента последнего вызова SDL_ResetAssertionReport() или запуска программы.

  Правильный способ проверки этих данных выглядит примерно так:

  ```c
  const SDL_AssertData *item = SDL_GetAssertionReport();
  while (item) {
  printf("'%s', %s (%s:%d), triggered %u times, always ignore: %s.\\n",
  item->condition, item->function, item->filename,
  item->linenum, item->trigger_count,
  item->always_ignore ? "yes" : "no");
  item = item->next;
  }
  ```

  thread-safe: эта function не является thread-safe. Другие thread, одновременно вызывающие SDL_ResetAssertionReport(), могут сделать возвращаемый pointer недействительным.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ResetAssertionReport

  </details>

  **Реализация C:** [SDL_assert.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=ru#line-411)

  Источник: [SDL_assert.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-652) · [LMX adapter: ui.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10679) · [SDL_assert.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-684) · [LMX adapter: ui.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10679)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_544d63b3f2934987).

  <a id="reading-method-capi_544d63b3f2934987"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.GetDefaultAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10622)

  Получите обработчик утверждений по умолчанию.

  **Результат:** SDL_AssertionHandler по умолчанию, который вызывается при срабатывании утверждения.

  **Форма вызова [`SDL_GetDefaultAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10622):**

  ```lm2
  ui.sdl\GetDefaultAssertionHandler()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это возвращает function pointer, которая вызывается по умолчанию при срабатывании утверждения. Это внутренняя function, предоставляемая SDL, которая используется для утверждений, когда SDL_SetAssertionHandler() не использовался для предоставления другой function.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAssertionHandler

  </details>

  **Реализация C:** [SDL_assert.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=ru#line-430)

  Источник: [SDL_assert.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-608) · [LMX adapter: ui.lm2:10615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10615) · [SDL_assert.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-625) · [LMX adapter: ui.lm2:10615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10615)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ccf9af9e3080c93).

  <a id="reading-method-capi_3ccf9af9e3080c93"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.GetPlatform`](../../docs/core_catalog/bindings/ui.lm2#L10633)

  Получите название платформы.

  **Результат:** название платформы. Если правильное имя платформы недоступно, возвращает string, начинающуюся с текста "Unknown".

  **Форма вызова [`SDL_GetPlatform`](../../docs/core_catalog/bindings/ui.lm2#L10633):**

  ```lm2
  ui.sdl\GetPlatform()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот имена, возвращаемые для некоторых (но не всех) поддерживаемых платформ:

  - "Windows"
  - "macOS"
  - "Linux"
  - "iOS"
  - "Android"

  Получить название платформы

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-761)

  Источник: [SDL.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-760) · [SDL_platform.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_platform.h&lang=ru#line-40) · [LMX adapter: ui.lm2:10625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10625)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3160bae6e7be0a26).

  <a id="reading-method-capi_3160bae6e7be0a26"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_get_id`](../../docs/core_catalog/bindings/ui.lm2#L205)

  **Форма вызова [`mu_get_id`](../../docs/core_catalog/bindings/ui.lm2#L205):**

  ```lm2
  ui.microui\mu_get_id(input_ctx input_data input_size)
  ```

  **Реализация C:** [microui.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-230)

  Источник: [microui.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-224) · [LMX adapter: ui.lm2:196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-196) · [microui.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-224) · [LMX adapter: ui.lm2:196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-196)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_e77b5d299ed23b20).

  <a id="reading-method-capi_e77b5d299ed23b20"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_pool_get`](../../docs/core_catalog/bindings/ui.lm2#L548)

  **Форма вызова [`mu_pool_get`](../../docs/core_catalog/bindings/ui.lm2#L548):**

  ```lm2
  ui.microui\mu_pool_get(input_ctx input_items input_len input_id)
  ```

  **Реализация C:** [microui.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-361)

  Источник: [microui.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-236) · [LMX adapter: ui.lm2:537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-537) · [microui.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-236) · [LMX adapter: ui.lm2:537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-537)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_8ba51ec2cbb04ab7).

  <a id="reading-method-capi_8ba51ec2cbb04ab7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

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

- [`ui.OpenURL`](../../docs/core_catalog/bindings/ui.lm2#L10299)

  Откройте URL/URI  в браузере или другом подходящем внешнем приложении.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_OpenURL`](../../docs/core_catalog/bindings/ui.lm2#L10299):**

  ```lm2
  ui.sdl\OpenURL(input_url)
  ```

  <a id="worked-capi_b3a20e04451eefcd"></a>
  **Пример на LMX · `SDL_OpenURL`**

  Сохраним ответ `OpenURL` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool ui.sdl\OpenURL(url)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Откройте URL в отдельном системном приложении. То, как это работает, будет сильно различаться в зависимости от платформы. Это, вероятно, запустит то, что имеет смысл для обработки определенного протокола URL (веб-браузер для `http://` и т. д.), но также может запускать файловые менеджеры для каталогов и других вещей.

  То, что происходит, когда вы открываете URL, также сильно различается: ваше игровое окно может потерять фокус (и может потерять фокус, а может и не потерять, если ваша игра была в полноэкранном режиме или захватывала ввод в тот момент). На мобильных устройствах ваше приложение, скорее всего, перейдет в фоновый режим или ваш процесс может быть приостановлен. Любая данная платформа может обрабатывать или не обрабатывать данный URL.

  Если это не реализовано (или просто недоступно) для платформы, произойдет ошибка. Успешный результат не означает, что URL загружен, просто мы запустили _something_ для его обработки (или, по крайней мере, верим, что сделали это).

  Все это к тому, что эта function может быть полезной, но вам обязательно следует протестировать ее на каждой целевой платформе.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_url.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmisc%2FSDL_url.c&lang=ru#line-25)

  Источник: [SDL_misc.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_misc.h&lang=ru#line-41) · [LMX adapter: ui.lm2:10292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10292) · [SDL_misc.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_misc.h&lang=ru#line-72) · [LMX adapter: ui.lm2:10292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3a20e04451eefcd).

  <a id="reading-method-capi_b3a20e04451eefcd"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.ReportAssertion`](../../docs/core_catalog/bindings/ui.lm2#L10474)

  Никогда не звоните сюда напрямую.

  **Результат:** утверждать состояние.

  **Форма вызова [`SDL_ReportAssertion`](../../docs/core_catalog/bindings/ui.lm2#L10474):**

  ```lm2
  ui.sdl\ReportAssertion(input_data input_func input_file input_line)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вместо этого используйте макросы SDL_assert.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_assert.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=ru#line-317)

  Источник: [SDL_assert.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-348) · [LMX adapter: ui.lm2:10462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10462) · [SDL_assert.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-363) · [LMX adapter: ui.lm2:10462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10462)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c59cc7769ad5c05).

  <a id="reading-method-capi_8c59cc7769ad5c05"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_next_command`](../../docs/core_catalog/bindings/ui.lm2#L608)

  **Форма вызова [`mu_next_command`](../../docs/core_catalog/bindings/ui.lm2#L608):**

  ```lm2
  ui.microui\mu_next_command(input_ctx input_cmd)
  ```

  **Реализация C:** [microui.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-437)

  Источник: [microui.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-248) · [LMX adapter: ui.lm2:601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-601) · [microui.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-248) · [LMX adapter: ui.lm2:601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-601)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_9f68b93aeeb0db4e).

  <a id="reading-method-capi_9f68b93aeeb0db4e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_pool_update`](../../docs/core_catalog/bindings/ui.lm2#L532)

  **Форма вызова [`mu_pool_update`](../../docs/core_catalog/bindings/ui.lm2#L532):**

  ```lm2
  ui.microui\mu_pool_update(input_ctx input_items input_idx)
  ```

  **Реализация C:** [microui.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-371)

  Источник: [microui.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-237) · [LMX adapter: ui.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-524) · [microui.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-237) · [LMX adapter: ui.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-524)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_0345c61b95e44f04).

  <a id="reading-method-capi_0345c61b95e44f04"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_pop_id`](../../docs/core_catalog/bindings/ui.lm2#L690)

  **Форма вызова [`mu_pop_id`](../../docs/core_catalog/bindings/ui.lm2#L690):**

  ```lm2
  ui.microui\mu_pop_id(input_ctx)
  ```

  **Реализация C:** [microui.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-244)

  Источник: [microui.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-226) · [LMX adapter: ui.lm2:636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-636)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_2b3284adfe27f1ea).

  <a id="reading-method-capi_2b3284adfe27f1ea"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_push_command`](../../docs/core_catalog/bindings/ui.lm2#L284)

  ========================================================================= * список команд *=========================================================================

  **Форма вызова [`mu_push_command`](../../docs/core_catalog/bindings/ui.lm2#L284):**

  ```lm2
  ui.microui\mu_push_command(input_ctx input_type input_size)
  ```

  **Реализация C:** [microui.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-427)

  Источник: [microui.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-423) · [microui.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-247) · [LMX adapter: ui.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-274)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_07cc2a8d0a5d8757).

  <a id="reading-method-capi_07cc2a8d0a5d8757"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_push_id`](../../docs/core_catalog/bindings/ui.lm2#L217)

  **Форма вызова [`mu_push_id`](../../docs/core_catalog/bindings/ui.lm2#L217):**

  ```lm2
  ui.microui\mu_push_id(input_ctx input_data input_size)
  ```

  **Реализация C:** [microui.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-239)

  Источник: [microui.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-225) · [LMX adapter: ui.lm2:209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-209) · [microui.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-225) · [LMX adapter: ui.lm2:209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-209)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_7665d6b05cc96eb8).

  <a id="reading-method-capi_7665d6b05cc96eb8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_vec2`](../../docs/core_catalog/bindings/ui.lm2#L30)

  **Форма вызова [`mu_vec2`](../../docs/core_catalog/bindings/ui.lm2#L30):**

  ```lm2
  ui.microui\mu_vec2(input_x input_y)
  ```

  **Реализация C:** [microui.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-76)

  Источник: [microui.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-216) · [LMX adapter: ui.lm2:24](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-24) · [microui.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-216) · [LMX adapter: ui.lm2:24](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_1b7eb576f0330764).

  <a id="reading-method-capi_1b7eb576f0330764"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk__next`](../../docs/core_catalog/bindings/ui.lm2#L5676)

  Возвращает pointer команды рисования, указывающий на следующую команду в списке команд рисования.

  **Результат:** pointer команды рисования, указывающий на следующую команду в списке команд рисования

  **Форма вызова [`nk__next`](../../docs/core_catalog/bindings/ui.lm2#L5676):**

  ```lm2
  ui.nuklear\nk__next(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  const struct nk_command* nk__next(struct nk_context*, const struct nk_command*);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:19924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19924) · [LMX adapter: ui.lm2:5665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5665)

  Источник: [nuklear.h:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1241) · [LMX adapter: ui.lm2:5665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5665) · [nuklear.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1254) · [LMX adapter: ui.lm2:5665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5665)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e1d2945d4acfb543).

  <a id="reading-method-capi_e1d2945d4acfb543"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_buffer_clear`](../../docs/core_catalog/bindings/ui.lm2#L7876)

  **Форма вызова [`nk_buffer_clear`](../../docs/core_catalog/bindings/ui.lm2#L7876):**

  ```lm2
  ui.nuklear\nk_buffer_clear(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:8792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8792) · [LMX adapter: ui.lm2:7871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7871)

  Источник: [nuklear.h:4466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4466) · [LMX adapter: ui.lm2:7871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7871) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [LMX adapter: ui.lm2:7871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7871)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e76474596bd4cfc3).

  <a id="reading-method-capi_e76474596bd4cfc3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_buffer_info`](../../docs/core_catalog/bindings/ui.lm2#L7058)

  **Форма вызова [`nk_buffer_info`](../../docs/core_catalog/bindings/ui.lm2#L7058):**

  ```lm2
  ui.nuklear\nk_buffer_info(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:8812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8812) · [LMX adapter: ui.lm2:7051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7051)

  Источник: [nuklear.h:4462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4462) · [LMX adapter: ui.lm2:7051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7051) · [nuklear.h:4462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4462) · [LMX adapter: ui.lm2:7051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7051)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_99edc7a4026c9623).

  <a id="reading-method-capi_99edc7a4026c9623"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_buffer_mark`](../../docs/core_catalog/bindings/ui.lm2#L2394)

  **Форма вызова [`nk_buffer_mark`](../../docs/core_catalog/bindings/ui.lm2#L2394):**

  ```lm2
  ui.nuklear\nk_buffer_mark(input_arg1 input_type)
  ```

  **Реализация в заголовке:** [nuklear.h:8761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8761) · [LMX adapter: ui.lm2:2387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2387)

  Источник: [nuklear.h:4464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4464) · [LMX adapter: ui.lm2:2387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2387) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [LMX adapter: ui.lm2:2387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2387)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_89300d788921dd2e).

  <a id="reading-method-capi_89300d788921dd2e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_buffer_memory`](../../docs/core_catalog/bindings/ui.lm2#L7867)

  **Форма вызова [`nk_buffer_memory`](../../docs/core_catalog/bindings/ui.lm2#L7867):**

  ```lm2
  ui.nuklear\nk_buffer_memory(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:8824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8824) · [LMX adapter: ui.lm2:7861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7861)

  Источник: [nuklear.h:4468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4468) · [LMX adapter: ui.lm2:7861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7861) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [LMX adapter: ui.lm2:7861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7861)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_13e4844b579162fe).

  <a id="reading-method-capi_13e4844b579162fe"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_buffer_memory_const`](../../docs/core_catalog/bindings/ui.lm2#L7569)

  **Форма вызова [`nk_buffer_memory_const`](../../docs/core_catalog/bindings/ui.lm2#L7569):**

  ```lm2
  ui.nuklear\nk_buffer_memory_const(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:8831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8831) · [LMX adapter: ui.lm2:7563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7563)

  Источник: [nuklear.h:4469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4469) · [LMX adapter: ui.lm2:7563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7563) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [LMX adapter: ui.lm2:7563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7563)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_64ee602cbaa3f5d6).

  <a id="reading-method-capi_64ee602cbaa3f5d6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_buffer_push`](../../docs/core_catalog/bindings/ui.lm2#L2418)

  **Форма вызова [`nk_buffer_push`](../../docs/core_catalog/bindings/ui.lm2#L2418):**

  ```lm2
  ui.nuklear\nk_buffer_push(input_arg1 input_type input_memory input_size input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:8753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8753) · [LMX adapter: ui.lm2:2406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2406)

  Источник: [nuklear.h:4463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4463) · [LMX adapter: ui.lm2:2406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2406) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [LMX adapter: ui.lm2:2406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2406)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fea6a344238ea4a7).

  <a id="reading-method-capi_fea6a344238ea4a7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_buffer_total`](../../docs/core_catalog/bindings/ui.lm2#L7579)

  **Форма вызова [`nk_buffer_total`](../../docs/core_catalog/bindings/ui.lm2#L7579):**

  ```lm2
  ui.nuklear\nk_buffer_total(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:8838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8838) · [LMX adapter: ui.lm2:7573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7573)

  Источник: [nuklear.h:4470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4470) · [LMX adapter: ui.lm2:7573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7573) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [LMX adapter: ui.lm2:7573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7573)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e0d237b60e208c44).

  <a id="reading-method-capi_e0d237b60e208c44"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_clear`](../../docs/core_catalog/bindings/ui.lm2#L7962)

  Сбрасывает состояние context в конце frame.

  **Форма вызова [`nk_clear`](../../docs/core_catalog/bindings/ui.lm2#L7962):**

  ```lm2
  ui.nuklear\nk_clear(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В основном это включает в себя задачи garbage collector, такие как удаление окон или таблиц, которые не вызываются и, следовательно, больше не используются.

  ```c
  void nk_clear(struct nk_context *ctx);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:19702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19702) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-667) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [nuklear.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-680) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_51d1989995c3a660).

  <a id="reading-method-capi_51d1989995c3a660"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_convert`](../../docs/core_catalog/bindings/ui.lm2#L6031)

  Преобразует все внутренние команды рисования в команды рисования vertex и заполняет три buffer vertex, командами рисования vertex и index vertex.

  **Результат:** один из error code перечисления nk_convert_result

  parameter | Описание
  --------------------------------|----------------------------------------------------------- NK_CONVERT_SUCCESS | Сигнализирует об успешной команде рисования для преобразования vertex buffer NK_CONVERT_INVALID_PARAM | При вызове function NK_CONVERT_COMMAND_BUFFER_FULL был передан недопустимый argument | Предоставленный buffer для хранения команд рисования заполнен или не удалось выделить дополнительную memory NK_CONVERT_VERTEX_BUFFER_FULL | Предоставленный buffer для хранения vertex заполнен или не удалось выделить дополнительную memory NK_CONVERT_ELEMENT_BUFFER_FULL | Предоставленный buffer для хранения index заполнен или не удалось выделить дополнительную memory.

  **Форма вызова [`nk_convert`](../../docs/core_catalog/bindings/ui.lm2#L6031):**

  ```lm2
  ui.nuklear\nk_convert(input_arg1 input_cmds input_vertices input_elements input_arg5)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  format vertex, а также некоторые другие значения конфигурации необходимо настроить, заполнив структуру `nk_convert_config`.

  ```c
  nk_flags nk_convert(struct nk_context *ctx, struct nk_buffer *cmds,
  struct nk_buffer *vertices, struct nk_buffer *elements, const struct nk_convert_config*);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:11031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-11031) · [LMX adapter: ui.lm2:6006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6006)

  Источник: [nuklear.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1270) · [LMX adapter: ui.lm2:6006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6006) · [nuklear.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1299) · [LMX adapter: ui.lm2:6006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6006)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1b1696673d6f64fd).

  <a id="reading-method-capi_1b1696673d6f64fd"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_handle_id`](../../docs/core_catalog/bindings/ui.lm2#L1181)

  **Форма вызова [`nk_handle_id`](../../docs/core_catalog/bindings/ui.lm2#L1181):**

  ```lm2
  ui.nuklear\nk_handle_id(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:24625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24625) · [LMX adapter: ui.lm2:1176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1176)

  Источник: [nuklear.h:4022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4022) · [LMX adapter: ui.lm2:1176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1176) · [nuklear.h:4022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4022) · [LMX adapter: ui.lm2:1176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1176)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ac516eef22e79533).

  <a id="reading-method-capi_ac516eef22e79533"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_handle_ptr`](../../docs/core_catalog/bindings/ui.lm2#L7512)

  **Форма вызова [`nk_handle_ptr`](../../docs/core_catalog/bindings/ui.lm2#L7512):**

  ```lm2
  ui.nuklear\nk_handle_ptr(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:24618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24618) · [LMX adapter: ui.lm2:7507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7507)

  Источник: [nuklear.h:4021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4021) · [LMX adapter: ui.lm2:7507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7507) · [nuklear.h:4021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4021) · [LMX adapter: ui.lm2:7507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7507)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e63e7ddb46512735).

  <a id="reading-method-capi_e63e7ddb46512735"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_murmur_hash`](../../docs/core_catalog/bindings/ui.lm2#L1391)

  **Форма вызова [`nk_murmur_hash`](../../docs/core_catalog/bindings/ui.lm2#L1391):**

  ```lm2
  ui.nuklear\nk_murmur_hash(input_key input_len input_seed)
  ```

  **Реализация в заголовке:** [nuklear.h:7788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7788) · [LMX adapter: ui.lm2:1382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1382)

  Источник: [nuklear.h:4047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4047) · [LMX adapter: ui.lm2:1382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1382) · [nuklear.h:4047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4047) · [LMX adapter: ui.lm2:1382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1382)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ab616455116cd9c1).

  <a id="reading-method-capi_ab616455116cd9c1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_vec2`](../../docs/core_catalog/bindings/ui.lm2#L1159)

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

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_vec2`](../../docs/core_catalog/bindings/ui.lm2#L1159):**

  ```lm2
  ui.nuklear\nk_vec2(input_x input_y)
  ```

  **Реализация в заголовке:** [nuklear.h:6792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6792) · [LMX adapter: ui.lm2:1153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1153)

  Источник: [nuklear.h:4050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4050) · [LMX adapter: ui.lm2:1153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1153) · [canvas.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b428487a7d4e1d0f).

  <a id="reading-method-capi_b428487a7d4e1d0f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_vec2i`](../../docs/core_catalog/bindings/ui.lm2#L1246)

  **Форма вызова [`nk_vec2i`](../../docs/core_catalog/bindings/ui.lm2#L1246):**

  ```lm2
  ui.nuklear\nk_vec2i(input_x input_y)
  ```

  **Реализация в заголовке:** [nuklear.h:6799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6799) · [LMX adapter: ui.lm2:1240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1240)

  Источник: [nuklear.h:4051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4051) · [LMX adapter: ui.lm2:1240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1240) · [nuklear.h:4051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4051) · [LMX adapter: ui.lm2:1240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1240)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_26d1a063be19cc6d).

  <a id="reading-method-capi_26d1a063be19cc6d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_vec2iv`](../../docs/core_catalog/bindings/ui.lm2#L1062)

  **Форма вызова [`nk_vec2iv`](../../docs/core_catalog/bindings/ui.lm2#L1062):**

  ```lm2
  ui.nuklear\nk_vec2iv(input_xy)
  ```

  **Реализация в заголовке:** [nuklear.h:6812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6812) · [LMX adapter: ui.lm2:1057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1057)

  Источник: [nuklear.h:4053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4053) · [LMX adapter: ui.lm2:1057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1057) · [nuklear.h:4053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4053) · [LMX adapter: ui.lm2:1057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1057)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fa456cd26b908126).

  <a id="reading-method-capi_fa456cd26b908126"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_vec2v`](../../docs/core_catalog/bindings/ui.lm2#L1007)

  **Форма вызова [`nk_vec2v`](../../docs/core_catalog/bindings/ui.lm2#L1007):**

  ```lm2
  ui.nuklear\nk_vec2v(input_xy)
  ```

  **Реализация в заголовке:** [nuklear.h:6807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6807) · [LMX adapter: ui.lm2:1002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1002)

  Источник: [nuklear.h:4052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4052) · [LMX adapter: ui.lm2:1002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1002) · [nuklear.h:4052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4052) · [LMX adapter: ui.lm2:1002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1002)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_90960ed95cbdea23).

  <a id="reading-method-capi_90960ed95cbdea23"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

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

- [`ui.ResetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L10696)

  Очистите список всех ошибок утверждений.

  **Форма вызова [`SDL_ResetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L10696):**

  ```lm2
  ui.sdl\ResetAssertionReport()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function очистит список всех утверждений, сработавших до этого момента. Сразу после этого вызова SDL_GetAssertionReport не вернет никаких элементов. Кроме того, все ранее активированные утверждения будут сброшены до trigger_count, равного нулю, а их состояние always_ignore будет ложным.

  thread-safe: эта function не является thread-safe. Другие thread, запускающие утверждение или одновременно вызывающие эту function, могут вызвать утечки memory или сбои.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAssertionReport

  </details>

  **Реализация C:** [SDL_assert.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=ru#line-416)

  Источник: [SDL_assert.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-686) · [LMX adapter: ui.lm2:10691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10691) · [SDL_assert.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-702) · [LMX adapter: ui.lm2:10691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10691)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86308883e385fc95).

  <a id="reading-method-capi_86308883e385fc95"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_init`](../../docs/core_catalog/bindings/ui.lm2#L670)

  **Форма вызова [`mu_init`](../../docs/core_catalog/bindings/ui.lm2#L670):**

  ```lm2
  ui.microui\mu_init(input_ctx)
  ```

  **Реализация C:** [microui.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-130)

  Источник: [microui.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-220) · [LMX adapter: ui.lm2:636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-636)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_1369b8d08ade99f6).

  <a id="reading-method-capi_1369b8d08ade99f6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

  <a id="scenario-more_systems_microui_input"></a>
  **Накопить текст и состояние клавиш для интерфейса**

  Передадим MicroUI две порции текста и нажатия Shift и Ctrl. Текстовый ввод и удерживаемые клавиши хранятся раздельно.

  ```lm3
  include: "../bindings/ui.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/graphics_microui.lm2"

  MoreSystemsMicrouiInput:
      return: int
      run:
          context :ui.microui\mu_Context
          ui.microui\mu_init(@context)
          ui.microui\mu_input_text(@context "hel")
          ui.microui\mu_input_text(@context "lo")
          ui.microui\mu_input_keydown(@context graphics_microui.MU_KEY_SHIFT())
          ui.microui\mu_input_keydown(@context graphics_microui.MU_KEY_CTRL())
          ui.microui\mu_input_keyup(@context graphics_microui.MU_KEY_SHIFT())
          standard.assert(standard.strcmp(context\input_text "hello") = 0)
          standard.assert(context\key_down = graphics_microui.MU_KEY_CTRL())
          standard.assert(context\key_pressed = (graphics_microui.MU_KEY_SHIFT() | graphics_microui.MU_KEY_CTRL()))
          standard.puts("MicroUI: hello; Ctrl held; Shift released")
          return: 0
  ```

  Текст складывается в «hello». Отпускание Shift оставляет Ctrl нажатым; отдельная маска нажатий сохраняет оба события.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_microui_input.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_microui_input.lm3&lang=ru&ref=main#line-1)

- [`ui.mu_pool_init`](../../docs/core_catalog/bindings/ui.lm2#L558)

  ========================================================================= * пул *=========================================================================

  **Форма вызова [`mu_pool_init`](../../docs/core_catalog/bindings/ui.lm2#L558):**

  ```lm2
  ui.microui\mu_pool_init(input_ctx input_items input_len input_id)
  ```

  **Реализация C:** [microui.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-346)

  Источник: [microui.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-342) · [microui.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-235) · [LMX adapter: ui.lm2:537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-537)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_6e65f834d74a240c).

  <a id="reading-method-capi_6e65f834d74a240c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_buffer_init`](../../docs/core_catalog/bindings/ui.lm2#L2447)

  **Форма вызова [`nk_buffer_init`](../../docs/core_catalog/bindings/ui.lm2#L2447):**

  ```lm2
  ui.nuklear\nk_buffer_init(input_arg1 input_arg2 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:8602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8602) · [LMX adapter: ui.lm2:2437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2437)

  Источник: [nuklear.h:4460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4460) · [LMX adapter: ui.lm2:2437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2437) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [LMX adapter: ui.lm2:2437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2437)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_02a7b11c0ca4fdf3).

  <a id="reading-method-capi_02a7b11c0ca4fdf3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_buffer_init_default`](../../docs/core_catalog/bindings/ui.lm2#L7888)

  **Форма вызова [`nk_buffer_init_default`](../../docs/core_catalog/bindings/ui.lm2#L7888):**

  ```lm2
  ui.nuklear\nk_buffer_init_default(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:8591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8591) · [LMX adapter: ui.lm2:7871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7871)

  Источник: [nuklear.h:4458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4458) · [LMX adapter: ui.lm2:7871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7871) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [LMX adapter: ui.lm2:7871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7871)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5896db6b37bc2a1c).

  <a id="reading-method-capi_5896db6b37bc2a1c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_buffer_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L2432)

  **Форма вызова [`nk_buffer_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L2432):**

  ```lm2
  ui.nuklear\nk_buffer_init_fixed(input_arg1 input_memory input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:8619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8619) · [LMX adapter: ui.lm2:2423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2423)

  Источник: [nuklear.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4461) · [LMX adapter: ui.lm2:2423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2423) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [LMX adapter: ui.lm2:2423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2423)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_46ccd7f699686cfc).

  <a id="reading-method-capi_46ccd7f699686cfc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_buffer_reset`](../../docs/core_catalog/bindings/ui.lm2#L2401)

  **Форма вызова [`nk_buffer_reset`](../../docs/core_catalog/bindings/ui.lm2#L2401):**

  ```lm2
  ui.nuklear\nk_buffer_reset(input_arg1 input_type)
  ```

  **Реализация в заголовке:** [nuklear.h:8771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8771) · [LMX adapter: ui.lm2:2387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2387)

  Источник: [nuklear.h:4465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4465) · [LMX adapter: ui.lm2:2387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2387) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [LMX adapter: ui.lm2:2387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2387)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_73b1e58aecc9daae).

  <a id="reading-method-capi_73b1e58aecc9daae"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_init`](../../docs/core_catalog/bindings/ui.lm2#L5647)

  # nk_init Инициализирует структуру `nk_context` с callback memory allocation, из которых nuklear может выделить memory. Используется внутри `nk_init_default` и обеспечивает интерфейс распределения кухонной мойки для nuklear. Может быть полезно для таких случаев, как мониторинг потребления memory.

  **Результат:** либо `false(0)` в случае неудачи, либо `true(1)` в случае успеха.

  **Форма вызова [`nk_init`](../../docs/core_catalog/bindings/ui.lm2#L5647):**

  ```lm2
  ui.nuklear\nk_init(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  nk_bool nk_init(struct nk_context *ctx, const struct nk_allocator *alloc, const struct nk_user_font *font);
  ```

  parameter | Описание
  ------------|---------------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:19658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19658) · [LMX adapter: ui.lm2:5633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5633)

  Источник: [nuklear.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-627) · [LMX adapter: ui.lm2:5633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5633) · [nuklear.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-645) · [LMX adapter: ui.lm2:5633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5633)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_49f6b38ad3558d85).

  <a id="reading-method-capi_49f6b38ad3558d85"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L6001)

  Инициализирует структуру `nk_context` из двух разных фиксированных или растущих buffer.

  **Результат:** либо `false(0)` в случае неудачи, либо `true(1)` в случае успеха.

  **Форма вызова [`nk_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L6001):**

  ```lm2
  ui.nuklear\nk_init_custom(input_arg1 input_cmds input_pool input_arg4)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Первый buffer предназначен для размещения команд рисования, а второй buffer используется для размещения окон, панелей и таблиц состояний.

  ```c
  nk_bool nk_init_custom(struct nk_context *ctx, struct nk_buffer *cmds, struct nk_buffer *pool, const struct nk_user_font *font);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:19637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19637) · [LMX adapter: ui.lm2:5986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5986)

  Источник: [nuklear.h:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-647) · [LMX adapter: ui.lm2:5986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5986) · [nuklear.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-665) · [LMX adapter: ui.lm2:5986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5986)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0d577a8be5aa08e0).

  <a id="reading-method-capi_0d577a8be5aa08e0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_init_default`](../../docs/core_catalog/bindings/ui.lm2#L5892)

  # nk_init_default Инициализирует структуру `nk_context` с помощью allocator стандартной библиотеки по умолчанию. Следует использовать, если вы не хотите возиться с управлением memory в nuklear.

  **Результат:** либо `false(0)` в случае неудачи, либо `true(1)` в случае успеха.

  **Форма вызова [`nk_init_default`](../../docs/core_catalog/bindings/ui.lm2#L5892):**

  ```lm2
  ui.nuklear\nk_init_default(input_arg1 input_arg2)
  ```

  <a id="worked-capi_24bfb7f80e50d418"></a>
  **Пример на LMX · `nk_init_default`**

  Сохраним ответ `nk_init_default` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :ui.nuklear\nk_bool ui.nuklear\nk_init_default(inputStructNkContext1 inputStructNkUserFont2)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  nk_bool nk_init_default(struct nk_context *ctx, const struct nk_user_font *font);
  ```

  parameter | Описание
  ------------|---------------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:19616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19616) · [LMX adapter: ui.lm2:5881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5881)

  Источник: [nuklear.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-584) · [LMX adapter: ui.lm2:5881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5881) · [nuklear.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-600) · [LMX adapter: ui.lm2:5881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5881)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_24bfb7f80e50d418).

  <a id="reading-method-capi_24bfb7f80e50d418"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L5628)

  # nk_init_fixed Инициализирует структуру `nk_context` из одного блока memory фиксированного размера. Следует использовать, если вы хотите получить полный контроль над управлением memory nuklear. Особенно рекомендуется для систем с небольшим объемом memory или систем с виртуальной memory. В последнем случае вы можете просто выделить, например, 16 МБ виртуальной memory, и фактически будет выделен только необходимый объем memory.

  **Результат:** либо `false(0)` в случае неудачи, либо `true(1)` в случае успеха.

  **Форма вызова [`nk_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L5628):**

  ```lm2
  ui.nuklear\nk_init_fixed(input_arg1 input_memory input_size input_arg4)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  nk_bool nk_init_fixed(struct nk_context *ctx, void *memory, nk_size size, const struct nk_user_font *font);
  ```

  предупреждение: убедитесь, что переданный блок memory правильно выровнен для `nk_draw_commands`.

  parameter | Описание
  ------------|--------------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:19626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19626) · [LMX adapter: ui.lm2:5611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5611)

  Источник: [nuklear.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-602) · [LMX adapter: ui.lm2:5611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5611) · [nuklear.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-625) · [LMX adapter: ui.lm2:5611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5611)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_08f70698b1f2d195).

  <a id="reading-method-capi_08f70698b1f2d195"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `handler`, `userdata` | SDL получает новый обработчик проверок и данные, которые будет передавать ему. |
| `arg1` (`ctx`), `handle` | Nk_set_user_data сохраняет handle в контексте Nuklear для последующих команд отрисовки. |

- [`ui.SetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10312)

  Установите определяемый приложением обработчик утверждений.

  **Форма вызова [`SDL_SetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10312):**

  ```lm2
  ui.sdl\SetAssertionHandler(input_handler input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function позволяет приложению отображать собственное утверждение UI и/или принудительно реагировать на сбой утверждения. Если приложение не обеспечивает этого, SDL попытается поступить правильно, отобразив системное диалоговое окно GUI и, возможно, свернув все полноэкранные окна.

  Этот callback может срабатывать из любого thread, но он выполняется во mutex, поэтому он будет срабатывать только из одного thread одновременно.

  Этот callback не сбрасывается во внутренний обработчик SDL при вызове SDL_Quit()!

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAssertionHandler

  </details>

  **Реализация C:** [SDL_assert.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=ru#line-400)

  Источник: [SDL_assert.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-581) · [LMX adapter: ui.lm2:10304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10304) · [SDL_assert.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-604) · [LMX adapter: ui.lm2:10304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10304)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea4710800147be40).

  <a id="reading-method-capi_ea4710800147be40"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_set_user_data`](../../docs/core_catalog/bindings/ui.lm2#L5530)

  Устанавливает текущие переданные пользовательские данные, передаваемые в каждую команду рисования.

  **Форма вызова [`nk_set_user_data`](../../docs/core_catalog/bindings/ui.lm2#L5530):**

  ```lm2
  ui.nuklear\nk_set_user_data(input_arg1 input_handle)
  ```

  <a id="worked-capi_a6ec798f94be84f4"></a>
  **Пример на LMX · `nk_set_user_data`**

  Вызовем `nk_set_user_data` только при изменении настроек.

  ```lm2
  if: settingsChanged
      ui.nuklear\nk_set_user_data(inputStructNkContext1 handle)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_set_user_data(struct nk_context *ctx, nk_handle data);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:19671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19671) · [LMX adapter: ui.lm2:5523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5523)

  Источник: [nuklear.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-695) · [LMX adapter: ui.lm2:5523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5523) · [nuklear.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-706) · [LMX adapter: ui.lm2:5523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5523)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a6ec798f94be84f4).

  <a id="reading-method-capi_a6ec798f94be84f4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Arg1 — буфер b у nk_buffer_free или контекст ctx у nk_free. Соответствующая функция освобождает принадлежащую объекту память.

- [`ui.nk_buffer_free`](../../docs/core_catalog/bindings/ui.lm2#L7882)

  **Форма вызова [`nk_buffer_free`](../../docs/core_catalog/bindings/ui.lm2#L7882):**

  ```lm2
  ui.nuklear\nk_buffer_free(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:8802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8802) · [LMX adapter: ui.lm2:7871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7871)

  Источник: [nuklear.h:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4467) · [LMX adapter: ui.lm2:7871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7871) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [LMX adapter: ui.lm2:7871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7871)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_62b3da4a532fcdc9).

  <a id="reading-method-capi_62b3da4a532fcdc9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_free`](../../docs/core_catalog/bindings/ui.lm2#L7998)

  Освобождает всю memory, выделенную nuklear; Не требуется, если context был инициализирован с помощью `nk_init_fixed`.

  **Форма вызова [`nk_free`](../../docs/core_catalog/bindings/ui.lm2#L7998):**

  ```lm2
  ui.nuklear\nk_free(input_arg1)
  ```

  <a id="worked-capi_8d121012a0f9d66e"></a>
  **Пример на LMX · `nk_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      ui.nuklear\nk_free(inputStructNkContext1)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `nk_free`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_free(struct nk_context *ctx);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:19680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19680) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-682) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [nuklear.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-692) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8d121012a0f9d66e).

  <a id="reading-method-capi_8d121012a0f9d66e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

<a id="purpose-windows"></a>
## Окна, popup и фокус

Окно или popup создаёт область интерфейса; фокус выбирает получателя ввода.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Контекст, в котором начинается/завершается кадр, окно, группа или всплывающее окно. |
| `name`, `title`, `name` (`id`), `id` (`title`), `arg3` (`title`) | Name/id выбирает окно или группу, title задаёт отображаемый заголовок. В list_view_begin поле adapter id хранит title списка. |
| `rect`, `opt`, `bounds`, `flags`, `arg3` (`flags`), `arg4` (`flags`), `arg2` (`type`), `bounds` (`rect`) | Прямоугольник задаёт положение и размер; flags/opt — свойства окна/группы. Type у popup_begin выбирает вид всплывающего окна. |
| `cnt` | Mu_bring_to_front получает контейнер, который следует поднять над другими. |
| `out` (`view`), `row_height`, `row_count`, `arg1` (`view`) | List_view_begin заполняет описание видимой части списка: row_height — высота строки, row_count — общее число строк. List_view_end завершает работу с этим view. |
| `state`, `cond` | State задаёт collapsed/expanded либо shown/hidden. Форма *_if применяет изменение при ненулевом cond. |

- [`ui.mu_begin`](../../docs/core_catalog/bindings/ui.lm2#L640)

  **Форма вызова [`mu_begin`](../../docs/core_catalog/bindings/ui.lm2#L640):**

  ```lm2
  ui.microui\mu_begin(input_ctx)
  ```

  **Реализация C:** [microui.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-138)

  Источник: [microui.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-221) · [LMX adapter: ui.lm2:636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-636)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_cd5612ad9db98577).

  <a id="reading-method-capi_cd5612ad9db98577"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_begin_popup`](../../docs/core_catalog/bindings/ui.lm2#L54)

  **Форма вызова [`mu_begin_popup`](../../docs/core_catalog/bindings/ui.lm2#L54):**

  ```lm2
  ui.microui\mu_begin_popup(input_ctx input_name)
  ```

  **Реализация C:** [microui.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1179)

  Источник: [microui.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-291) · [LMX adapter: ui.lm2:47](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-47) · [microui.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-291) · [LMX adapter: ui.lm2:47](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_7f2c7a678beb9097).

  <a id="reading-method-capi_7f2c7a678beb9097"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_begin_window_ex`](../../docs/core_catalog/bindings/ui.lm2#L161)

  **Форма вызова [`mu_begin_window_ex`](../../docs/core_catalog/bindings/ui.lm2#L161):**

  ```lm2
  ui.microui\mu_begin_window_ex(input_ctx input_title input_rect input_opt)
  ```

  **Реализация C:** [microui.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1083)

  Источник: [microui.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-288) · [LMX adapter: ui.lm2:150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-150) · [microui.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-288) · [LMX adapter: ui.lm2:150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-150)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_b96ef646545a947b).

  <a id="reading-method-capi_b96ef646545a947b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_bring_to_front`](../../docs/core_catalog/bindings/ui.lm2#L519)

  **Форма вызова [`mu_bring_to_front`](../../docs/core_catalog/bindings/ui.lm2#L519):**

  ```lm2
  ui.microui\mu_bring_to_front(input_ctx input_cnt)
  ```

  **Реализация C:** [microui.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-337)

  Источник: [microui.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-233) · [LMX adapter: ui.lm2:513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-513) · [microui.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-233) · [LMX adapter: ui.lm2:513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-513)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_b37e0f4a1dcce090).

  <a id="reading-method-capi_b37e0f4a1dcce090"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_end`](../../docs/core_catalog/bindings/ui.lm2#L645)

  **Форма вызова [`mu_end`](../../docs/core_catalog/bindings/ui.lm2#L645):**

  ```lm2
  ui.microui\mu_end(input_ctx)
  ```

  **Реализация C:** [microui.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-156)

  Источник: [microui.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-222) · [LMX adapter: ui.lm2:636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-636)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_5aec43c5e9520547).

  <a id="reading-method-capi_5aec43c5e9520547"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_end_popup`](../../docs/core_catalog/bindings/ui.lm2#L655)

  **Форма вызова [`mu_end_popup`](../../docs/core_catalog/bindings/ui.lm2#L655):**

  ```lm2
  ui.microui\mu_end_popup(input_ctx)
  ```

  **Реализация C:** [microui.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1186)

  Источник: [microui.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-292) · [LMX adapter: ui.lm2:636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-636)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_78bd37124d0e84ff).

  <a id="reading-method-capi_78bd37124d0e84ff"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_end_window`](../../docs/core_catalog/bindings/ui.lm2#L665)

  **Форма вызова [`mu_end_window`](../../docs/core_catalog/bindings/ui.lm2#L665):**

  ```lm2
  ui.microui\mu_end_window(input_ctx)
  ```

  **Реализация C:** [microui.c:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1162)

  Источник: [microui.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-289) · [LMX adapter: ui.lm2:636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-636)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_4c3ba45c0ba43af6).

  <a id="reading-method-capi_4c3ba45c0ba43af6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_open_popup`](../../docs/core_catalog/bindings/ui.lm2#L75)

  **Форма вызова [`mu_open_popup`](../../docs/core_catalog/bindings/ui.lm2#L75):**

  ```lm2
  ui.microui\mu_open_popup(input_ctx input_name)
  ```

  **Реализация C:** [microui.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1168)

  Источник: [microui.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-290) · [LMX adapter: ui.lm2:69](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-69) · [microui.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-290) · [LMX adapter: ui.lm2:69](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_bacfa7b7bef63452).

  <a id="reading-method-capi_bacfa7b7bef63452"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk__begin`](../../docs/core_catalog/bindings/ui.lm2#L7947)

  Возвращает iterator списка команд рисования для перебора всех команд рисования, накопленных за один frame.

  **Результат:** pointer команды рисования, указывающий на первую команду в списке команд рисования

  **Форма вызова [`nk__begin`](../../docs/core_catalog/bindings/ui.lm2#L7947):**

  ```lm2
  ui.nuklear\nk__begin(input_arg1)
  ```

  <a id="worked-capi_4751e2be561dd940"></a>
  **Пример на LMX · `nk__begin`**

  Сохраним адрес, возвращённый `nk__begin`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@ui.nuklear\struct_nk_command ui.nuklear\nk__begin(inputStructNkContext1)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  const struct nk_command* nk__begin(struct nk_context*);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:19902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19902) · [LMX adapter: ui.lm2:7939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7939)

  Источник: [nuklear.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1226) · [LMX adapter: ui.lm2:7939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7939) · [nuklear.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1239) · [LMX adapter: ui.lm2:7939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7939)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4751e2be561dd940).

  <a id="reading-method-capi_4751e2be561dd940"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_begin`](../../docs/core_catalog/bindings/ui.lm2#L4296)

  # # nk_begin Запускает новое окно; необходимо вызывать каждый frame для каждого окна (если оно не скрыто), иначе окно будет удалено

  **Результат:** `true(1)`, если окно может быть заполнено виджетами с этого момента до `nk_end` или `false(0)` в противном случае, например, если оно свернуто.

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

  **Форма вызова [`nk_begin`](../../docs/core_catalog/bindings/ui.lm2#L4296):**

  ```lm2
  ui.nuklear\nk_begin(input_ctx input_title input_bounds input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  nk_bool nk_begin(struct nk_context *ctx, const char *title, struct nk_rect bounds, nk_flags flags);
  ```

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:20913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-20913) · [LMX adapter: ui.lm2:4278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4278)

  Источник: [nuklear.h:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1539) · [LMX adapter: ui.lm2:4278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4278) · [nuklear.h:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1559) · [LMX adapter: ui.lm2:4278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4278)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1781e192a863ac77).

  <a id="reading-method-capi_1781e192a863ac77"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L2883)

  # # nk_begin_titled Расширенное окно начинается с отдельного заголовка и идентификатора, что позволяет разрешить несколько окон с одинаковым заголовком, но без имени.

  **Результат:** `true(1)`, если окно может быть заполнено виджетами с этого момента до `nk_end` или `false(0)` в противном случае, например, если оно свернуто.

  **Форма вызова [`nk_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L2883):**

  ```lm2
  ui.nuklear\nk_begin_titled(input_ctx input_name input_title input_bounds input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  nk_bool nk_begin_titled(struct nk_context *ctx, const char *name, const char *title, struct nk_rect bounds, nk_flags flags);
  ```

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:20919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-20919) · [LMX adapter: ui.lm2:2864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2864)

  Источник: [nuklear.h:1561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1561) · [LMX adapter: ui.lm2:2864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2864) · [nuklear.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1582) · [LMX adapter: ui.lm2:2864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2864)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_401c05d6bc0b40fc).

  <a id="reading-method-capi_401c05d6bc0b40fc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_end`](../../docs/core_catalog/bindings/ui.lm2#L8156)

  # # nk_end Необходимо вызывать в конце процесса создания окна для обработки масштабирования, полос прокрутки и общей очистки. Все вызовы виджетов после этих function приведут к утверждениям или отсутствию изменений состояния.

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

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_end`](../../docs/core_catalog/bindings/ui.lm2#L8156):**

  ```lm2
  ui.nuklear\nk_end(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_end(struct nk_context *ctx);
  ```

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21074) · [LMX adapter: ui.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8150)

  Источник: [nuklear.h:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1584) · [LMX adapter: ui.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8150) · [nuklear.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1598) · [LMX adapter: ui.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8150)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_497ecf63b66acc89).

  <a id="reading-method-capi_497ecf63b66acc89"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_group_begin`](../../docs/core_catalog/bindings/ui.lm2#L3908)

  Запускает новую группу виджетов. Требуется предыдущая function макетирования для указания позиции/размера. ```c nk_bool nk_group_begin(struct nk_context*, const char *title, nk_flags); ```

  **Результат:** `true(1)`, если отображается и заполняется виджетами, или `false(0)` в противном случае.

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

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_group_begin`](../../docs/core_catalog/bindings/ui.lm2#L3908):**

  ```lm2
  ui.nuklear\nk_group_begin(input_arg1 input_title input_arg3)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:23535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23535) · [LMX adapter: ui.lm2:3894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3894)

  Источник: [nuklear.h:2889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2889) · [LMX adapter: ui.lm2:3894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3894) · [nuklear.h:2903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2903) · [LMX adapter: ui.lm2:3894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3894)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cb04848447116e60).

  <a id="reading-method-capi_cb04848447116e60"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_group_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L2859)

  Запускает новую группу виджетов. Требуется предыдущая function макетирования для указания позиции/размера. ```c nk_bool nk_group_begin_titled(struct nk_context*, const char *name, const char *title, nk_flags); ```

  **Результат:** `true(1)`, если отображается и заполняется виджетами, или `false(0)` в противном случае.

  **Форма вызова [`nk_group_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L2859):**

  ```lm2
  ui.nuklear\nk_group_begin_titled(input_arg1 input_name input_title input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:23496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23496) · [LMX adapter: ui.lm2:2845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2845)

  Источник: [nuklear.h:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2905) · [LMX adapter: ui.lm2:2845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2845) · [nuklear.h:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2918) · [LMX adapter: ui.lm2:2845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2845)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e0cdf75283f456e4).

  <a id="reading-method-capi_e0cdf75283f456e4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_group_end`](../../docs/core_catalog/bindings/ui.lm2#L8005)

  # # nk_group_end Завершает группу виджетов ```c void nk_group_end(struct nk_context*); ```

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

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_group_end`](../../docs/core_catalog/bindings/ui.lm2#L8005):**

  ```lm2
  ui.nuklear\nk_group_end(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:23540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23540) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2920) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [nuklear.h:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2931) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e72ff9a24cc37db1).

  <a id="reading-method-capi_e72ff9a24cc37db1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_input_begin`](../../docs/core_catalog/bindings/ui.lm2#L8021)

  Начинает процесс зеркального отображения ввода со сброса текста, прокрутки мыши, предыдущего положения и перемещения мыши, а также переходов между состояниями клавиш.

  **Форма вызова [`nk_input_begin`](../../docs/core_catalog/bindings/ui.lm2#L8021):**

  ```lm2
  ui.nuklear\nk_input_begin(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_input_begin(struct nk_context*);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:18290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18290) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-835) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [nuklear.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-846) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ed63e76093658728).

  <a id="reading-method-capi_ed63e76093658728"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_input_end`](../../docs/core_catalog/bindings/ui.lm2#L8028)

  Завершите процесс зеркалирования ввода, сбросив состояние захвата мыши, чтобы гарантировать, что курсор мыши не будет захватываться бесконечно.

  **Форма вызова [`nk_input_end`](../../docs/core_catalog/bindings/ui.lm2#L8028):**

  ```lm2
  ui.nuklear\nk_input_end(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_input_end(struct nk_context *ctx);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:18310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18310) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-957) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [nuklear.h:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-968) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_21e730ebd98c38d0).

  <a id="reading-method-capi_21e730ebd98c38d0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_list_view_begin`](../../docs/core_catalog/bindings/ui.lm2#L6081)

  **Форма вызова [`nk_list_view_begin`](../../docs/core_catalog/bindings/ui.lm2#L6081):**

  ```lm2
  ui.nuklear\nk_list_view_begin(input_arg1 input_out input_id input_arg4 input_row_height input_row_count)
  ```

  **Реализация в заголовке:** [nuklear.h:23631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23631) · [LMX adapter: ui.lm2:6066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6066)

  Источник: [nuklear.h:3302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3302) · [LMX adapter: ui.lm2:6066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6066) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:6066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6066)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8351092d0cc2791f).

  <a id="reading-method-capi_8351092d0cc2791f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_list_view_end`](../../docs/core_catalog/bindings/ui.lm2#L8232)

  **Форма вызова [`nk_list_view_end`](../../docs/core_catalog/bindings/ui.lm2#L8232):**

  ```lm2
  ui.nuklear\nk_list_view_end(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:23689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23689) · [LMX adapter: ui.lm2:8228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8228)

  Источник: [nuklear.h:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3303) · [LMX adapter: ui.lm2:8228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8228) · [nuklear.h:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3303) · [LMX adapter: ui.lm2:8228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8228)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1a59149d7f1a8fbd).

  <a id="reading-method-capi_1a59149d7f1a8fbd"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_popup_begin`](../../docs/core_catalog/bindings/ui.lm2#L4656)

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

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_popup_begin`](../../docs/core_catalog/bindings/ui.lm2#L4656):**

  ```lm2
  ui.nuklear\nk_popup_begin(input_arg1 input_arg2 input_arg3 input_arg4 input_bounds)
  ```

  **Реализация в заголовке:** [nuklear.h:21468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21468) · [LMX adapter: ui.lm2:4642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4642)

  Источник: [nuklear.h:3780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3780) · [LMX adapter: ui.lm2:4642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4642) · [overview.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-125)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cb19a20e33be4fe6).

  <a id="reading-method-capi_cb19a20e33be4fe6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_popup_end`](../../docs/core_catalog/bindings/ui.lm2#L8102)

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

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_popup_end`](../../docs/core_catalog/bindings/ui.lm2#L8102):**

  ```lm2
  ui.nuklear\nk_popup_end(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:21660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21660) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3782) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [overview.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-131)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ac5885985bc8ee3e).

  <a id="reading-method-capi_ac5885985bc8ee3e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_style_hide_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8114)

  **Форма вызова [`nk_style_hide_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8114):**

  ```lm2
  ui.nuklear\nk_style_hide_cursor(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:19566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19566) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3937) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c5a0c684f76a5114).

  <a id="reading-method-capi_c5a0c684f76a5114"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_style_item_hide`](../../docs/core_catalog/bindings/ui.lm2#L7502)

  **Форма вызова [`nk_style_item_hide`](../../docs/core_catalog/bindings/ui.lm2#L7502):**

  ```lm2
  ui.nuklear\nk_style_item_hide()
  ```

  **Реализация в заголовке:** [nuklear.h:18790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18790) · [LMX adapter: ui.lm2:7497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7497)

  Источник: [nuklear.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5654) · [LMX adapter: ui.lm2:7497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7497)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7db956857cc70ed3).

  <a id="reading-method-capi_7db956857cc70ed3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_style_show_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8120)

  **Форма вызова [`nk_style_show_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8120):**

  ```lm2
  ui.nuklear\nk_style_show_cursor(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:19561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19561) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3936) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2442a1e628b1408d).

  <a id="reading-method-capi_2442a1e628b1408d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_collapse`](../../docs/core_catalog/bindings/ui.lm2#L2984)

  # # nk_window_collapse Обновляет состояние свертывания окна с именем ```c void nk_window_collapse(struct nk_context*, const char *name, enum nk_collapse_states state); ```.

  **Форма вызова [`nk_window_collapse`](../../docs/core_catalog/bindings/ui.lm2#L2984):**

  ```lm2
  ui.nuklear\nk_window_collapse(input_ctx input_name input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21380) · [LMX adapter: ui.lm2:2974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2974)

  Источник: [nuklear.h:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2086) · [LMX adapter: ui.lm2:2974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2974) · [nuklear.h:2100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2100) · [LMX adapter: ui.lm2:2974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2974)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_01b1405ed6a0267e).

  <a id="reading-method-capi_01b1405ed6a0267e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_collapse_if`](../../docs/core_catalog/bindings/ui.lm2#L3001)

  # # nk_window_collapse_if Обновляет состояние свертывания окна с заданным именем, если данное условие выполняется ```c void nk_window_collapse_if(struct nk_context*, const char *name, enum nk_collapse_states, int cond); ```

  **Форма вызова [`nk_window_collapse_if`](../../docs/core_catalog/bindings/ui.lm2#L3001):**

  ```lm2
  ui.nuklear\nk_window_collapse_if(input_ctx input_name input_state input_cond)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21398) · [LMX adapter: ui.lm2:2989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2989)

  Источник: [nuklear.h:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2102) · [LMX adapter: ui.lm2:2989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2989) · [nuklear.h:2117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2117) · [LMX adapter: ui.lm2:2989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2989)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b3372cc955e56e13).

  <a id="reading-method-capi_b3372cc955e56e13"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_find`](../../docs/core_catalog/bindings/ui.lm2#L1634)

  # # nk_window_find Находит и возвращает окно по переданному имени

  **Результат:** структура `nk_window`, указывающая на идентифицированное окно, или NULL, если окно с данным именем не найдено

  **Форма вызова [`nk_window_find`](../../docs/core_catalog/bindings/ui.lm2#L1634):**

  ```lm2
  ui.nuklear\nk_window_find(input_ctx input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  struct nk_window *nk_window_find(struct nk_context *ctx, const char *name);
  ```

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21317) · [LMX adapter: ui.lm2:1624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1624)

  Источник: [nuklear.h:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1600) · [LMX adapter: ui.lm2:1624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1624) · [nuklear.h:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1616) · [LMX adapter: ui.lm2:1624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1624)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_39b2c246ebed4243).

  <a id="reading-method-capi_39b2c246ebed4243"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_show`](../../docs/core_catalog/bindings/ui.lm2#L3016)

  # # nk_window_show обновляет состояние видимости окна с именем ```c void nk_window_show(struct nk_context*, const char *name, enum nk_show_states); ```

  **Форма вызова [`nk_window_show`](../../docs/core_catalog/bindings/ui.lm2#L3016):**

  ```lm2
  ui.nuklear\nk_window_show(input_ctx input_name input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21406) · [LMX adapter: ui.lm2:3006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3006)

  Источник: [nuklear.h:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2119) · [LMX adapter: ui.lm2:3006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3006) · [nuklear.h:2132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2132) · [LMX adapter: ui.lm2:3006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3006)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_025f17053cb97ace).

  <a id="reading-method-capi_025f17053cb97ace"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_show_if`](../../docs/core_catalog/bindings/ui.lm2#L3033)

  # # nk_window_show_if Обновляет состояние видимости окна с заданным именем, если выполняется заданное условие ```c void nk_window_show_if(struct nk_context*, const char *name, enum nk_show_states, int cond); ```

  **Форма вызова [`nk_window_show_if`](../../docs/core_catalog/bindings/ui.lm2#L3033):**

  ```lm2
  ui.nuklear\nk_window_show_if(input_ctx input_name input_state input_cond)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21423) · [LMX adapter: ui.lm2:3021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3021)

  Источник: [nuklear.h:2134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2134) · [LMX adapter: ui.lm2:3021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3021) · [nuklear.h:2149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2149) · [LMX adapter: ui.lm2:3021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3021)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5d38556863a2f341).

  <a id="reading-method-capi_5d38556863a2f341"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx` | Контекст текущего окна для запроса размеров, области содержимого, фокуса и активности. |
| `name` | Имя конкретного контейнера или окна для запроса его состояния. |

- [`ui.mu_get_container`](../../docs/core_catalog/bindings/ui.lm2#L65)

  **Форма вызова [`mu_get_container`](../../docs/core_catalog/bindings/ui.lm2#L65):**

  ```lm2
  ui.microui\mu_get_container(input_ctx input_name)
  ```

  **Реализация C:** [microui.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-331)

  Источник: [microui.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-232) · [LMX adapter: ui.lm2:58](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-58) · [microui.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-232) · [LMX adapter: ui.lm2:58](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-58)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_d263b1f54cb7ebdf).

  <a id="reading-method-capi_d263b1f54cb7ebdf"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_get_current_container`](../../docs/core_catalog/bindings/ui.lm2#L632)

  **Форма вызова [`mu_get_current_container`](../../docs/core_catalog/bindings/ui.lm2#L632):**

  ```lm2
  ui.microui\mu_get_current_container(input_ctx)
  ```

  **Реализация C:** [microui.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-304)

  Источник: [microui.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-231) · [LMX adapter: ui.lm2:627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-627)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_f3759cab1bd9548c).

  <a id="reading-method-capi_f3759cab1bd9548c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_item_is_any_active`](../../docs/core_catalog/bindings/ui.lm2#L7665)

  # # nk_item_is_any_active

  **Результат:** если какое-либо окно наведено или какой-либо виджет в данный момент активен.
  Может использоваться, чтобы решить, должен ли ввод обрабатываться UI или вашей конкретной обработкой ввода.
  Примером может быть UI и 3D-камера для перемещения внутри трехмерного пространства.

  ```c
  nk_bool nk_item_is_any_active(struct nk_context*);
  ```

  parameter | Описание
  ------------|----------------------------------------------------------- `true(1)`, если какое-либо окно наведено или какой-либо элемент активен, или `false(0)` в противном случае

  **Форма вызова [`nk_item_is_any_active`](../../docs/core_catalog/bindings/ui.lm2#L7665):**

  ```lm2
  ui.nuklear\nk_item_is_any_active(input_ctx)
  ```

  **Реализация в заголовке:** [nuklear.h:21250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21250) · [LMX adapter: ui.lm2:7654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7654)

  Источник: [nuklear.h:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1972) · [LMX adapter: ui.lm2:7654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7654) · [nuklear.h:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1988) · [LMX adapter: ui.lm2:7654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7654)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c39c3e6581821802).

  <a id="reading-method-capi_c39c3e6581821802"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_get_content_region`](../../docs/core_catalog/bindings/ui.lm2#L7751)

  # # nk_window_get_content_region

  **Результат:** положение и размер видимого в данный момент и необрезанного пространства внутри текущего обрабатываемого окна.

  Структура `nk_rect` с положением экрана и размером (без offset полосы прокрутки) видимого пространства внутри текущего окна.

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

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_window_get_content_region`](../../docs/core_catalog/bindings/ui.lm2#L7751):**

  ```lm2
  ui.nuklear\nk_window_get_content_region(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: вызывайте эту function только между вызовами `nk_begin_xxx` и `nk_end`

  ```c
  struct nk_rect nk_window_get_content_region(struct nk_context *ctx);
  ```

  Parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21132) · [LMX adapter: ui.lm2:7717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7717)

  Источник: [nuklear.h:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1733) · [LMX adapter: ui.lm2:7717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7717) · [nuklear.h:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1752) · [LMX adapter: ui.lm2:7717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7717)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2ff381b020e1590f).

  <a id="reading-method-capi_2ff381b020e1590f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_get_content_region_max`](../../docs/core_catalog/bindings/ui.lm2#L7764)

  # # nk_window_get_content_region_max

  **Результат:** нижняя правая позиция экрана видимого в данный момент и необрезанного пространства внутри текущего обрабатываемого окна.

  Структура `nk_vec2` с положением нижнего правого экрана (без offset полосы прокрутки) видимого пространства внутри текущего окна.

  **Форма вызова [`nk_window_get_content_region_max`](../../docs/core_catalog/bindings/ui.lm2#L7764):**

  ```lm2
  ui.nuklear\nk_window_get_content_region_max(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: вызывайте эту function только между вызовами `nk_begin_xxx` и `nk_end`

  ```c
  struct nk_vec2 nk_window_get_content_region_max(struct nk_context *ctx);
  ```

  Parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21149) · [LMX adapter: ui.lm2:7755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7755)

  Источник: [nuklear.h:1775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1775) · [LMX adapter: ui.lm2:7755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7755) · [nuklear.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1794) · [LMX adapter: ui.lm2:7755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7755)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9cc8bcbc39b46d05).

  <a id="reading-method-capi_9cc8bcbc39b46d05"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_get_content_region_min`](../../docs/core_catalog/bindings/ui.lm2#L7774)

  # # nk_window_get_content_region_min

  **Результат:** верхняя левая позиция видимого в данный момент и необрезанного пространства внутри текущего обрабатываемого окна.

  **Форма вызова [`nk_window_get_content_region_min`](../../docs/core_catalog/bindings/ui.lm2#L7774):**

  ```lm2
  ui.nuklear\nk_window_get_content_region_min(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: вызывайте эту function только между вызовами `nk_begin_xxx` и `nk_end`

  ```c
  struct nk_vec2 nk_window_get_content_region_min(struct nk_context *ctx);
  ```

  Parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21140) · [LMX adapter: ui.lm2:7755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7755)

  Источник: [nuklear.h:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1754) · [LMX adapter: ui.lm2:7755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7755) · [nuklear.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1773) · [LMX adapter: ui.lm2:7755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7755)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f57870da2e627d6c).

  <a id="reading-method-capi_f57870da2e627d6c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_get_height`](../../docs/core_catalog/bindings/ui.lm2#L7643)

  # # nk_window_get_height

  **Результат:** высота текущего обрабатываемого окна.

  текущая высота окна

  **Форма вызова [`nk_window_get_height`](../../docs/core_catalog/bindings/ui.lm2#L7643):**

  ```lm2
  ui.nuklear\nk_window_get_height(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: вызывайте эту function только между вызовами `nk_begin_xxx` и `nk_end`.

  ```c
  float nk_window_get_height(const struct nk_context *ctx);
  ```

  Parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21124) · [LMX adapter: ui.lm2:7636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7636)

  Источник: [nuklear.h:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1693) · [LMX adapter: ui.lm2:7636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7636) · [nuklear.h:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1710) · [LMX adapter: ui.lm2:7636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7636)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_bdfa85cb93b0793e).

  <a id="reading-method-capi_bdfa85cb93b0793e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_get_width`](../../docs/core_catalog/bindings/ui.lm2#L7650)

  nk_window_get_width

  **Результат:** ширина текущего обрабатываемого окна.

  текущая ширина окна

  **Форма вызова [`nk_window_get_width`](../../docs/core_catalog/bindings/ui.lm2#L7650):**

  ```lm2
  ui.nuklear\nk_window_get_width(input_ctx)
  ```

  <a id="worked-capi_7bec1053f7d2c881"></a>
  **Пример на LMX · `nk_window_get_width`**

  Измерим отклонение результата `nk_window_get_width` от опорного значения `reference`.

  ```lm2
  float:
      observed := ui.nuklear\nk_window_get_width(ctx), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: вызывайте эту function только между вызовами `nk_begin_xxx` и `nk_end`.

  ```c
  float nk_window_get_width(const struct nk_context *ctx);
  ```

  Parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21116) · [LMX adapter: ui.lm2:7636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7636)

  Источник: [nuklear.h:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1675) · [LMX adapter: ui.lm2:7636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7636) · [nuklear.h:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1691) · [LMX adapter: ui.lm2:7636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7636)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7bec1053f7d2c881).

  <a id="reading-method-capi_7bec1053f7d2c881"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_has_focus`](../../docs/core_catalog/bindings/ui.lm2#L7673)

  # # nk_window_has_focus

  **Результат:** если обрабатываемое в данный момент окно активно, `false(0)`, если текущее окно не активно, или `true(1)`, если оно активно

  **Форма вызова [`nk_window_has_focus`](../../docs/core_catalog/bindings/ui.lm2#L7673):**

  ```lm2
  ui.nuklear\nk_window_has_focus(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: вызывайте эту function только между вызовами `nk_begin_xxx` и `nk_end`.

  ```c
  nk_bool nk_window_has_focus(const struct nk_context *ctx);
  ```

  Parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21199) · [LMX adapter: ui.lm2:7654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7654)

  Источник: [nuklear.h:1853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1853) · [LMX adapter: ui.lm2:7654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7654) · [nuklear.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1869) · [LMX adapter: ui.lm2:7654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7654)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_22bbcc1e9c6fa228).

  <a id="reading-method-capi_22bbcc1e9c6fa228"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_is_active`](../../docs/core_catalog/bindings/ui.lm2#L1587)

  # # nk_window_is_active По какой-то причине то же, что и nk_window_has_focus ```c nk_bool nk_window_is_active(struct nk_context *ctx, const char *name); ```

  **Результат:** `true(1)`, если текущее окно активно, или `false(0)` окно не найдено или не активно.

  **Форма вызова [`nk_window_is_active`](../../docs/core_catalog/bindings/ui.lm2#L1587):**

  ```lm2
  ui.nuklear\nk_window_is_active(input_ctx input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21302) · [LMX adapter: ui.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1577)

  Источник: [nuklear.h:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1941) · [LMX adapter: ui.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1577) · [nuklear.h:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1955) · [LMX adapter: ui.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1577)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_14f0c6c51a7d24c8).

  <a id="reading-method-capi_14f0c6c51a7d24c8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_is_any_hovered`](../../docs/core_catalog/bindings/ui.lm2#L7682)

  # # nk_window_is_any_hovered

  **Результат:** если наведено любое окно

  ```c
  nk_bool nk_window_is_any_hovered(struct nk_context*);
  ```

  parameter | Описание
  ------------|----------------------------------------------------------- `true(1)`, если наведено какое-либо окно, или `false(0)` в противном случае

  **Форма вызова [`nk_window_is_any_hovered`](../../docs/core_catalog/bindings/ui.lm2#L7682):**

  ```lm2
  ui.nuklear\nk_window_is_any_hovered(input_ctx)
  ```

  **Реализация в заголовке:** [nuklear.h:21223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21223) · [LMX adapter: ui.lm2:7654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7654)

  Источник: [nuklear.h:1957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1957) · [LMX adapter: ui.lm2:7654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7654) · [nuklear.h:1970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1970) · [LMX adapter: ui.lm2:7654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7654)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c15626a7b4bdf484).

  <a id="reading-method-capi_c15626a7b4bdf484"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_is_collapsed`](../../docs/core_catalog/bindings/ui.lm2#L1609)

  # # nk_window_is_collapsed

  **Результат:** если окно с данным именем в данный момент свернуто/свернуто

  ```c
  nk_bool nk_window_is_collapsed(struct nk_context *ctx, const char *name);
  ```

  parameter | Описание
  ------------|----------------------------------------------------------- `true(1)`, если текущее окно свернуто, и `false(0)`, если окно не найдено или не свернуто

  **Форма вызова [`nk_window_is_collapsed`](../../docs/core_catalog/bindings/ui.lm2#L1609):**

  ```lm2
  ui.nuklear\nk_window_is_collapsed(input_ctx input_name)
  ```

  **Реализация в заголовке:** [nuklear.h:21257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21257) · [LMX adapter: ui.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1577)

  Источник: [nuklear.h:1889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1889) · [LMX adapter: ui.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1577) · [nuklear.h:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1905) · [LMX adapter: ui.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1577)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_46cda6dda97548c5).

  <a id="reading-method-capi_46cda6dda97548c5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_is_hidden`](../../docs/core_catalog/bindings/ui.lm2#L1620)

  # # nk_window_is_hidden

  **Результат:** если окно с данным именем скрыто

  ```c
  nk_bool nk_window_is_hidden(struct nk_context *ctx, const char *name);
  ```

  parameter | Описание
  ------------|----------------------------------------------------------- `true(1)`, если текущее окно скрыто или окно `false(0)` не найдено или не видно

  **Форма вызова [`nk_window_is_hidden`](../../docs/core_catalog/bindings/ui.lm2#L1620):**

  ```lm2
  ui.nuklear\nk_window_is_hidden(input_ctx input_name)
  ```

  **Реализация в заголовке:** [nuklear.h:21287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21287) · [LMX adapter: ui.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1577)

  Источник: [nuklear.h:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1924) · [LMX adapter: ui.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1577) · [nuklear.h:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1939) · [LMX adapter: ui.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1577)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a5c0017a31a4ea13).

  <a id="reading-method-capi_a5c0017a31a4ea13"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L7689)

  # # nk_window_is_hovered Возврат, если текущее окно наведено

  **Результат:** `true(1)`, если текущее окно наведено, или `false(0)` в противном случае.

  **Форма вызова [`nk_window_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L7689):**

  ```lm2
  ui.nuklear\nk_window_is_hovered(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: вызывайте эту function только между вызовами `nk_begin_xxx` и `nk_end`.

  ```c
  nk_bool nk_window_is_hovered(struct nk_context *ctx);
  ```

  Parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21208) · [LMX adapter: ui.lm2:7654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7654)

  Источник: [nuklear.h:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1871) · [LMX adapter: ui.lm2:7654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7654) · [nuklear.h:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1887) · [LMX adapter: ui.lm2:7654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7654)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d1653c6c04ea3c32).

  <a id="reading-method-capi_d1653c6c04ea3c32"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx` | Контекст, в котором меняется фокус. |
| `id`, `name` | Mu_set_focus выбирает элемент по id; nk_window_set_focus — окно по name. |

- [`ui.mu_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L370)

  **Форма вызова [`mu_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L370):**

  ```lm2
  ui.microui\mu_set_focus(input_ctx input_id)
  ```

  **Реализация C:** [microui.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-213)

  Источник: [microui.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-223) · [LMX adapter: ui.lm2:364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-364) · [microui.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-223) · [LMX adapter: ui.lm2:364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-364)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_df77cc2472027e23).

  <a id="reading-method-capi_df77cc2472027e23"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L2840)

  # # nk_window_set_focus Устанавливает окно с заданным именем как активное ```c void nk_window_set_focus(struct nk_context*, const char *name); ```

  **Форма вызова [`nk_window_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L2840):**

  ```lm2
  ui.nuklear\nk_window_set_focus(input_ctx input_name)
  ```

  <a id="worked-capi_8ffda1c85d951b9d"></a>
  **Пример на LMX · `nk_window_set_focus`**

  Вызовем `nk_window_set_focus` только при изменении настроек.

  ```lm2
  if: settingsChanged
      ui.nuklear\nk_window_set_focus(ctx name)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21432) · [LMX adapter: ui.lm2:2824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2824)

  Источник: [nuklear.h:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2038) · [LMX adapter: ui.lm2:2824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2824) · [nuklear.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2051) · [LMX adapter: ui.lm2:2824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2824)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8ffda1c85d951b9d).

  <a id="reading-method-capi_8ffda1c85d951b9d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`), `ctx` | Контекст текущего всплывающего окна либо содержащий именованные окна. |
| `name` | Имя окна для закрытия или проверки is_closed. |

- [`ui.nk_popup_close`](../../docs/core_catalog/bindings/ui.lm2#L8096)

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

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_popup_close`](../../docs/core_catalog/bindings/ui.lm2#L8096):**

  ```lm2
  ui.nuklear\nk_popup_close(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:21648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21648) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951)

  Источник: [nuklear.h:3781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3781) · [LMX adapter: ui.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7951) · [overview.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-867)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f25c3740b48aa74f).

  <a id="reading-method-capi_f25c3740b48aa74f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_close`](../../docs/core_catalog/bindings/ui.lm2#L2832)

  # # nk_window_close Закрывает окно и помечает его для освобождения в конце frame ```c void nk_window_close(struct nk_context *ctx, const char *name); ```

  **Форма вызова [`nk_window_close`](../../docs/core_catalog/bindings/ui.lm2#L2832):**

  ```lm2
  ui.nuklear\nk_window_close(input_ctx input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21326) · [LMX adapter: ui.lm2:2824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2824)

  Источник: [nuklear.h:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2071) · [LMX adapter: ui.lm2:2824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2824) · [nuklear.h:2084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2084) · [LMX adapter: ui.lm2:2824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2824)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_81682c171170f2e5).

  <a id="reading-method-capi_81682c171170f2e5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_window_is_closed`](../../docs/core_catalog/bindings/ui.lm2#L1598)

  # # nk_window_is_closed

  **Результат:** если окно с данным именем было закрыто вызовом `nk_close`

  ```c
  nk_bool nk_window_is_closed(struct nk_context *ctx, const char *name);
  ```

  Parameter | Описание
  ------------|------------------------------------------------------------ `true(1)`, если текущее окно было закрыто или `false(0)` окно не найдено или не закрыто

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

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_window_is_closed`](../../docs/core_catalog/bindings/ui.lm2#L1598):**

  ```lm2
  ui.nuklear\nk_window_is_closed(input_ctx input_name)
  ```

  <a id="worked-capi_76a3eaa3ba1ebda7"></a>
  **Пример на LMX · `nk_window_is_closed`**

  Сохраним ответ `nk_window_is_closed` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :ui.nuklear\nk_bool ui.nuklear\nk_window_is_closed(ctx name)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [nuklear.h:21272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21272) · [LMX adapter: ui.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1577)

  Источник: [nuklear.h:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1907) · [LMX adapter: ui.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1577) · [nuklear.h:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1922) · [LMX adapter: ui.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1577)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_76a3eaa3ba1ebda7).

  <a id="reading-method-capi_76a3eaa3ba1ebda7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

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

- [`ui.mu_input_keydown`](../../docs/core_catalog/bindings/ui.lm2#L238)

  **Форма вызова [`mu_input_keydown`](../../docs/core_catalog/bindings/ui.lm2#L238):**

  ```lm2
  ui.microui\mu_input_keydown(input_ctx input_key)
  ```

  **Реализация C:** [microui.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-404)

  Источник: [microui.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-243) · [LMX adapter: ui.lm2:232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-232) · [microui.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-243) · [LMX adapter: ui.lm2:232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-232)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_eedd50edf66365f2).

  <a id="reading-method-capi_eedd50edf66365f2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_input_keyup`](../../docs/core_catalog/bindings/ui.lm2#L244)

  **Форма вызова [`mu_input_keyup`](../../docs/core_catalog/bindings/ui.lm2#L244):**

  ```lm2
  ui.microui\mu_input_keyup(input_ctx input_key)
  ```

  **Реализация C:** [microui.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-410)

  Источник: [microui.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-244) · [LMX adapter: ui.lm2:232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-232) · [microui.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-244) · [LMX adapter: ui.lm2:232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-232)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_042c8cf174be87d0).

  <a id="reading-method-capi_042c8cf174be87d0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_input_mousedown`](../../docs/core_catalog/bindings/ui.lm2#L317)

  **Форма вызова [`mu_input_mousedown`](../../docs/core_catalog/bindings/ui.lm2#L317):**

  ```lm2
  ui.microui\mu_input_mousedown(input_ctx input_x input_y input_btn)
  ```

  **Реализация C:** [microui.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-385)

  Источник: [microui.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-240) · [LMX adapter: ui.lm2:309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-309) · [microui.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-240) · [LMX adapter: ui.lm2:309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-309)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_8613e02d94caf006).

  <a id="reading-method-capi_8613e02d94caf006"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_input_mousemove`](../../docs/core_catalog/bindings/ui.lm2#L297)

  ========================================================================= * обработчики ввода *=========================================================================

  **Форма вызова [`mu_input_mousemove`](../../docs/core_catalog/bindings/ui.lm2#L297):**

  ```lm2
  ui.microui\mu_input_mousemove(input_ctx input_x input_y)
  ```

  **Реализация C:** [microui.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-380)

  Источник: [microui.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-376) · [microui.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-239) · [LMX adapter: ui.lm2:288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-288)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_1d0c0b2ac3a89ace).

  <a id="reading-method-capi_1d0c0b2ac3a89ace"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_input_mouseup`](../../docs/core_catalog/bindings/ui.lm2#L325)

  **Форма вызова [`mu_input_mouseup`](../../docs/core_catalog/bindings/ui.lm2#L325):**

  ```lm2
  ui.microui\mu_input_mouseup(input_ctx input_x input_y input_btn)
  ```

  **Реализация C:** [microui.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-392)

  Источник: [microui.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-241) · [LMX adapter: ui.lm2:309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-309) · [microui.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-241) · [LMX adapter: ui.lm2:309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-309)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_82c3ed0e056e3cf9).

  <a id="reading-method-capi_82c3ed0e056e3cf9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.mu_mouse_over`](../../docs/core_catalog/bindings/ui.lm2#L424)

  **Форма вызова [`mu_mouse_over`](../../docs/core_catalog/bindings/ui.lm2#L424):**

  ```lm2
  ui.microui\mu_mouse_over(input_ctx input_rect)
  ```

  **Реализация C:** [microui.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-672)

  Источник: [microui.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-265) · [LMX adapter: ui.lm2:417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-417) · [microui.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-265) · [LMX adapter: ui.lm2:417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-417)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_c0803dc311e54d6c).

  <a id="reading-method-capi_c0803dc311e54d6c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_input_char`](../../docs/core_catalog/bindings/ui.lm2#L2789)

  Копирует один символ ASCII во внутренний текстовый buffer.

  **Форма вызова [`nk_input_char`](../../docs/core_catalog/bindings/ui.lm2#L2789):**

  ```lm2
  ui.nuklear\nk_input_char(input_arg1 input_arg2)
  ```

  <a id="worked-capi_97c6f2dfbb6c9b56"></a>
  **Пример на LMX · `nk_input_char`**

  Посчитаем вызовы `nk_input_char` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui.nuklear\nk_input_char(inputStructNkContext1 inputChar2)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По сути, это вспомогательная function для быстрого ввода символов ASCII в nuklear.

  примечание: сохраняет до NK_INPUT_MAX byte между `nk_input_begin` и `nk_input_end`.

  ```c
  void nk_input_char(struct nk_context *ctx, char c);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:18405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18405) · [LMX adapter: ui.lm2:2782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2782)

  Источник: [nuklear.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-908) · [LMX adapter: ui.lm2:2782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2782) · [nuklear.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-924) · [LMX adapter: ui.lm2:2782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2782)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_97c6f2dfbb6c9b56).

  <a id="reading-method-capi_97c6f2dfbb6c9b56"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_input_key`](../../docs/core_catalog/bindings/ui.lm2#L4582)

  Отражает состояние определенного ключа в Nuklear

  **Форма вызова [`nk_input_key`](../../docs/core_catalog/bindings/ui.lm2#L4582):**

  ```lm2
  ui.nuklear\nk_input_key(input_arg1 input_arg2 input_down)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_input_key(struct nk_context*, enum nk_keys key, nk_bool down);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:18337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18337) · [LMX adapter: ui.lm2:4571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4571)

  Источник: [nuklear.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-862) · [LMX adapter: ui.lm2:4571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4571) · [nuklear.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-874) · [LMX adapter: ui.lm2:4571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4571)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9aa49e8dcd45ec22).

  <a id="reading-method-capi_9aa49e8dcd45ec22"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_input_motion`](../../docs/core_catalog/bindings/ui.lm2#L5297)

  Отражает текущую позицию мыши в Nuklear

  **Форма вызова [`nk_input_motion`](../../docs/core_catalog/bindings/ui.lm2#L5297):**

  ```lm2
  ui.nuklear\nk_input_motion(input_arg1 input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_input_motion(struct nk_context *ctx, int x, int y);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:18325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18325) · [LMX adapter: ui.lm2:5289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5289)

  Источник: [nuklear.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-848) · [LMX adapter: ui.lm2:5289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5289) · [nuklear.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-860) · [LMX adapter: ui.lm2:5289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5289)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4c23222a9cbe76be).

  <a id="reading-method-capi_4c23222a9cbe76be"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_input_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L1972)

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

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_input_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L1972):**

  ```lm2
  ui.nuklear\nk_input_mouse_clicked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:18640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18640) · [LMX adapter: ui.lm2:1938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1938)

  Источник: [nuklear.h:4974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4974) · [LMX adapter: ui.lm2:1938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1938) · [node_editor.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-197)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c75069b08a92e28c).

  <a id="reading-method-capi_c75069b08a92e28c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_input_unicode`](../../docs/core_catalog/bindings/ui.lm2#L5543)

  Преобразует руну Юникода в UTF-8  и копирует результат во внутренний текстовый buffer.

  **Форма вызова [`nk_input_unicode`](../../docs/core_catalog/bindings/ui.lm2#L5543):**

  ```lm2
  ui.nuklear\nk_input_unicode(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: сохраняет до NK_INPUT_MAX byte между `nk_input_begin` и `nk_input_end`.

  ```c
  void nk_input_unicode(struct nk_context*, nk_rune rune);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:18414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18414) · [LMX adapter: ui.lm2:5535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5535)

  Источник: [nuklear.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-941) · [LMX adapter: ui.lm2:5535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5535) · [nuklear.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-955) · [LMX adapter: ui.lm2:5535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5535)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_588a399f23546598).

  <a id="reading-method-capi_588a399f23546598"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`i`) | Сохранённое состояние ввода Nuklear, которое читают проверки. |
| `arg2` (`id`), `arg2` (`key`) | Id выбирает кнопку мыши, key — клавишу. Pressed/released проверяет переход состояния, down — текущее нажатие. |

- [`ui.nk_input_has_mouse_click`](../../docs/core_catalog/bindings/ui.lm2#L1912)

  **Форма вызова [`nk_input_has_mouse_click`](../../docs/core_catalog/bindings/ui.lm2#L1912):**

  ```lm2
  ui.nuklear\nk_input_has_mouse_click(input_arg1 input_arg2)
  ```

  <a id="worked-capi_f583d75d667aab78"></a>
  **Пример на LMX · `nk_input_has_mouse_click`**

  Сохраним ответ `nk_input_has_mouse_click` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :ui.nuklear\nk_bool ui.nuklear\nk_input_has_mouse_click(inputStructNkInput1 inputEnumNkButtons2)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [nuklear.h:18423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18423) · [LMX adapter: ui.lm2:1904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1904)

  Источник: [nuklear.h:4960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4960) · [LMX adapter: ui.lm2:1904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1904) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4955) · [LMX adapter: ui.lm2:1904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1904)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f583d75d667aab78).

  <a id="reading-method-capi_f583d75d667aab78"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_input_is_key_down`](../../docs/core_catalog/bindings/ui.lm2#L2018)

  **Форма вызова [`nk_input_is_key_down`](../../docs/core_catalog/bindings/ui.lm2#L2018):**

  ```lm2
  ui.nuklear\nk_input_is_key_down(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:18695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18695) · [LMX adapter: ui.lm2:2010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2010)

  Источник: [nuklear.h:4980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4980) · [LMX adapter: ui.lm2:2010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2010) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4955) · [LMX adapter: ui.lm2:2010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2010)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4e8dd2f6a89c5a4a).

  <a id="reading-method-capi_4e8dd2f6a89c5a4a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_input_is_key_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2025)

  **Форма вызова [`nk_input_is_key_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2025):**

  ```lm2
  ui.nuklear\nk_input_is_key_pressed(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:18675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18675) · [LMX adapter: ui.lm2:2010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2010)

  Источник: [nuklear.h:4978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4978) · [LMX adapter: ui.lm2:2010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2010) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4955) · [LMX adapter: ui.lm2:2010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2010)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9e704cbe91da003f).

  <a id="reading-method-capi_9e704cbe91da003f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_input_is_key_released`](../../docs/core_catalog/bindings/ui.lm2#L2032)

  **Форма вызова [`nk_input_is_key_released`](../../docs/core_catalog/bindings/ui.lm2#L2032):**

  ```lm2
  ui.nuklear\nk_input_is_key_released(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:18685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18685) · [LMX adapter: ui.lm2:2010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2010)

  Источник: [nuklear.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4979) · [LMX adapter: ui.lm2:2010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2010) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4955) · [LMX adapter: ui.lm2:2010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2010)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9d2de3c33ee982fd).

  <a id="reading-method-capi_9d2de3c33ee982fd"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_input_is_mouse_down`](../../docs/core_catalog/bindings/ui.lm2#L1919)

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

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_input_is_mouse_down`](../../docs/core_catalog/bindings/ui.lm2#L1919):**

  ```lm2
  ui.nuklear\nk_input_is_mouse_down(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:18647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18647) · [LMX adapter: ui.lm2:1904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1904)

  Источник: [nuklear.h:4975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4975) · [LMX adapter: ui.lm2:1904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1904) · [node_editor.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-335)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_74362c17943e7200).

  <a id="reading-method-capi_74362c17943e7200"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_input_is_mouse_moved`](../../docs/core_catalog/bindings/ui.lm2#L7819)

  **Форма вызова [`nk_input_is_mouse_moved`](../../docs/core_catalog/bindings/ui.lm2#L7819):**

  ```lm2
  ui.nuklear\nk_input_is_mouse_moved(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:18669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18669) · [LMX adapter: ui.lm2:7813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7813)

  Источник: [nuklear.h:4973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4973) · [LMX adapter: ui.lm2:7813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7813) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4955) · [LMX adapter: ui.lm2:7813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7813)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_528c2ca2d5124a46).

  <a id="reading-method-capi_528c2ca2d5124a46"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_input_is_mouse_pressed`](../../docs/core_catalog/bindings/ui.lm2#L1926)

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

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_input_is_mouse_pressed`](../../docs/core_catalog/bindings/ui.lm2#L1926):**

  ```lm2
  ui.nuklear\nk_input_is_mouse_pressed(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:18653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18653) · [LMX adapter: ui.lm2:1904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1904)

  Источник: [nuklear.h:4976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4976) · [LMX adapter: ui.lm2:1904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1904) · [overview.c:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-1498)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_68c2fd4c63cab2fa).

  <a id="reading-method-capi_68c2fd4c63cab2fa"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.nk_input_is_mouse_released`](../../docs/core_catalog/bindings/ui.lm2#L1933)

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

  Приложение предоставляет `nk_context`, обрабатывает ввод и рисует каждый кадр по полученным командам. Лицензия примера — MIT OR Unlicense.

  **Форма вызова [`nk_input_is_mouse_released`](../../docs/core_catalog/bindings/ui.lm2#L1933):**

  ```lm2
  ui.nuklear\nk_input_is_mouse_released(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:18663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18663) · [LMX adapter: ui.lm2:1904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1904)

  Источник: [nuklear.h:4977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4977) · [LMX adapter: ui.lm2:1904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1904) · [node_editor.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-259)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6c29172f4ff28a2b).

  <a id="reading-method-capi_6c29172f4ff28a2b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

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

- [`ui.ShowFileDialogWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L10425)

  Создайте и запустите диалог файла с указанными свойствами.

  **Форма вызова [`SDL_ShowFileDialogWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L10425):**

  ```lm2
  ui.sdl\ShowFileDialogWithProperties(input_type input_callback input_userdata input_props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот поддерживаемые свойства:

  - `SDL_PROP_FILE_DIALOG_FILTERS_POINTER`: pointer на список структур SDL_DialogFileFilter, которые будут использоваться в качестве фильтров для выбора на основе файлов. Игнорируется, если диалог представляет собой диалог "Open Folder".
  Если значение не NULL, array фильтров должен оставаться действительным, по крайней мере, до тех пор, пока не будет вызван callback.
  - `SDL_PROP_FILE_DIALOG_NFILTERS_NUMBER`: количество фильтров в array фильтров, если он существует.
  - `SDL_PROP_FILE_DIALOG_WINDOW_POINTER`: окно, для которого диалог должен быть модальным.
  - `SDL_PROP_FILE_DIALOG_LOCATION_STRING`: папка или файл по умолчанию, с которого начинается диалоговое окно.
  - `SDL_PROP_FILE_DIALOG_MANY_BOOLEAN`: true, чтобы позволить пользователю выбрать более одной записи.
  - `SDL_PROP_FILE_DIALOG_TITLE_STRING`: заголовок диалогового окна.
  - `SDL_PROP_FILE_DIALOG_ACCEPT_STRING`: метка, которую должна иметь кнопка принятия.
  - `SDL_PROP_FILE_DIALOG_CANCEL_STRING`: метка, которую должна иметь кнопка отмены.

  Обратите внимание, что каждая платформа может поддерживать или не поддерживать какое-либо из свойств.

  потокобезопасность: эту function следует вызывать только из main thread. callback может быть вызван из того же thread или из другого, в зависимости от ограничений OS.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_FileDialogType
  са: SDL_DialogFileCallback
  са: SDL_DialogFileFilter
  са: SDL_ShowOpenFileDialog
  са: SDL_ShowSaveFileDialog
  са: SDL_ShowOpenFolderDialog

  </details>

  **Реализация C:** [SDL_dialog.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fdialog%2FSDL_dialog.c&lang=ru#line-26)

  Источник: [SDL_dialog.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=ru#line-279) · [LMX adapter: ui.lm2:10413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10413) · [SDL_dialog.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=ru#line-326) · [LMX adapter: ui.lm2:10413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10413)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8badd6c6b18d578).

  <a id="reading-method-capi_c8badd6c6b18d578"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.ShowMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L10611)

  Создайте модальное окно сообщения.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ShowMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L10611):**

  ```lm2
  ui.sdl\ShowMessageBox(input_messageboxdata input_buttonid)
  ```

  <a id="worked-capi_02c36f684424171f"></a>
  **Пример на LMX · `SDL_ShowMessageBox`**

  Сохраним ответ `ShowMessageBox` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool ui.sdl\ShowMessageBox(messageboxdata buttonid)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если ваши потребности несложны, возможно, будет проще использовать SDL_ShowSimpleMessageBox.

  Эту function следует вызывать в thread, создавшем родительское окно, или в main thread, если у окна сообщений нет родителя. Он будет блокировать выполнение этого thread до тех пор, пока пользователь не нажмет кнопку или не закроет окно сообщения.

  Эту function можно вызвать в любое время, даже до SDL_Init(). Это делает его полезным для сообщения об ошибках, таких как невозможность создания средства рендеринга или context OpenGL.

  В X11, SDL  создается собственное диалоговое окно с примитивами X11 вместо формального набора инструментов, такого как GTK+ или Qt.

  Обратите внимание: если SDL_Init() завершится ошибкой из-за отсутствия доступного целевого видео, эта function, скорее всего, завершится ошибкой по тем же причинам. Если это вас беспокоит, проверьте return value этой function и, если можете, вернитесь к записи в stderr.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ShowSimpleMessageBox

  </details>

  **Реализация C:** [SDL_video.c:5975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5975)

  Источник: [SDL_messagebox.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_messagebox.h&lang=ru#line-141) · [LMX adapter: ui.lm2:10601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10601) · [SDL_messagebox.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_messagebox.h&lang=ru#line-177) · [LMX adapter: ui.lm2:10601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10601)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02c36f684424171f).

  <a id="reading-method-capi_02c36f684424171f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.ShowOpenFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10408)

  Отображает диалоговое окно, позволяющее пользователю выбрать файл в своей файловой системе.

  **Форма вызова [`SDL_ShowOpenFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10408):**

  ```lm2
  ui.sdl\ShowOpenFileDialog(input_callback input_userdata input_window input_filters input_nfilters input_default_location input_allow_many)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это асинхронная function; он немедленно вернется, и результат будет передан в callback.

  callback будет вызван со списком файлов, заканчивающихся нулем, выбранных пользователем. Список будет пустым, если пользователь отменил диалог, и будет NULL, если произошла ошибка.

  Обратите внимание, что callback может быть вызван из другого thread, отличного от того, в котором была вызвана function.

  В зависимости от платформы пользователю может быть разрешено вводить пути, которые еще не существуют.

  В Linux для диалогов могут потребоваться порталы XDG, для которых требуется DBus, для которого требуется цикл обработки событий. Приложения, которые не используют SDL для обработки событий, должны добавить вызов SDL_PumpEvents в свой основной цикл.

  потокобезопасность: эту function следует вызывать только из main thread. callback может быть вызван из того же thread или из другого, в зависимости от ограничений OS.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DialogFileCallback
  са: SDL_DialogFileFilter
  са: SDL_ShowSaveFileDialog
  са: SDL_ShowOpenFolderDialog
  са: SDL_ShowFileDialogWithProperties

  </details>

  **Реализация C:** [SDL_dialog.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fdialog%2FSDL_dialog.c&lang=ru#line-67)

  Источник: [SDL_dialog.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=ru#line-115) · [LMX adapter: ui.lm2:10384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10384) · [SDL_dialog.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=ru#line-166) · [LMX adapter: ui.lm2:10384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10384)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2287105fb45b2c39).

  <a id="reading-method-capi_2287105fb45b2c39"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.ShowOpenFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L10354)

  Отображает диалоговое окно, позволяющее пользователю выбрать папку в своей файловой системе.

  **Форма вызова [`SDL_ShowOpenFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L10354):**

  ```lm2
  ui.sdl\ShowOpenFolderDialog(input_callback input_userdata input_window input_default_location input_allow_many)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это асинхронная function; он немедленно вернется, и результат будет передан в callback.

  callback будет вызван со списком файлов, заканчивающихся нулем, выбранных пользователем. Список будет пустым, если пользователь отменил диалог, и будет NULL, если произошла ошибка.

  Обратите внимание, что callback может быть вызван из другого thread, отличного от того, в котором была вызвана function.

  В зависимости от платформы пользователю может быть разрешено вводить пути, которые еще не существуют.

  В Linux для диалогов могут потребоваться порталы XDG, для которых требуется DBus, для которого требуется цикл обработки событий. Приложения, которые не используют SDL для обработки событий, должны добавить вызов SDL_PumpEvents в свой основной цикл.

  потокобезопасность: эту function следует вызывать только из main thread. callback может быть вызван из того же thread или из другого, в зависимости от ограничений OS.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DialogFileCallback
  са: SDL_ShowOpenFileDialog
  са: SDL_ShowSaveFileDialog
  са: SDL_ShowFileDialogWithProperties

  </details>

  **Реализация C:** [SDL_dialog.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fdialog%2FSDL_dialog.c&lang=ru#line-112)

  Источник: [SDL_dialog.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=ru#line-217) · [LMX adapter: ui.lm2:10337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10337) · [SDL_dialog.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=ru#line-260) · [LMX adapter: ui.lm2:10337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10337)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d1bdfdf185259ed).

  <a id="reading-method-capi_7d1bdfdf185259ed"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.ShowSaveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10379)

  Отображает диалоговое окно, позволяющее пользователю выбрать новый или существующий файл в своей файловой системе.

  **Форма вызова [`SDL_ShowSaveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10379):**

  ```lm2
  ui.sdl\ShowSaveFileDialog(input_callback input_userdata input_window input_filters input_nfilters input_default_location)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это асинхронная function; он немедленно вернется, и результат будет передан в callback.

  callback будет вызван со списком файлов, заканчивающихся нулем, выбранных пользователем. Список будет пустым, если пользователь отменил диалог, и будет NULL, если произошла ошибка.

  Обратите внимание, что callback может быть вызван из другого thread, отличного от того, в котором была вызвана function.

  Выбранный файл может уже существовать, а может и не существовать.

  В Linux для диалогов могут потребоваться порталы XDG, для которых требуется DBus, для которого требуется цикл обработки событий. Приложения, которые не используют SDL для обработки событий, должны добавить вызов SDL_PumpEvents в свой основной цикл.

  потокобезопасность: эту function следует вызывать только из main thread. callback может быть вызван из того же thread или из другого, в зависимости от ограничений OS.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DialogFileCallback
  са: SDL_DialogFileFilter
  са: SDL_ShowOpenFileDialog
  са: SDL_ShowOpenFolderDialog
  са: SDL_ShowFileDialogWithProperties

  </details>

  **Реализация C:** [SDL_dialog.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fdialog%2FSDL_dialog.c&lang=ru#line-90)

  Источник: [SDL_dialog.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=ru#line-168) · [LMX adapter: ui.lm2:10359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10359) · [SDL_dialog.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=ru#line-215) · [LMX adapter: ui.lm2:10359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10359)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d899c41dee1cde08).

  <a id="reading-method-capi_d899c41dee1cde08"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.ShowSimpleMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L10442)

  Отображение простого модального окна сообщения.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ShowSimpleMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L10442):**

  ```lm2
  ui.sdl\ShowSimpleMessageBox(input_flags input_title input_message input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если ваши потребности не сложны, эта function предпочтительнее SDL_ShowMessageBox.

  `flags`  может быть любой из следующих:

  - `SDL_MESSAGEBOX_ERROR`: диалоговое окно ошибки.
  - `SDL_MESSAGEBOX_WARNING`: диалоговое окно с предупреждением.
  - `SDL_MESSAGEBOX_INFORMATION`: информационный диалог.

  Эту function следует вызывать в thread, создавшем родительское окно, или в main thread, если у окна сообщений нет родителя. Он будет блокировать выполнение этого thread до тех пор, пока пользователь не нажмет кнопку или не закроет окно сообщения.

  Эту function можно вызвать в любое время, даже до SDL_Init(). Это делает его полезным для сообщения об ошибках, таких как невозможность создания средства рендеринга или context OpenGL.

  В X11, SDL  создается собственное диалоговое окно с примитивами X11 вместо формального набора инструментов, такого как GTK+ или Qt.

  Обратите внимание: если SDL_Init() завершится ошибкой из-за отсутствия доступного целевого видео, эта function, скорее всего, завершится ошибкой по тем же причинам. Если это вас беспокоит, проверьте return value этой function и, если можете, вернитесь к записи в stderr.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ShowMessageBox

  </details>

  **Реализация C:** [SDL_video.c:6101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6101)

  Источник: [SDL_messagebox.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_messagebox.h&lang=ru#line-179) · [LMX adapter: ui.lm2:10430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10430) · [SDL_messagebox.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_messagebox.h&lang=ru#line-221) · [LMX adapter: ui.lm2:10430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10430)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_faab0f52fdcc3ee2).

  <a id="reading-method-capi_faab0f52fdcc3ee2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_beep`](../../docs/core_catalog/bindings/ui.lm2#L13740)

  если вы передадите "tinyfd_query" как aTitle, function не будут отображать диалоговые окна, но вернут 0 для консольного режима, 1 для графического режима. Затем tinyfd_response заполняется удерживающим раствором. возможные значения для tinyfd_response (все строчные) для графического режима: windows_wchar windows applescript kdialog zenity zenity3 yad matedialog shelementary qarma shanty boxer python2-tkinter python3-tkinter python-dbus perl-dbus gxmessage gmessage xmessage xdialog gdialog dunst для режима консоли: диалог Whiptail базовый ввод no_solution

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

  Пример использует системные диалоги Win32. Лицензия примера — Zlib.

  **Форма вызова [`tinyfd_beep`](../../docs/core_catalog/bindings/ui.lm2#L13740):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_beep()
  ```

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-738) · [tinyfiledialogs.c:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-4713)

  Источник: [tinyfiledialogs.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-120) · [LMX adapter: ui.lm2:13732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13732) · [tinyfiledialogs.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-132) · [LMX adapter: ui.lm2:13732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13732)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_b0dfe54c34813926).

  <a id="reading-method-capi_b0dfe54c34813926"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_colorChooser`](../../docs/core_catalog/bindings/ui.lm2#L13582)

  возвращает NULL при отмене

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

  В Windows открывается системный диалог. В POSIX используются внешняя программа диалога или консоль. Лицензия примера — Zlib.

  **Форма вызова [`tinyfd_colorChooser`](../../docs/core_catalog/bindings/ui.lm2#L13582):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_colorChooser(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
  ```

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3572) · [tinyfiledialogs.c:8063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-8063)

  Источник: [tinyfiledialogs.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-175) · [LMX adapter: ui.lm2:13567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13567) · [tinyfiledialogs.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-177) · [LMX adapter: ui.lm2:13567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13567)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_e09d422fd0a1f36f).

  <a id="reading-method-capi_e09d422fd0a1f36f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_colorChooserW`](../../docs/core_catalog/bindings/ui.lm2#L13663)

  только для Windows — версия utf-16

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

  Пример использует системные диалоги Win32. Лицензия примера — Zlib.

  **Форма вызова [`tinyfd_colorChooserW`](../../docs/core_catalog/bindings/ui.lm2#L13663):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_colorChooserW(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
  ```

  **Реализация C:** [tinyfiledialogs.c:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-2234)

  Источник: [tinyfiledialogs.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-239) · [LMX adapter: ui.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13648) · [tinyfiledialogs.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-240) · [LMX adapter: ui.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_21a08e64e3f97f8b).

  <a id="reading-method-capi_21a08e64e3f97f8b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_inputBox`](../../docs/core_catalog/bindings/ui.lm2#L13458)

  0 для отмены/нет, 1 для ок/да, 2 для нет в YesnoCancel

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

  В Windows открывается системный диалог. В POSIX используются внешняя программа диалога или консоль. Лицензия примера — Zlib.

  **Форма вызова [`tinyfd_inputBox`](../../docs/core_catalog/bindings/ui.lm2#L13458):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_inputBox(input_aTitle input_aMessage input_aDefaultInput)
  ```

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3249) · [tinyfiledialogs.c:6074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-6074)

  Источник: [tinyfiledialogs.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-146) · [LMX adapter: ui.lm2:13448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13448) · [tinyfiledialogs.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-148) · [LMX adapter: ui.lm2:13448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13448)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_bcc1bd1be52c7ed5).

  <a id="reading-method-capi_bcc1bd1be52c7ed5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_inputBoxW`](../../docs/core_catalog/bindings/ui.lm2#L13517)

  только для Windows — версия utf-16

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

  Пример использует системные диалоги Win32. Лицензия примера — Zlib.

  **Форма вызова [`tinyfd_inputBoxW`](../../docs/core_catalog/bindings/ui.lm2#L13517):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_inputBoxW(input_aTitle input_aMessage input_aDefaultInput)
  ```

  **Реализация C:** [tinyfiledialogs.c:1734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1734)

  Источник: [tinyfiledialogs.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-207) · [LMX adapter: ui.lm2:13507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13507) · [tinyfiledialogs.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-208) · [LMX adapter: ui.lm2:13507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13507)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_4353dd9aa618a7a4).

  <a id="reading-method-capi_4353dd9aa618a7a4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_mbcsTo16`](../../docs/core_catalog/bindings/ui.lm2#L13432)

  **Форма вызова [`tinyfd_mbcsTo16`](../../docs/core_catalog/bindings/ui.lm2#L13432):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_mbcsTo16(input_aMbcsString)
  ```

  **Реализация C:** [tinyfiledialogs.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-644)

  Источник: [tinyfiledialogs.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-81) · [LMX adapter: ui.lm2:13427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13427) · [tinyfiledialogs.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-644)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_20fbeff760ac15fe).

  <a id="reading-method-capi_20fbeff760ac15fe"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_mbcsTo8`](../../docs/core_catalog/bindings/ui.lm2#L13423)

  **Форма вызова [`tinyfd_mbcsTo8`](../../docs/core_catalog/bindings/ui.lm2#L13423):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_mbcsTo8(input_aMbcsString)
  ```

  **Реализация C:** [tinyfiledialogs.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-730)

  Источник: [tinyfiledialogs.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-82) · [LMX adapter: ui.lm2:13418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13418) · [tinyfiledialogs.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-730)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_2c675eb71d39ace1).

  <a id="reading-method-capi_2c675eb71d39ace1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_messageBox`](../../docs/core_catalog/bindings/ui.lm2#L13562)

  return имеет значение только для tinyfd_query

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

  В Windows открывается системный диалог. В POSIX используются внешняя программа диалога или консоль. Лицензия примера — Zlib.

  **Форма вызова [`tinyfd_messageBox`](../../docs/core_catalog/bindings/ui.lm2#L13562):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_messageBox(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
  ```

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3108) · [tinyfiledialogs.c:4784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-4784)

  Источник: [tinyfiledialogs.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-138) · [LMX adapter: ui.lm2:13549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13549) · [tinyfiledialogs.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-140) · [LMX adapter: ui.lm2:13549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13549)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_02ea26d88014973f).

  <a id="reading-method-capi_02ea26d88014973f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_messageBoxW`](../../docs/core_catalog/bindings/ui.lm2#L13681)

  только для Windows — версия utf-16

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

  Пример использует системные диалоги Win32. Лицензия примера — Zlib.

  **Форма вызова [`tinyfd_messageBoxW`](../../docs/core_catalog/bindings/ui.lm2#L13681):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_messageBoxW(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
  ```

  **Реализация C:** [tinyfiledialogs.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1069)

  Источник: [tinyfiledialogs.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-198) · [LMX adapter: ui.lm2:13668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13668) · [tinyfiledialogs.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-199) · [LMX adapter: ui.lm2:13668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13668)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_f5ec86f33f5034dc).

  <a id="reading-method-capi_f5ec86f33f5034dc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_notifyPopup`](../../docs/core_catalog/bindings/ui.lm2#L13471)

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

  В Windows открывается системный диалог. В POSIX используются внешняя программа диалога или консоль. Лицензия примера — Zlib.

  **Форма вызова [`tinyfd_notifyPopup`](../../docs/core_catalog/bindings/ui.lm2#L13471):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_notifyPopup(input_aTitle input_aMessage input_aIconType)
  ```

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3229) · [tinyfiledialogs.c:5819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-5819)

  Источник: [tinyfiledialogs.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-134) · [LMX adapter: ui.lm2:13462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13462) · [hello.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=ru#line-129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_e012504a5eed87b3).

  <a id="reading-method-capi_e012504a5eed87b3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_notifyPopupW`](../../docs/core_catalog/bindings/ui.lm2#L13530)

  только для Windows — версия utf-16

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

  Пример использует системные диалоги Win32. Лицензия примера — Zlib.

  **Форма вызова [`tinyfd_notifyPopupW`](../../docs/core_catalog/bindings/ui.lm2#L13530):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_notifyPopupW(input_aTitle input_aMessage input_aIconType)
  ```

  **Реализация C:** [tinyfiledialogs.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1545)

  Источник: [tinyfiledialogs.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-192) · [LMX adapter: ui.lm2:13521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13521) · [tinyfiledialogs.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-193) · [LMX adapter: ui.lm2:13521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13521)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_d760b37f9c1e3d0a).

  <a id="reading-method-capi_d760b37f9c1e3d0a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_openFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L13629)

  возвращает NULL при отмене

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

  В Windows открывается системный диалог. В POSIX используются внешняя программа диалога или консоль. Лицензия примера — Zlib.

  **Форма вызова [`tinyfd_openFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L13629):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_openFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
  ```

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3457) · [tinyfiledialogs.c:7146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-7146)

  Источник: [tinyfiledialogs.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-160) · [LMX adapter: ui.lm2:13609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13609) · [tinyfiledialogs.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-162) · [LMX adapter: ui.lm2:13609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13609)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_41c6386fe1198ce8).

  <a id="reading-method-capi_41c6386fe1198ce8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_openFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13706)

  только для Windows — версия utf-16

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

  Пример использует системные диалоги Win32. Лицензия примера — Zlib.

  **Форма вызова [`tinyfd_openFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13706):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_openFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
  ```

  **Реализация C:** [tinyfiledialogs.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1986)

  Источник: [tinyfiledialogs.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-222) · [LMX adapter: ui.lm2:13686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13686) · [tinyfiledialogs.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-223) · [LMX adapter: ui.lm2:13686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13686)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_333133fe17df35b0).

  <a id="reading-method-capi_333133fe17df35b0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_saveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L13604)

  возвращает NULL при отмене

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

  В Windows открывается системный диалог. В POSIX используются внешняя программа диалога или консоль. Лицензия примера — Zlib.

  **Форма вызова [`tinyfd_saveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L13604):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_saveFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
  ```

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3387) · [tinyfiledialogs.c:6672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-6672)

  Источник: [tinyfiledialogs.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-152) · [LMX adapter: ui.lm2:13587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13587) · [tinyfiledialogs.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-154) · [LMX adapter: ui.lm2:13587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13587)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_e20e409a0e200ba2).

  <a id="reading-method-capi_e20e409a0e200ba2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_saveFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13728)

  только для Windows — версия utf-16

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

  Пример использует системные диалоги Win32. Лицензия примера — Zlib.

  **Форма вызова [`tinyfd_saveFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13728):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_saveFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
  ```

  **Реализация C:** [tinyfiledialogs.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1884)

  Источник: [tinyfiledialogs.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-213) · [LMX adapter: ui.lm2:13711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13711) · [tinyfiledialogs.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-214) · [LMX adapter: ui.lm2:13711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13711)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_29af67c2bc7f1e25).

  <a id="reading-method-capi_29af67c2bc7f1e25"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_selectFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L13444)

  возвращает NULL при отмене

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

  В Windows открывается системный диалог. В POSIX используются внешняя программа диалога или консоль. Лицензия примера — Zlib.

  **Форма вызова [`tinyfd_selectFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L13444):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_selectFolderDialog(input_aTitle input_aDefaultPath)
  ```

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3522) · [tinyfiledialogs.c:7736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-7736)

  Источник: [tinyfiledialogs.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-170) · [LMX adapter: ui.lm2:13436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13436) · [tinyfiledialogs.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-172) · [LMX adapter: ui.lm2:13436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13436)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_b64f9f1d81d3e561).

  <a id="reading-method-capi_b64f9f1d81d3e561"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_selectFolderDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13503)

  только для Windows — версия utf-16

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

  Пример использует системные диалоги Win32. Лицензия примера — Zlib.

  **Форма вызова [`tinyfd_selectFolderDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13503):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_selectFolderDialogW(input_aTitle input_aDefaultPath)
  ```

  **Реализация C:** [tinyfiledialogs.c:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-2183)

  Источник: [tinyfiledialogs.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-233) · [LMX adapter: ui.lm2:13495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13495) · [tinyfiledialogs.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-234) · [LMX adapter: ui.lm2:13495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13495)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_36a58701e7a7ff56).

  <a id="reading-method-capi_36a58701e7a7ff56"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_utf16to8`](../../docs/core_catalog/bindings/ui.lm2#L13539)

  **Форма вызова [`tinyfd_utf16to8`](../../docs/core_catalog/bindings/ui.lm2#L13539):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_utf16to8(input_aUtf16string)
  ```

  **Реализация C:** [tinyfiledialogs.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-712)

  Источник: [tinyfiledialogs.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-84) · [LMX adapter: ui.lm2:13534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13534) · [tinyfiledialogs.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-712)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_9747372ede1a9e45).

  <a id="reading-method-capi_9747372ede1a9e45"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_utf16toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L13544)

  **Форма вызова [`tinyfd_utf16toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L13544):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_utf16toMbcs(input_aUtf16string)
  ```

  **Реализация C:** [tinyfiledialogs.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-686)

  Источник: [tinyfiledialogs.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-80) · [LMX adapter: ui.lm2:13534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13534) · [tinyfiledialogs.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-686)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_fc4e34a691923208).

  <a id="reading-method-capi_fc4e34a691923208"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_utf8to16`](../../docs/core_catalog/bindings/ui.lm2#L13490)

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

  В Windows открывается системный диалог. В POSIX используются внешняя программа диалога или консоль. Лицензия примера — Zlib.

  **Форма вызова [`tinyfd_utf8to16`](../../docs/core_catalog/bindings/ui.lm2#L13490):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_utf8to16(input_aUtf8string)
  ```

  **Реализация C:** [tinyfiledialogs.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-662)

  Источник: [tinyfiledialogs.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-83) · [LMX adapter: ui.lm2:13485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13485) · [hello.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=ru#line-176)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_a20e1a759424b96a).

  <a id="reading-method-capi_a20e1a759424b96a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_utf8toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L13481)

  Вот несколько function, которые помогут вам конвертировать UTF-16 UTF-8 MBSC

  **Форма вызова [`tinyfd_utf8toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L13481):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_utf8toMbcs(input_aUtf8string)
  ```

  **Реализация C:** [tinyfiledialogs.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-704)

  Источник: [tinyfiledialogs.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-78) · [LMX adapter: ui.lm2:13475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13475) · [tinyfiledialogs.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-79) · [LMX adapter: ui.lm2:13475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13475)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_a2874539e7fd246d).

  <a id="reading-method-capi_a2874539e7fd246d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

ACharVariableName или aIntVariableName — имя глобального строкового или целочисленного параметра tinyfiledialogs, значение которого запрашивается.

- [`ui.tinyfd_getGlobalChar`](../../docs/core_catalog/bindings/ui.lm2#L13403)

  ********** Функции 3 для C# (вам это не нужно в C или C++):

  **Форма вызова [`tinyfd_getGlobalChar`](../../docs/core_catalog/bindings/ui.lm2#L13403):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_getGlobalChar(input_aCharVariableName)
  ```

  <a id="worked-capi_2f500e747cc363d4"></a>
  **Пример на LMX · `tinyfd_getGlobalChar`**

  Сохраним адрес, возвращённый `tinyfd_getGlobalChar`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char ui.tinyfiledialogs\tinyfd_getGlobalChar(aCharVariableName)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [tinyfiledialogs.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-488)

  Источник: [tinyfiledialogs.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-90) · [LMX adapter: ui.lm2:13396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13396) · [tinyfiledialogs.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-91) · [LMX adapter: ui.lm2:13396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13396)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_2f500e747cc363d4).

  <a id="reading-method-capi_2f500e747cc363d4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L13414)

  возвращает -1 при ошибке

  **Форма вызова [`tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L13414):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_getGlobalInt(input_aIntVariableName)
  ```

  **Реализация C:** [tinyfiledialogs.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-498)

  Источник: [tinyfiledialogs.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-92) · [LMX adapter: ui.lm2:13407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13407) · [tinyfiledialogs.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-498)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_5ac89950768b6cae).

  <a id="reading-method-capi_5ac89950768b6cae"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

  <a id="scenario-more_systems_tinyfd_console_settings"></a>
  **Временно выбрать консольный режим диалогов**

  Сохраним настройку tinyfd_forceConsole и включим консольный режим для последующего вызова диалога. Обращение по имени позволяет настроить библиотеку через её публичные функции.

  ```lm3
  include: "../bindings/ui.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsTinyfdConsoleSettings:
      return: int
      run:
          original :int ui.tinyfiledialogs\tinyfd_getGlobalInt("tinyfd_forceConsole")
          standard.assert(original >= 0)
          standard.assert(ui.tinyfiledialogs\tinyfd_setGlobalInt("tinyfd_forceConsole" 1) = 1)
          standard.assert(ui.tinyfiledialogs\tinyfd_getGlobalInt("tinyfd_forceConsole") = 1)
          standard.assert(ui.tinyfiledialogs\tinyfd_setGlobalInt("unknown_setting" 1) = -1)
          standard.assert(ui.tinyfiledialogs\tinyfd_setGlobalInt("tinyfd_forceConsole" original) = original)
          standard.assert(ui.tinyfiledialogs\tinyfd_getGlobalInt("tinyfd_forceConsole") = original)
          standard.puts("dialog console preference set and restored")
          return: 0
  ```

  Чтение возвращает установленное значение 1. Неизвестное имя отвергается значением −1, а исходная настройка восстанавливается.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinyfd_console_settings.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinyfd_console_settings.lm3&lang=ru&ref=main#line-1)

<a id="example-capi_5ac89950768b6cae"></a>
#### Пример на LMX · `tinyfd_getGlobalInt`

Запросим настройку диалогов по имени `lmx_unknown_option`. Имя передаётся строкой C.

```lm2
UnknownOption:
    const: name :@char
    return: int
    run:
        option :int ui.tinyfiledialogs\tinyfd_getGlobalInt(name)
        return: option = -1
```

Для неизвестного имени библиотека возвращает −1. Этот случай стоит отличать от настройки со значением 0.

[`tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_5ac89950768b6cae) · [Исходные данные](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2#L46) · [Проверка вызова](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2#L59)

**Практические примеры**

- [Временно выбрать консольный режим диалогов](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#scenario-more_systems_tinyfd_console_settings)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

AIntVariableName — имя глобального целочисленного параметра tinyfiledialogs; aValue — новое значение.

- [`ui.tinyfd_setGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L13643)

  возвращает -1 при ошибке

  **Форма вызова [`tinyfd_setGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L13643):**

  ```lm2
  ui.tinyfiledialogs\tinyfd_setGlobalInt(input_aIntVariableName input_aValue)
  ```

  <a id="worked-capi_320c029b6afce95d"></a>
  **Пример на LMX · `tinyfd_setGlobalInt`**

  Сверим ответ `tinyfd_setGlobalInt` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := ui.tinyfiledialogs\tinyfd_setGlobalInt(aIntVariableName aValue)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [tinyfiledialogs.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-513)

  Источник: [tinyfiledialogs.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-93) · [LMX adapter: ui.lm2:13634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13634) · [tinyfiledialogs.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-513)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_320c029b6afce95d).

  <a id="reading-method-capi_320c029b6afce95d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

<a id="purpose-clipboard"></a>
## Буфер обмена

Операции передают данные между приложением и системным буфером обмена.

| Аргументы | Назначение и применение |
| --- | --- |
| `mime_type`, `size` | Mime_type выбирает формат данных; GetClipboardData возвращает буфер и записывает его длину в байтах через size. |
| `callback`, `cleanup`, `userdata` | Callback предоставляет данные по запросу, cleanup освобождает принадлежащие приложению ресурсы; оба получают userdata. |
| `num_mime_types`, `mime_types` | При SetClipboardData это входной список форматов и число элементов. В GetClipboardMimeTypes num_mime_types — выходная длина возвращённого списка. |
| `text` | Входной текст, помещаемый в буфер обмена или primary selection. |

- [`ui.ClearClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10643)

  Очистите данные буфера обмена.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ClearClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10643):**

  ```lm2
  ui.sdl\ClearClipboardData()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetClipboardData

  </details>

  **Реализация C:** [SDL_clipboard.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-166)

  Источник: [SDL_clipboard.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-257) · [LMX adapter: ui.lm2:10636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10636) · [SDL_clipboard.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-269) · [LMX adapter: ui.lm2:10636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10636)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fea59071df487bc).

  <a id="reading-method-capi_9fea59071df487bc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.GetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10457)

  Получите данные из буфера обмена для данного type mime.

  **Результат:** извлеченный buffer данных или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10457):**

  ```lm2
  ui.sdl\GetClipboardData(input_mime_type input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Размер текстовых данных не включает терминатор, но текст гарантированно завершается нулем.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasClipboardData
  са: SDL_SetClipboardData

  </details>

  **Реализация C:** [SDL_clipboard.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-196)

  Источник: [SDL_clipboard.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-271) · [LMX adapter: ui.lm2:10447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10447) · [SDL_clipboard.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-290) · [LMX adapter: ui.lm2:10447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d4626bc4f00b44b4).

  <a id="reading-method-capi_d4626bc4f00b44b4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.GetClipboardMimeTypes`](../../docs/core_catalog/bindings/ui.lm2#L10849)

  Получите список type mime, доступных в буфере обмена.

  **Результат:** array string с нулевым завершением type mime или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetClipboardMimeTypes`](../../docs/core_catalog/bindings/ui.lm2#L10849):**

  ```lm2
  ui.sdl\GetClipboardMimeTypes(input_num_mime_types)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetClipboardData

  </details>

  **Реализация C:** [SDL_clipboard.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-303)

  Источник: [SDL_clipboard.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-308) · [LMX adapter: ui.lm2:10841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10841) · [SDL_clipboard.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-323) · [LMX adapter: ui.lm2:10841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10841)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0661b3006e44e296).

  <a id="reading-method-capi_0661b3006e44e296"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.GetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10668)

  Получите текст UTF-8  из буфера обмена.

  **Результат:** текст буфера обмена в случае успеха или пустая string в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10668):**

  ```lm2
  ui.sdl\GetClipboardText()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает пустую string, если для копии содержимого буфера обмена недостаточно memory.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasClipboardText
  са: SDL_SetClipboardText

  </details>

  **Реализация C:** [SDL_clipboard.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-372)

  Источник: [SDL_clipboard.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-106) · [LMX adapter: ui.lm2:10660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10660) · [SDL_clipboard.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-123) · [LMX adapter: ui.lm2:10660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10660)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a9544d9e73ce07f5).

  <a id="reading-method-capi_a9544d9e73ce07f5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.GetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10676)

  Получите UTF-8 text из основного выбора.

  **Результат:** основной текст выбора в случае успеха или пустая string в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10676):**

  ```lm2
  ui.sdl\GetPrimarySelectionText()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает пустую string, если для копии содержимого первичного выделения недостаточно memory.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasPrimarySelectionText
  са: SDL_SetPrimarySelectionText

  </details>

  **Реализация C:** [SDL_clipboard.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-449)

  Источник: [SDL_clipboard.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-155) · [LMX adapter: ui.lm2:10660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10660) · [SDL_clipboard.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-172) · [LMX adapter: ui.lm2:10660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10660)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ab9496296345ea8).

  <a id="reading-method-capi_8ab9496296345ea8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.HasClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10270)

  Запросить, есть ли в буфере обмена данные для указанного type mime.

  **Результат:** true, если в буфере обмена существуют данные для указанного type mime, и false, если нет.

  **Форма вызова [`SDL_HasClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10270):**

  ```lm2
  ui.sdl\HasClipboardData(input_mime_type)
  ```

  <a id="worked-capi_e638e5dbaeef4456"></a>
  **Пример на LMX · `SDL_HasClipboardData`**

  Сохраним ответ `HasClipboardData` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool ui.sdl\HasClipboardData(mime_type)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetClipboardData
  са: SDL_GetClipboardData

  </details>

  **Реализация C:** [SDL_clipboard.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-247)

  Источник: [SDL_clipboard.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-292) · [LMX adapter: ui.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10263) · [SDL_clipboard.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-306) · [LMX adapter: ui.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10263)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e638e5dbaeef4456).

  <a id="reading-method-capi_e638e5dbaeef4456"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.HasClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10650)

  Запросить, существует ли буфер обмена и содержит ли он непустую текстовую string.

  **Результат:** true, если в буфере обмена есть текст, или false, если его нет.

  **Форма вызова [`SDL_HasClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10650):**

  ```lm2
  ui.sdl\HasClipboardText()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetClipboardText
  са: SDL_SetClipboardText

  </details>

  **Реализация C:** [SDL_clipboard.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-400)

  Источник: [SDL_clipboard.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-125) · [LMX adapter: ui.lm2:10636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10636) · [SDL_clipboard.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-137) · [LMX adapter: ui.lm2:10636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10636)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8c0e017ed255deb).

  <a id="reading-method-capi_e8c0e017ed255deb"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.HasPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10657)

  Запросить, существует ли основной выбор и содержит ли он непустую текстовую string.

  **Результат:** true, если основной выбор содержит текст, или false, если его нет.

  **Форма вызова [`SDL_HasPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10657):**

  ```lm2
  ui.sdl\HasPrimarySelectionText()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPrimarySelectionText
  са: SDL_SetPrimarySelectionText

  </details>

  **Реализация C:** [SDL_clipboard.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-469)

  Источник: [SDL_clipboard.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-174) · [LMX adapter: ui.lm2:10636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10636) · [SDL_clipboard.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-187) · [LMX adapter: ui.lm2:10636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10636)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5b3ee6e4002f4dbd).

  <a id="reading-method-capi_5b3ee6e4002f4dbd"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.SetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10332)

  Предоставьте данные буфера обмена OS.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10332):**

  ```lm2
  ui.sdl\SetClipboardData(input_callback input_cleanup input_userdata input_mime_types input_num_mime_types)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сообщите операционной системе, что приложение предлагает данные буфера обмена для каждого из предоставленных type mime. Как только другое приложение запрашивает данные, будет вызвана callback, позволяющая ему сгенерировать и ответить данными для запрошенного type mime.

  Размер текстовых данных не включает в себя терминатор, и текст не обязательно должен заканчиваться нулем (например, вы можете напрямую скопировать часть документа).

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ClearClipboardData
  са: SDL_GetClipboardData
  са: SDL_HasClipboardData

  </details>

  **Реализация C:** [SDL_clipboard.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-96)

  Источник: [SDL_clipboard.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-224) · [LMX adapter: ui.lm2:10317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10317) · [SDL_clipboard.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-255) · [LMX adapter: ui.lm2:10317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10317)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9ada8f6ba9992000).

  <a id="reading-method-capi_9ada8f6ba9992000"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.SetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10281)

  Поместите UTF-8 text в буфер обмена.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10281):**

  ```lm2
  ui.sdl\SetClipboardText(input_text)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetClipboardText
  са: SDL_HasClipboardText

  </details>

  **Реализация C:** [SDL_clipboard.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-354)

  Источник: [SDL_clipboard.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-90) · [LMX adapter: ui.lm2:10274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10274) · [SDL_clipboard.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-104) · [LMX adapter: ui.lm2:10274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10274)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_970dffee0f3123f1).

  <a id="reading-method-capi_970dffee0f3123f1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.SetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10288)

  Поместите UTF-8 text в основной выбор.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10288):**

  ```lm2
  ui.sdl\SetPrimarySelectionText(input_text)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Основной текст выбора

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPrimarySelectionText
  са: SDL_HasPrimarySelectionText

  </details>

  **Реализация C:** [SDL_clipboard.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-421)

  Источник: [SDL_clipboard.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-419) · [SDL_clipboard.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-139) · [LMX adapter: ui.lm2:10274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10274)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8a3eff3adfa3d1c).

  <a id="reading-method-capi_d8a3eff3adfa3d1c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

<a id="purpose-tray"></a>
## Область уведомлений

Значок и меню связывают приложение с областью уведомлений рабочего окружения.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `entry` | Пункт системного tray menu для вызова действия или удаления. |
| `menu`, `pos`, `label`, `flags` | Menu — назначение нового пункта; pos — индекс вставки, -1 добавляет в конец. Label — UTF-8 подпись либо NULL для разделителя; flags задаёт вид и состояние пункта. |

- [`ui.ClickTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L10794)

  Имитировать щелчок по входу в лоток.

  **Форма вызова [`SDL_ClickTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L10794):**

  ```lm2
  ui.sdl\ClickTrayEntry(input_entry)
  ```

  <a id="worked-capi_230a5b09d3b76da9"></a>
  **Пример на LMX · `SDL_ClickTrayEntry`**

  Посчитаем вызовы `ClickTrayEntry` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui.sdl\ClickTrayEntry(entry)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-117) · [unix/SDL_tray.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-690) · [windows/SDL_tray.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-677)

  Источник: [SDL_tray.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-443) · [LMX adapter: ui.lm2:10789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10789) · [SDL_tray.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-453) · [LMX adapter: ui.lm2:10789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10789)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_230a5b09d3b76da9).

  <a id="reading-method-capi_230a5b09d3b76da9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.InsertTrayEntryAt`](../../docs/core_catalog/bindings/ui.lm2#L10557)

  Вставьте запись лотка в заданное положение.

  **Результат:** вновь созданная запись или NULL, если pos выходит за пределы.

  **Форма вызова [`SDL_InsertTrayEntryAt`](../../docs/core_catalog/bindings/ui.lm2#L10557):**

  ```lm2
  ui.sdl\InsertTrayEntryAt(input_menu input_pos input_label input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если метка NULL, запись будет разделителем. Многие function не будут работать для записи, которая является разделителем.

  Запись не обязательно уничтожать; он будет уничтожен вместе с лотком.

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_TrayEntryFlags
  са: SDL_GetTrayEntries
  са: SDL_RemoveTrayEntry
  са: SDL_GetTrayEntryParent

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-79) · [unix/SDL_tray.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-502) · [windows/SDL_tray.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-478)

  Источник: [SDL_tray.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-284) · [LMX adapter: ui.lm2:10543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10543) · [SDL_tray.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-310) · [LMX adapter: ui.lm2:10543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10543)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_308f7972024f983d).

  <a id="reading-method-capi_308f7972024f983d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.RemoveTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L10800)

  Удаляет запись в лотке.

  **Форма вызова [`SDL_RemoveTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L10800):**

  ```lm2
  ui.sdl\RemoveTrayEntry(input_entry)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTrayEntries
  са: SDL_InsertTrayEntryAt

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-75) · [unix/SDL_tray.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-462) · [windows/SDL_tray.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-438)

  Источник: [SDL_tray.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-269) · [LMX adapter: ui.lm2:10789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10789) · [SDL_tray.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-282) · [LMX adapter: ui.lm2:10789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10789)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa29e6af81bb8d3c).

  <a id="reading-method-capi_fa29e6af81bb8d3c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.UpdateTrays`](../../docs/core_catalog/bindings/ui.lm2#L10702)

  Обновите лотки.

  **Форма вызова [`SDL_UpdateTrays`](../../docs/core_catalog/bindings/ui.lm2#L10702):**

  ```lm2
  ui.sdl\UpdateTrays()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вызывается автоматически event loop и необходимо только в том случае, если вы используете лотки, но не обрабатываете события SDL.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-28) · [unix/SDL_tray.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-235) · [windows/SDL_tray.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-221)

  Источник: [SDL_tray.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-526) · [LMX adapter: ui.lm2:10691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10691) · [SDL_tray.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-536) · [LMX adapter: ui.lm2:10691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10691)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c1910ac07e6f653).

  <a id="reading-method-capi_0c1910ac07e6f653"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `icon`, `tooltip` | Изображение и подсказка нового значка в системном tray. |
| `tray`, `entry` | Tray владеет корневым menu, entry — создаваемым submenu. |

- [`ui.CreateTray`](../../docs/core_catalog/bindings/ui.lm2#L10489)

  Создайте значок для размещения на панели задач операционной системы или аналогичный.

  **Результат:** Недавно созданный значок на панели задач.

  **Форма вызова [`SDL_CreateTray`](../../docs/core_catalog/bindings/ui.lm2#L10489):**

  ```lm2
  ui.sdl\CreateTray(input_icon input_tooltip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Многие платформы советуют не использовать системный трей, если постоянство не является необходимой функцией. Избегайте ненужного создания значка на панели задач, поскольку пользователю может показаться, что он загромождает интерфейс.

  Для использования значков в трее требуется видеоподсистема.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateTrayMenu
  са: SDL_GetTrayMenu
  са: SDL_DestroyTray

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-32) · [unix/SDL_tray.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-242) · [windows/SDL_tray.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-270)

  Источник: [SDL_tray.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-99) · [LMX adapter: ui.lm2:10479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10479) · [SDL_tray.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-121) · [LMX adapter: ui.lm2:10479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10479)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a15d25fef74406e3).

  <a id="reading-method-capi_a15d25fef74406e3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.CreateTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L10714)

  Создайте меню для системного трея.

  **Результат:** вновь созданное меню.

  **Форма вызова [`SDL_CreateTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L10714):**

  ```lm2
  ui.sdl\CreateTrayMenu(input_tray)
  ```

  <a id="worked-capi_edf31518af32e891"></a>
  **Пример на LMX · `SDL_CreateTrayMenu`**

  Сохраним адрес, возвращённый `CreateTrayMenu`, и проверим его перед обращением к данным.

  ```lm2
  address :@ui.sdl\SDL_TrayMenu ui.sdl\CreateTrayMenu(tray)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это следует вызывать не чаще одного раза для каждого значка в трее.

  Эта function делает то же самое, что и SDL_CreateTraySubmenu(), за исключением того, что она принимает SDL_Tray вместо SDL_TrayEntry.

  Меню не нужно уничтожать; он будет уничтожен вместе с лотком.

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateTray
  са: SDL_GetTrayMenu
  са: SDL_GetTrayMenuParentTray

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-46) · [unix/SDL_tray.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-359) · [windows/SDL_tray.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-370)

  Источник: [SDL_tray.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-153) · [LMX adapter: ui.lm2:10707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10707) · [SDL_tray.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-175) · [LMX adapter: ui.lm2:10707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10707)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edf31518af32e891).

  <a id="reading-method-capi_edf31518af32e891"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.CreateTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L10771)

  Создайте подменю для записи на панели задач.

  **Результат:** вновь созданное меню.

  **Форма вызова [`SDL_CreateTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L10771):**

  ```lm2
  ui.sdl\CreateTraySubmenu(input_entry)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот вызов следует вызывать не чаще одного раза для каждой записи в лотке.

  Эта function делает то же самое, что и SDL_CreateTrayMenu, за исключением того, что она принимает SDL_TrayEntry вместо SDL_Tray.

  Меню не нужно уничтожать; он будет уничтожен вместе с лотком.

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_InsertTrayEntryAt
  са: SDL_GetTraySubmenu
  са: SDL_GetTrayMenuParentEntry

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-58) · [unix/SDL_tray.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-398) · [windows/SDL_tray.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-400)

  Источник: [SDL_tray.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-177) · [LMX adapter: ui.lm2:10764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10764) · [SDL_tray.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-199) · [LMX adapter: ui.lm2:10764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10764)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8a61631a186ff30).

  <a id="reading-method-capi_d8a61631a186ff30"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Tray — значок системного tray; DestroyTray освобождает его вместе с принадлежащими ему menu и пунктами.

- [`ui.DestroyTray`](../../docs/core_catalog/bindings/ui.lm2#L10730)

  Уничтожает object лотка.

  **Форма вызова [`SDL_DestroyTray`](../../docs/core_catalog/bindings/ui.lm2#L10730):**

  ```lm2
  ui.sdl\DestroyTray(input_tray)
  ```

  <a id="worked-capi_3799887095b125bf"></a>
  **Пример на LMX · `SDL_DestroyTray`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      ui.sdl\DestroyTray(tray)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `DestroyTray`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это также уничтожает все связанные меню и записи.

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateTray

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-139) · [unix/SDL_tray.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-730) · [windows/SDL_tray.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-722)

  Источник: [SDL_tray.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-455) · [LMX adapter: ui.lm2:10725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10725) · [SDL_tray.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-469) · [LMX adapter: ui.lm2:10725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10725)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3799887095b125bf).

  <a id="reading-method-capi_3799887095b125bf"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `menu`, `entry`, `tray` | Объект, чьи подпись, состояние, родитель или вложенное menu запрашиваются. |
| `count` | Выходное число пунктов в массиве, возвращаемом GetTrayEntries. |

- [`ui.GetTrayEntries`](../../docs/core_catalog/bindings/ui.lm2#L10572)

  Возвращает список записей в меню по порядку.

  **Результат:** список записей в данном меню, завершающийся NULL. pointer становится недействительным при вызове любой function, которая вставляет или удаляет записи в меню.

  **Форма вызова [`SDL_GetTrayEntries`](../../docs/core_catalog/bindings/ui.lm2#L10572):**

  ```lm2
  ui.sdl\GetTrayEntries(input_menu input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RemoveTrayEntry
  са: SDL_InsertTrayEntryAt

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-69) · [unix/SDL_tray.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-449) · [windows/SDL_tray.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-425)

  Источник: [SDL_tray.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-249) · [LMX adapter: ui.lm2:10562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10562) · [SDL_tray.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-267) · [LMX adapter: ui.lm2:10562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10562)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52d5000c1990d9ef).

  <a id="reading-method-capi_52d5000c1990d9ef"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.GetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L10753)

  Проверяет, проверена ли запись.

  **Результат:** true, если запись проверена; ложь в противном случае.

  **Форма вызова [`SDL_GetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L10753):**

  ```lm2
  ui.sdl\GetTrayEntryChecked(input_entry)
  ```

  <a id="worked-capi_0a2d477ff57362d6"></a>
  **Пример на LMX · `SDL_GetTrayEntryChecked`**

  Сохраним ответ `GetTrayEntryChecked` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool ui.sdl\GetTrayEntryChecked(entry)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запись должна быть создана с flag SDL_TRAYENTRY_CHECKBOX.

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTrayEntries
  са: SDL_InsertTrayEntryAt
  са: SDL_SetTrayEntryChecked

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-99) · [unix/SDL_tray.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-633) · [windows/SDL_tray.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-628)

  Источник: [SDL_tray.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-372) · [LMX adapter: ui.lm2:10746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10746) · [SDL_tray.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-389) · [LMX adapter: ui.lm2:10746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10746)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a2d477ff57362d6).

  <a id="reading-method-capi_0a2d477ff57362d6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.GetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L10760)

  Проверяет, включена ли запись.

  **Результат:** true, если запись включена; ложь в противном случае.

  **Форма вызова [`SDL_GetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L10760):**

  ```lm2
  ui.sdl\GetTrayEntryEnabled(input_entry)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTrayEntries
  са: SDL_InsertTrayEntryAt
  са: SDL_SetTrayEntryEnabled

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-108) · [unix/SDL_tray.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-663) · [windows/SDL_tray.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-652)

  Источник: [SDL_tray.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-408) · [LMX adapter: ui.lm2:10746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10746) · [SDL_tray.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-423) · [LMX adapter: ui.lm2:10746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10746)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40961cf49c36b7c3).

  <a id="reading-method-capi_40961cf49c36b7c3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.GetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L10742)

  Получает метку записи.

  **Результат:** метка записи в UTF-8 encoding.

  **Форма вызова [`SDL_GetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L10742):**

  ```lm2
  ui.sdl\GetTrayEntryLabel(input_entry)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если возвращаемое значение — NULL, запись является разделителем.

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTrayEntries
  са: SDL_InsertTrayEntryAt
  са: SDL_SetTrayEntryLabel

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-89) · [unix/SDL_tray.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-600) · [windows/SDL_tray.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-609)

  Источник: [SDL_tray.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-334) · [LMX adapter: ui.lm2:10735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10735) · [SDL_tray.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-351) · [LMX adapter: ui.lm2:10735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10735)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1dca80692455025f).

  <a id="reading-method-capi_1dca80692455025f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.GetTrayEntryParent`](../../docs/core_catalog/bindings/ui.lm2#L10778)

  Получает меню, содержащее определенную запись в трее.

  **Результат:** родительское меню.

  **Форма вызова [`SDL_GetTrayEntryParent`](../../docs/core_catalog/bindings/ui.lm2#L10778):**

  ```lm2
  ui.sdl\GetTrayEntryParent(input_entry)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_InsertTrayEntryAt

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-121) · [unix/SDL_tray.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-705) · [windows/SDL_tray.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-692)

  Источник: [SDL_tray.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-471) · [LMX adapter: ui.lm2:10764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10764) · [SDL_tray.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-484) · [LMX adapter: ui.lm2:10764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10764)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17ab70f30e0d21c8).

  <a id="reading-method-capi_17ab70f30e0d21c8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.GetTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L10721)

  Получает ранее созданное меню панели задач.

  **Результат:** вновь созданное меню.

  **Форма вызова [`SDL_GetTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L10721):**

  ```lm2
  ui.sdl\GetTrayMenu(input_tray)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вам следовало вызвать SDL_CreateTrayMenu() для object лотка. Эта function позволяет вам получить его снова позже.

  Эта function делает то же самое, что и SDL_GetTraySubmenu(), за исключением того, что она принимает SDL_Tray вместо SDL_TrayEntry.

  Меню не нужно уничтожать; он будет уничтожен вместе с лотком.

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateTray
  са: SDL_CreateTrayMenu

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-52) · [unix/SDL_tray.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-388) · [windows/SDL_tray.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-390)

  Источник: [SDL_tray.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-201) · [LMX adapter: ui.lm2:10707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10707) · [SDL_tray.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-223) · [LMX adapter: ui.lm2:10707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10707)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eb0e8ad859b8d7cb).

  <a id="reading-method-capi_eb0e8ad859b8d7cb"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.GetTrayMenuParentEntry`](../../docs/core_catalog/bindings/ui.lm2#L10823)

  Получает запись, для которой меню является подменю, если текущее меню является подменю.

  **Результат:** родительская запись или NULL, если это меню не является подменю.

  **Форма вызова [`SDL_GetTrayMenuParentEntry`](../../docs/core_catalog/bindings/ui.lm2#L10823):**

  ```lm2
  ui.sdl\GetTrayMenuParentEntry(input_menu)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Либо эта function, либо SDL_GetTrayMenuParentTray() вернет значение, отличное от NULL, для любого данного меню.

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateTraySubmenu
  са: SDL_GetTrayMenuParentTray

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-127) · [unix/SDL_tray.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-715) · [windows/SDL_tray.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-702)

  Источник: [SDL_tray.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-486) · [LMX adapter: ui.lm2:10816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10816) · [SDL_tray.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-504) · [LMX adapter: ui.lm2:10816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10816)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ec22f6f28c236c1).

  <a id="reading-method-capi_4ec22f6f28c236c1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.GetTrayMenuParentTray`](../../docs/core_catalog/bindings/ui.lm2#L10812)

  Получает область, для которой это меню является меню первого уровня, если текущее меню не является подменю.

  **Результат:** родительский лоток или NULL, если это меню является подменю.

  **Форма вызова [`SDL_GetTrayMenuParentTray`](../../docs/core_catalog/bindings/ui.lm2#L10812):**

  ```lm2
  ui.sdl\GetTrayMenuParentTray(input_menu)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Либо эта function, либо SDL_GetTrayMenuParentEntry() вернет значение, отличное от NULL, для любого данного меню.

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateTrayMenu
  са: SDL_GetTrayMenuParentEntry

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-133) · [unix/SDL_tray.c:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-720) · [windows/SDL_tray.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-712)

  Источник: [SDL_tray.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-506) · [LMX adapter: ui.lm2:10805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10805) · [SDL_tray.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-524) · [LMX adapter: ui.lm2:10805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10805)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b669bef41cb8cf07).

  <a id="reading-method-capi_b669bef41cb8cf07"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.GetTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L10785)

  Получает ранее созданное подменю записи лотка.

  **Результат:** вновь созданное меню.

  **Форма вызова [`SDL_GetTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L10785):**

  ```lm2
  ui.sdl\GetTraySubmenu(input_entry)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вам следовало вызвать SDL_CreateTraySubmenu() для object записи. Эта function позволяет вам получить его снова позже.

  Эта function делает то же самое, что и SDL_GetTrayMenu(), за исключением того, что она принимает SDL_TrayEntry вместо SDL_Tray.

  Меню не нужно уничтожать; он будет уничтожен вместе с лотком.

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_InsertTrayEntryAt
  са: SDL_CreateTraySubmenu

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-64) · [unix/SDL_tray.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-439) · [windows/SDL_tray.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-415)

  Источник: [SDL_tray.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-225) · [LMX adapter: ui.lm2:10764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10764) · [SDL_tray.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-247) · [LMX adapter: ui.lm2:10764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10764)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7490c721bb8c01b).

  <a id="reading-method-capi_d7490c721bb8c01b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `entry`, `checked`, `enabled`, `label` | Entry — пункт tray menu; setters задают отметку checked, доступность enabled или подпись label. |
| `callback`, `userdata` | Обработчик выбора пункта и данные для его вызова. |
| `tray`, `icon`, `tooltip` | Tray — изменяемый значок; icon заменяет изображение, tooltip — текст подсказки. |

- [`ui.SetTrayEntryCallback`](../../docs/core_catalog/bindings/ui.lm2#L10503)

  Устанавливает callback, который будет вызываться при выборе записи.

  **Форма вызова [`SDL_SetTrayEntryCallback`](../../docs/core_catalog/bindings/ui.lm2#L10503):**

  ```lm2
  ui.sdl\SetTrayEntryCallback(input_entry input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTrayEntries
  са: SDL_InsertTrayEntryAt

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-113) · [unix/SDL_tray.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-680) · [windows/SDL_tray.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-667)

  Источник: [SDL_tray.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-425) · [LMX adapter: ui.lm2:10494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10494) · [SDL_tray.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-441) · [LMX adapter: ui.lm2:10494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10494)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d14e02d37a6d4bb7).

  <a id="reading-method-capi_d14e02d37a6d4bb7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.SetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L10527)

  Устанавливает, проверяется ли запись.

  **Форма вызова [`SDL_SetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L10527):**

  ```lm2
  ui.sdl\SetTrayEntryChecked(input_entry input_checked)
  ```

  <a id="worked-capi_389d3166311dabee"></a>
  **Пример на LMX · `SDL_SetTrayEntryChecked`**

  Вызовем `SetTrayEntryChecked` только при изменении настроек.

  ```lm2
  if: settingsChanged
      ui.sdl\SetTrayEntryChecked(entry checked)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запись должна быть создана с flag SDL_TRAYENTRY_CHECKBOX.

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTrayEntries
  са: SDL_InsertTrayEntryAt
  са: SDL_GetTrayEntryChecked

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-95) · [unix/SDL_tray.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-618) · [windows/SDL_tray.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-619)

  Источник: [SDL_tray.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-353) · [LMX adapter: ui.lm2:10520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10520) · [SDL_tray.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-370) · [LMX adapter: ui.lm2:10520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10520)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_389d3166311dabee).

  <a id="reading-method-capi_389d3166311dabee"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.SetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L10538)

  Устанавливает, включена ли запись.

  **Форма вызова [`SDL_SetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L10538):**

  ```lm2
  ui.sdl\SetTrayEntryEnabled(input_entry input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTrayEntries
  са: SDL_InsertTrayEntryAt
  са: SDL_GetTrayEntryEnabled

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-104) · [unix/SDL_tray.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-650) · [windows/SDL_tray.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-643)

  Источник: [SDL_tray.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-391) · [LMX adapter: ui.lm2:10531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10531) · [SDL_tray.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-406) · [LMX adapter: ui.lm2:10531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10531)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f4937470efccb31).

  <a id="reading-method-capi_4f4937470efccb31"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.SetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L10515)

  Устанавливает метку записи.

  **Форма вызова [`SDL_SetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L10515):**

  ```lm2
  ui.sdl\SetTrayEntryLabel(input_entry input_label)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запись не может меняться между разделителем и обычной записью; то есть невозможно установить метку, отличную от NULL, для записи, которая имеет метку NULL (разделители), или установить метку NULL для записи, которая имеет метку, отличную от NULL. Если это произойдет, function автоматически выдаст ошибку.

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTrayEntries
  са: SDL_InsertTrayEntryAt
  са: SDL_GetTrayEntryLabel

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-85) · [unix/SDL_tray.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-587) · [windows/SDL_tray.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-581)

  Источник: [SDL_tray.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-312) · [LMX adapter: ui.lm2:10508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10508) · [SDL_tray.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-332) · [LMX adapter: ui.lm2:10508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee54994fe95c8c01).

  <a id="reading-method-capi_ee54994fe95c8c01"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.SetTrayIcon`](../../docs/core_catalog/bindings/ui.lm2#L10596)

  Обновляет значок значка на панели задач.

  **Форма вызова [`SDL_SetTrayIcon`](../../docs/core_catalog/bindings/ui.lm2#L10596):**

  ```lm2
  ui.sdl\SetTrayIcon(input_tray input_icon)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateTray

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-38) · [unix/SDL_tray.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-330) · [windows/SDL_tray.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-327)

  Источник: [SDL_tray.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-123) · [LMX adapter: ui.lm2:10589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10589) · [SDL_tray.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-136) · [LMX adapter: ui.lm2:10589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10589)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_18d42047e0c17b7c).

  <a id="reading-method-capi_18d42047e0c17b7c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`ui.SetTrayTooltip`](../../docs/core_catalog/bindings/ui.lm2#L10584)

  Обновляет подсказку значка на панели задач.

  **Форма вызова [`SDL_SetTrayTooltip`](../../docs/core_catalog/bindings/ui.lm2#L10584):**

  ```lm2
  ui.sdl\SetTrayTooltip(input_tray input_tooltip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateTray

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-42) · [unix/SDL_tray.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-354) · [windows/SDL_tray.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-353)

  Источник: [SDL_tray.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-138) · [LMX adapter: ui.lm2:10577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10577) · [SDL_tray.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-151) · [LMX adapter: ui.lm2:10577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10577)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80281af0ef82c1a7).

  <a id="reading-method-capi_80281af0ef82c1a7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
