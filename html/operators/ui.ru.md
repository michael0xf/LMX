# Пользовательский интерфейс

Пользовательский интерфейс — библиотеки microui, Nuklear, SDL 3 и tinyfiledialogs.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Интерфейс собирается из окон, размещения и элементов управления. В каждом кадре передают события ввода, строят нужные элементы и получают команды рисования; диалоги и буфер обмена связывают интерфейс с окружением пользователя.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| tinyfiledialogs | [Справка](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L13656) | Системные диалоги сообщений, выбора файла, папки и цвета. |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L9) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L916) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L10316) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`ui\GetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L11074)

  Получите текущий обработчик утверждений.

  **Результат:** SDL_AssertionHandler, который вызывается, когда срабатывает утверждение.

  **Форма вызова [`SDL_GetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L11074):**

  ```lm2
  ui\sdl\GetAssertionHandler(input_puserdata)
  ```

  <a id="worked-capi_73664eb88905c6fc"></a>
  **Пример на LMX · `SDL_GetAssertionHandler`**

  Соберём входные данные для `GetAssertionHandler` в одном описании метода.

  ```lm2
  ReadGetAssertionHandler:
      @@: puserdata
      return: ui\sdl\SDL_AssertionHandler
      run:
          return: ui\sdl\GetAssertionHandler(puserdata)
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

  Источник: [SDL_assert.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-627) · [Адаптер LMX: ui.lm2:11066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11066) · [SDL_assert.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-650) · [Адаптер LMX: ui.lm2:11066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11066)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73664eb88905c6fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetAssertionHandler](https://wiki.libsdl.org/SDL3/SDL_GetAssertionHandler) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L10926)

  Получите список всех ошибок утверждений.

  **Результат:** список всех неудачных утверждений или NULL, если список пуст. Эта memory не должна изменяться или освобождаться приложением. Этот pointer остается действительным до следующего вызова SDL_Quit() или SDL_ResetAssertionReport().

  **Форма вызова [`SDL_GetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L10926):**

  ```lm2
  ui\sdl\GetAssertionReport()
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

  Источник: [SDL_assert.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-652) · [Адаптер LMX: ui.lm2:10917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10917) · [SDL_assert.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-684) · [Адаптер LMX: ui.lm2:10917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10917)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_544d63b3f2934987).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetAssertionReport](https://wiki.libsdl.org/SDL3/SDL_GetAssertionReport) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetDefaultAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10860)

  Получите обработчик утверждений по умолчанию.

  **Результат:** SDL_AssertionHandler по умолчанию, который вызывается при срабатывании утверждения.

  **Форма вызова [`SDL_GetDefaultAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10860):**

  ```lm2
  ui\sdl\GetDefaultAssertionHandler()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это возвращает function pointer, которая вызывается по умолчанию при срабатывании утверждения. Это внутренняя function, предоставляемая SDL, которая используется для утверждений, когда SDL_SetAssertionHandler() не использовался для предоставления другой function.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAssertionHandler

  </details>

  **Реализация C:** [SDL_assert.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=ru#line-430)

  Источник: [SDL_assert.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-608) · [Адаптер LMX: ui.lm2:10853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10853) · [SDL_assert.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-625) · [Адаптер LMX: ui.lm2:10853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10853)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ccf9af9e3080c93).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDefaultAssertionHandler](https://wiki.libsdl.org/SDL3/SDL_GetDefaultAssertionHandler) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetPlatform`](../../docs/core_catalog/bindings/ui.lm2#L10871)

  Получите название платформы.

  **Результат:** название платформы. Если правильное имя платформы недоступно, возвращает string, начинающуюся с текста "Unknown".

  **Форма вызова [`SDL_GetPlatform`](../../docs/core_catalog/bindings/ui.lm2#L10871):**

  ```lm2
  ui\sdl\GetPlatform()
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

  Источник: [SDL.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-760) · [SDL_platform.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_platform.h&lang=ru#line-40) · [Адаптер LMX: ui.lm2:10863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10863)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3160bae6e7be0a26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPlatform](https://wiki.libsdl.org/SDL3/SDL_GetPlatform) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\mu_get_id`](../../docs/core_catalog/bindings/ui.lm2#L214)

  **Форма вызова [`mu_get_id`](../../docs/core_catalog/bindings/ui.lm2#L214):**

  ```lm2
  ui\microui\mu_get_id(input_ctx input_data input_size)
  ```

  **Реализация C:** [microui.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-230)

  Источник: [microui.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-224) · [Адаптер LMX: ui.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-205) · [microui.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-224) · [Адаптер LMX: ui.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_e77b5d299ed23b20).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:224 (microui: mu_get_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-224) · [Адаптер LMX: ui.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-205)

- [`ui\mu_pool_get`](../../docs/core_catalog/bindings/ui.lm2#L563)

  **Форма вызова [`mu_pool_get`](../../docs/core_catalog/bindings/ui.lm2#L563):**

  ```lm2
  ui\microui\mu_pool_get(input_ctx input_items input_len input_id)
  ```

  **Реализация C:** [microui.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-361)

  Источник: [microui.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-236) · [Адаптер LMX: ui.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-552) · [microui.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-236) · [Адаптер LMX: ui.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-552)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_8ba51ec2cbb04ab7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:236 (microui: mu_pool_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-236) · [Адаптер LMX: ui.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-552)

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

- [`ui\OpenURL`](../../docs/core_catalog/bindings/ui.lm2#L10535)

  Откройте URL/URI  в браузере или другом подходящем внешнем приложении.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_OpenURL`](../../docs/core_catalog/bindings/ui.lm2#L10535):**

  ```lm2
  ui\sdl\OpenURL(input_url)
  ```

  <a id="worked-capi_b3a20e04451eefcd"></a>
  **Пример на LMX · `SDL_OpenURL`**

  Сохраним ответ `OpenURL` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\sdl\OpenURL(url)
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

  Источник: [SDL_misc.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_misc.h&lang=ru#line-41) · [Адаптер LMX: ui.lm2:10528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10528) · [SDL_misc.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_misc.h&lang=ru#line-72) · [Адаптер LMX: ui.lm2:10528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10528)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3a20e04451eefcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenURL](https://wiki.libsdl.org/SDL3/SDL_OpenURL) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ReportAssertion`](../../docs/core_catalog/bindings/ui.lm2#L10712)

  Никогда не звоните сюда напрямую.

  **Результат:** утверждать состояние.

  **Форма вызова [`SDL_ReportAssertion`](../../docs/core_catalog/bindings/ui.lm2#L10712):**

  ```lm2
  ui\sdl\ReportAssertion(input_data input_func input_file input_line)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вместо этого используйте макросы SDL_assert.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_assert.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=ru#line-317)

  Источник: [SDL_assert.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-348) · [Адаптер LMX: ui.lm2:10699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10699) · [SDL_assert.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-363) · [Адаптер LMX: ui.lm2:10699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10699)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c59cc7769ad5c05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReportAssertion](https://wiki.libsdl.org/SDL3/SDL_ReportAssertion) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\mu_next_command`](../../docs/core_catalog/bindings/ui.lm2#L625)

  **Форма вызова [`mu_next_command`](../../docs/core_catalog/bindings/ui.lm2#L625):**

  ```lm2
  ui\microui\mu_next_command(input_ctx input_cmd)
  ```

  **Реализация C:** [microui.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-437)

  Источник: [microui.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-248) · [Адаптер LMX: ui.lm2:618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-618) · [microui.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-248) · [Адаптер LMX: ui.lm2:618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-618)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_9f68b93aeeb0db4e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:248 (microui: mu_next_command)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-248) · [Адаптер LMX: ui.lm2:618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-618)

- [`ui\mu_pool_update`](../../docs/core_catalog/bindings/ui.lm2#L547)

  **Форма вызова [`mu_pool_update`](../../docs/core_catalog/bindings/ui.lm2#L547):**

  ```lm2
  ui\microui\mu_pool_update(input_ctx input_items input_idx)
  ```

  **Реализация C:** [microui.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-371)

  Источник: [microui.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-237) · [Адаптер LMX: ui.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-539) · [microui.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-237) · [Адаптер LMX: ui.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-539)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_0345c61b95e44f04).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:237 (microui: mu_pool_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-237) · [Адаптер LMX: ui.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-539)

- [`ui\mu_pop_id`](../../docs/core_catalog/bindings/ui.lm2#L807)

  **Форма вызова [`mu_pop_id`](../../docs/core_catalog/bindings/ui.lm2#L807):**

  ```lm2
  ui\microui\mu_pop_id(input_ctx)
  ```

  **Реализация C:** [microui.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-244)

  Источник: [microui.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-226) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_2b3284adfe27f1ea).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:226 (microui: mu_pop_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-226) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

- [`ui\mu_push_command`](../../docs/core_catalog/bindings/ui.lm2#L294)

  ========================================================================= * список команд *=========================================================================

  **Форма вызова [`mu_push_command`](../../docs/core_catalog/bindings/ui.lm2#L294):**

  ```lm2
  ui\microui\mu_push_command(input_ctx input_type input_size)
  ```

  **Реализация C:** [microui.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-427)

  Источник: [microui.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-423) · [microui.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-247) · [Адаптер LMX: ui.lm2:283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-283)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_07cc2a8d0a5d8757).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:247 (microui: mu_push_command)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-247) · [Адаптер LMX: ui.lm2:283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-283)

- [`ui\mu_push_id`](../../docs/core_catalog/bindings/ui.lm2#L226)

  **Форма вызова [`mu_push_id`](../../docs/core_catalog/bindings/ui.lm2#L226):**

  ```lm2
  ui\microui\mu_push_id(input_ctx input_data input_size)
  ```

  **Реализация C:** [microui.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-239)

  Источник: [microui.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-225) · [Адаптер LMX: ui.lm2:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-218) · [microui.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-225) · [Адаптер LMX: ui.lm2:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-218)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_7665d6b05cc96eb8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:225 (microui: mu_push_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-225) · [Адаптер LMX: ui.lm2:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-218)

- [`ui\mu_vec2`](../../docs/core_catalog/bindings/ui.lm2#L34)

  **Форма вызова [`mu_vec2`](../../docs/core_catalog/bindings/ui.lm2#L34):**

  ```lm2
  ui\microui\mu_vec2(input_x input_y)
  ```

  **Реализация C:** [microui.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-76)

  Источник: [microui.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-216) · [Адаптер LMX: ui.lm2:27](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-27) · [microui.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-216) · [Адаптер LMX: ui.lm2:27](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-27)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_1b7eb576f0330764).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:216 (microui: mu_vec2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-216) · [Адаптер LMX: ui.lm2:27](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-27)

- [`ui\nk__next`](../../docs/core_catalog/bindings/ui.lm2#L6091)

  Возвращает pointer команды рисования, указывающий на следующую команду в списке команд рисования.

  **Результат:** pointer команды рисования, указывающий на следующую команду в списке команд рисования

  **Форма вызова [`nk__next`](../../docs/core_catalog/bindings/ui.lm2#L6091):**

  ```lm2
  ui\nuklear\nk__next(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  const struct nk_command* nk__next(struct nk_context*, const struct nk_command*);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:19924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19924) · [Адаптер LMX: ui.lm2:6080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6080)

  Источник: [nuklear.h:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1241) · [Адаптер LMX: ui.lm2:6080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6080) · [nuklear.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1254) · [Адаптер LMX: ui.lm2:6080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6080)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e1d2945d4acfb543).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1254 (nuklear: nk__next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1254) · [Адаптер LMX: ui.lm2:6080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6080)

- [`ui\nk_buffer_clear`](../../docs/core_catalog/bindings/ui.lm2#L8472)

  **Форма вызова [`nk_buffer_clear`](../../docs/core_catalog/bindings/ui.lm2#L8472):**

  ```lm2
  ui\nuklear\nk_buffer_clear(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:8792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8792) · [Адаптер LMX: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8467)

  Источник: [nuklear.h:4466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4466) · [Адаптер LMX: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8467) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [Адаптер LMX: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8467)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e76474596bd4cfc3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4466 (nuklear: nk_buffer_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4466) · [Адаптер LMX: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8467)

- [`ui\nk_buffer_info`](../../docs/core_catalog/bindings/ui.lm2#L7501)

  **Форма вызова [`nk_buffer_info`](../../docs/core_catalog/bindings/ui.lm2#L7501):**

  ```lm2
  ui\nuklear\nk_buffer_info(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:8812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8812) · [Адаптер LMX: ui.lm2:7494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7494)

  Источник: [nuklear.h:4462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4462) · [Адаптер LMX: ui.lm2:7494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7494) · [nuklear.h:4462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4462) · [Адаптер LMX: ui.lm2:7494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7494)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_99edc7a4026c9623).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4462 (nuklear: nk_buffer_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4462) · [Адаптер LMX: ui.lm2:7494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-7494)

- [`ui\nk_buffer_mark`](../../docs/core_catalog/bindings/ui.lm2#L2706)

  **Форма вызова [`nk_buffer_mark`](../../docs/core_catalog/bindings/ui.lm2#L2706):**

  ```lm2
  ui\nuklear\nk_buffer_mark(input_arg1 input_type)
  ```

  **Реализация в заголовке:** [nuklear.h:8761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8761) · [Адаптер LMX: ui.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2699)

  Источник: [nuklear.h:4464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4464) · [Адаптер LMX: ui.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2699) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [Адаптер LMX: ui.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2699)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_89300d788921dd2e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4464 (nuklear: nk_buffer_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4464) · [Адаптер LMX: ui.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2699)

- [`ui\nk_buffer_memory`](../../docs/core_catalog/bindings/ui.lm2#L8463)

  **Форма вызова [`nk_buffer_memory`](../../docs/core_catalog/bindings/ui.lm2#L8463):**

  ```lm2
  ui\nuklear\nk_buffer_memory(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:8824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8824) · [Адаптер LMX: ui.lm2:8457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8457)

  Источник: [nuklear.h:4468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4468) · [Адаптер LMX: ui.lm2:8457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8457) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [Адаптер LMX: ui.lm2:8457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8457)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_13e4844b579162fe).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4468 (nuklear: nk_buffer_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4468) · [Адаптер LMX: ui.lm2:8457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8457)

- [`ui\nk_buffer_memory_const`](../../docs/core_catalog/bindings/ui.lm2#L8165)

  **Форма вызова [`nk_buffer_memory_const`](../../docs/core_catalog/bindings/ui.lm2#L8165):**

  ```lm2
  ui\nuklear\nk_buffer_memory_const(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:8831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8831) · [Адаптер LMX: ui.lm2:8159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8159)

  Источник: [nuklear.h:4469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4469) · [Адаптер LMX: ui.lm2:8159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8159) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [Адаптер LMX: ui.lm2:8159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8159)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_64ee602cbaa3f5d6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4469 (nuklear: nk_buffer_memory_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4469) · [Адаптер LMX: ui.lm2:8159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8159)

- [`ui\nk_buffer_push`](../../docs/core_catalog/bindings/ui.lm2#L2731)

  **Форма вызова [`nk_buffer_push`](../../docs/core_catalog/bindings/ui.lm2#L2731):**

  ```lm2
  ui\nuklear\nk_buffer_push(input_arg1 input_type input_memory input_size input_align)
  ```

  **Реализация в заголовке:** [nuklear.h:8753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8753) · [Адаптер LMX: ui.lm2:2718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2718)

  Источник: [nuklear.h:4463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4463) · [Адаптер LMX: ui.lm2:2718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2718) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [Адаптер LMX: ui.lm2:2718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2718)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fea6a344238ea4a7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4463 (nuklear: nk_buffer_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4463) · [Адаптер LMX: ui.lm2:2718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2718)

- [`ui\nk_buffer_total`](../../docs/core_catalog/bindings/ui.lm2#L8175)

  **Форма вызова [`nk_buffer_total`](../../docs/core_catalog/bindings/ui.lm2#L8175):**

  ```lm2
  ui\nuklear\nk_buffer_total(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:8838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8838) · [Адаптер LMX: ui.lm2:8169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8169)

  Источник: [nuklear.h:4470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4470) · [Адаптер LMX: ui.lm2:8169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8169) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [Адаптер LMX: ui.lm2:8169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8169)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e0d237b60e208c44).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4470 (nuklear: nk_buffer_total)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4470) · [Адаптер LMX: ui.lm2:8169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8169)

- [`ui\nk_clear`](../../docs/core_catalog/bindings/ui.lm2#L8558)

  Сбрасывает состояние context в конце frame.

  **Форма вызова [`nk_clear`](../../docs/core_catalog/bindings/ui.lm2#L8558):**

  ```lm2
  ui\nuklear\nk_clear(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В основном это включает в себя задачи garbage collector, такие как удаление окон или таблиц, которые не вызываются и, следовательно, больше не используются.

  ```c
  void nk_clear(struct nk_context *ctx);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:19702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19702) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-667) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [nuklear.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-680) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_51d1989995c3a660).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:680 (nuklear: nk_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-680) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_convert`](../../docs/core_catalog/bindings/ui.lm2#L6450)

  Преобразует все внутренние команды рисования в команды рисования vertex и заполняет три buffer vertex, командами рисования vertex и index vertex.

  **Результат:** один из error code перечисления nk_convert_result

  parameter | Описание
  --------------------------------|----------------------------------------------------------- NK_CONVERT_SUCCESS | Сигнализирует об успешной команде рисования для преобразования vertex buffer NK_CONVERT_INVALID_PARAM | При вызове function NK_CONVERT_COMMAND_BUFFER_FULL был передан недопустимый argument | Предоставленный buffer для хранения команд рисования заполнен или не удалось выделить дополнительную memory NK_CONVERT_VERTEX_BUFFER_FULL | Предоставленный buffer для хранения vertex заполнен или не удалось выделить дополнительную memory NK_CONVERT_ELEMENT_BUFFER_FULL | Предоставленный buffer для хранения index заполнен или не удалось выделить дополнительную memory.

  **Форма вызова [`nk_convert`](../../docs/core_catalog/bindings/ui.lm2#L6450):**

  ```lm2
  ui\nuklear\nk_convert(input_arg1 input_cmds input_vertices input_elements input_arg5)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  format vertex, а также некоторые другие значения конфигурации необходимо настроить, заполнив структуру `nk_convert_config`.

  ```c
  nk_flags nk_convert(struct nk_context *ctx, struct nk_buffer *cmds,
  struct nk_buffer *vertices, struct nk_buffer *elements, const struct nk_convert_config*);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:11031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-11031) · [Адаптер LMX: ui.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6423)

  Источник: [nuklear.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1270) · [Адаптер LMX: ui.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6423) · [nuklear.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1299) · [Адаптер LMX: ui.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6423)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1b1696673d6f64fd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1299 (nuklear: nk_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1299) · [Адаптер LMX: ui.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6423)

- [`ui\nk_handle_id`](../../docs/core_catalog/bindings/ui.lm2#L1426)

  **Форма вызова [`nk_handle_id`](../../docs/core_catalog/bindings/ui.lm2#L1426):**

  ```lm2
  ui\nuklear\nk_handle_id(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:24625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24625) · [Адаптер LMX: ui.lm2:1421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1421)

  Источник: [nuklear.h:4022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4022) · [Адаптер LMX: ui.lm2:1421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1421) · [nuklear.h:4022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4022) · [Адаптер LMX: ui.lm2:1421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1421)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ac516eef22e79533).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4022 (nuklear: nk_handle_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4022) · [Адаптер LMX: ui.lm2:1421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1421)

- [`ui\nk_handle_ptr`](../../docs/core_catalog/bindings/ui.lm2#L8108)

  **Форма вызова [`nk_handle_ptr`](../../docs/core_catalog/bindings/ui.lm2#L8108):**

  ```lm2
  ui\nuklear\nk_handle_ptr(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:24618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24618) · [Адаптер LMX: ui.lm2:8103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8103)

  Источник: [nuklear.h:4021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4021) · [Адаптер LMX: ui.lm2:8103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8103) · [nuklear.h:4021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4021) · [Адаптер LMX: ui.lm2:8103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8103)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e63e7ddb46512735).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4021 (nuklear: nk_handle_ptr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4021) · [Адаптер LMX: ui.lm2:8103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8103)

- [`ui\nk_murmur_hash`](../../docs/core_catalog/bindings/ui.lm2#L1653)

  **Форма вызова [`nk_murmur_hash`](../../docs/core_catalog/bindings/ui.lm2#L1653):**

  ```lm2
  ui\nuklear\nk_murmur_hash(input_key input_len input_seed)
  ```

  **Реализация в заголовке:** [nuklear.h:7788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7788) · [Адаптер LMX: ui.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1644)

  Источник: [nuklear.h:4047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4047) · [Адаптер LMX: ui.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1644) · [nuklear.h:4047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4047) · [Адаптер LMX: ui.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1644)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ab616455116cd9c1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4047 (nuklear: nk_murmur_hash)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4047) · [Адаптер LMX: ui.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1644)

- [`ui\nk_vec2`](../../docs/core_catalog/bindings/ui.lm2#L1401)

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

  **Форма вызова [`nk_vec2`](../../docs/core_catalog/bindings/ui.lm2#L1401):**

  ```lm2
  ui\nuklear\nk_vec2(input_x input_y)
  ```

  **Реализация в заголовке:** [nuklear.h:6792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6792) · [Адаптер LMX: ui.lm2:1394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1394)

  Источник: [nuklear.h:4050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4050) · [Адаптер LMX: ui.lm2:1394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1394) · [canvas.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b428487a7d4e1d0f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4050 (nuklear: nk_vec2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4050) · [Адаптер LMX: ui.lm2:1394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1394)

- [`ui\nk_vec2i`](../../docs/core_catalog/bindings/ui.lm2#L1502)

  **Форма вызова [`nk_vec2i`](../../docs/core_catalog/bindings/ui.lm2#L1502):**

  ```lm2
  ui\nuklear\nk_vec2i(input_x input_y)
  ```

  **Реализация в заголовке:** [nuklear.h:6799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6799) · [Адаптер LMX: ui.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1495)

  Источник: [nuklear.h:4051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4051) · [Адаптер LMX: ui.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1495) · [nuklear.h:4051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4051) · [Адаптер LMX: ui.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1495)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_26d1a063be19cc6d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4051 (nuklear: nk_vec2i)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4051) · [Адаптер LMX: ui.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1495)

- [`ui\nk_vec2iv`](../../docs/core_catalog/bindings/ui.lm2#L1080)

  **Форма вызова [`nk_vec2iv`](../../docs/core_catalog/bindings/ui.lm2#L1080):**

  ```lm2
  ui\nuklear\nk_vec2iv(input_xy)
  ```

  **Реализация в заголовке:** [nuklear.h:6812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6812) · [Адаптер LMX: ui.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1075)

  Источник: [nuklear.h:4053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4053) · [Адаптер LMX: ui.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1075) · [nuklear.h:4053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4053) · [Адаптер LMX: ui.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1075)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fa456cd26b908126).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4053 (nuklear: nk_vec2iv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4053) · [Адаптер LMX: ui.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1075)

- [`ui\nk_vec2v`](../../docs/core_catalog/bindings/ui.lm2#L1025)

  **Форма вызова [`nk_vec2v`](../../docs/core_catalog/bindings/ui.lm2#L1025):**

  ```lm2
  ui\nuklear\nk_vec2v(input_xy)
  ```

  **Реализация в заголовке:** [nuklear.h:6807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6807) · [Адаптер LMX: ui.lm2:1020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1020)

  Источник: [nuklear.h:4052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4052) · [Адаптер LMX: ui.lm2:1020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1020) · [nuklear.h:4052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4052) · [Адаптер LMX: ui.lm2:1020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1020)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_90960ed95cbdea23).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4052 (nuklear: nk_vec2v)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4052) · [Адаптер LMX: ui.lm2:1020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1020)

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

- [`ui\ResetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L10934)

  Очистите список всех ошибок утверждений.

  **Форма вызова [`SDL_ResetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L10934):**

  ```lm2
  ui\sdl\ResetAssertionReport()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function очистит список всех утверждений, сработавших до этого момента. Сразу после этого вызова SDL_GetAssertionReport не вернет никаких элементов. Кроме того, все ранее активированные утверждения будут сброшены до trigger_count, равного нулю, а их состояние always_ignore будет ложным.

  thread-safe: эта function не является thread-safe. Другие thread, запускающие утверждение или одновременно вызывающие эту function, могут вызвать утечки memory или сбои.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetAssertionReport

  </details>

  **Реализация C:** [SDL_assert.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=ru#line-416)

  Источник: [SDL_assert.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-686) · [Адаптер LMX: ui.lm2:10929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10929) · [SDL_assert.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-702) · [Адаптер LMX: ui.lm2:10929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10929)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86308883e385fc95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ResetAssertionReport](https://wiki.libsdl.org/SDL3/SDL_ResetAssertionReport) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\mu_init`](../../docs/core_catalog/bindings/ui.lm2#L787)

  **Форма вызова [`mu_init`](../../docs/core_catalog/bindings/ui.lm2#L787):**

  ```lm2
  ui\microui\mu_init(input_ctx)
  ```

  **Реализация C:** [microui.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-130)

  Источник: [microui.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-220) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_1369b8d08ade99f6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:220 (microui: mu_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-220) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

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
          ui\microui\mu_Context: context
          ui\microui\mu_init(@context)
          ui\microui\mu_input_text(@context "hel")
          ui\microui\mu_input_text(@context "lo")
          ui\microui\mu_input_keydown(@context MicrouiNative\MU_KEY_SHIFT())
          ui\microui\mu_input_keydown(@context MicrouiNative\MU_KEY_CTRL())
          ui\microui\mu_input_keyup(@context MicrouiNative\MU_KEY_SHIFT())
          Standard\assert(Standard\strcmp(context\input_text "hello") = 0)
          Standard\assert(context\key_down = MicrouiNative\MU_KEY_CTRL())
          Standard\assert(context\key_pressed = (MicrouiNative\MU_KEY_SHIFT() | MicrouiNative\MU_KEY_CTRL()))
          Standard\puts("MicroUI: hello; Ctrl held; Shift released")
          return: 0
  ```

  Текст складывается в «hello». Отпускание Shift оставляет Ctrl нажатым; отдельная маска нажатий сохраняет оба события.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_microui_input.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_microui_input.lm3&lang=ru&ref=main#line-1)

- [`ui\mu_pool_init`](../../docs/core_catalog/bindings/ui.lm2#L573)

  ========================================================================= * пул *=========================================================================

  **Форма вызова [`mu_pool_init`](../../docs/core_catalog/bindings/ui.lm2#L573):**

  ```lm2
  ui\microui\mu_pool_init(input_ctx input_items input_len input_id)
  ```

  **Реализация C:** [microui.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-346)

  Источник: [microui.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-342) · [microui.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-235) · [Адаптер LMX: ui.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-552)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_6e65f834d74a240c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:235 (microui: mu_pool_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-235) · [Адаптер LMX: ui.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-552)

- [`ui\nk_buffer_init`](../../docs/core_catalog/bindings/ui.lm2#L2760)

  **Форма вызова [`nk_buffer_init`](../../docs/core_catalog/bindings/ui.lm2#L2760):**

  ```lm2
  ui\nuklear\nk_buffer_init(input_arg1 input_arg2 input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:8602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8602) · [Адаптер LMX: ui.lm2:2750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2750)

  Источник: [nuklear.h:4460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4460) · [Адаптер LMX: ui.lm2:2750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2750) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [Адаптер LMX: ui.lm2:2750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2750)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_02a7b11c0ca4fdf3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4460 (nuklear: nk_buffer_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4460) · [Адаптер LMX: ui.lm2:2750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2750)

- [`ui\nk_buffer_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8484)

  **Форма вызова [`nk_buffer_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8484):**

  ```lm2
  ui\nuklear\nk_buffer_init_default(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:8591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8591) · [Адаптер LMX: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8467)

  Источник: [nuklear.h:4458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4458) · [Адаптер LMX: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8467) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [Адаптер LMX: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8467)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5896db6b37bc2a1c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4458 (nuklear: nk_buffer_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4458) · [Адаптер LMX: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8467)

- [`ui\nk_buffer_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L2745)

  **Форма вызова [`nk_buffer_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L2745):**

  ```lm2
  ui\nuklear\nk_buffer_init_fixed(input_arg1 input_memory input_size)
  ```

  **Реализация в заголовке:** [nuklear.h:8619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8619) · [Адаптер LMX: ui.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2736)

  Источник: [nuklear.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4461) · [Адаптер LMX: ui.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2736) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [Адаптер LMX: ui.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2736)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_46ccd7f699686cfc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4461 (nuklear: nk_buffer_init_fixed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4461) · [Адаптер LMX: ui.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2736)

- [`ui\nk_buffer_reset`](../../docs/core_catalog/bindings/ui.lm2#L2713)

  **Форма вызова [`nk_buffer_reset`](../../docs/core_catalog/bindings/ui.lm2#L2713):**

  ```lm2
  ui\nuklear\nk_buffer_reset(input_arg1 input_type)
  ```

  **Реализация в заголовке:** [nuklear.h:8771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8771) · [Адаптер LMX: ui.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2699)

  Источник: [nuklear.h:4465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4465) · [Адаптер LMX: ui.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2699) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [Адаптер LMX: ui.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2699)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_73b1e58aecc9daae).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4465 (nuklear: nk_buffer_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4465) · [Адаптер LMX: ui.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2699)

- [`ui\nk_init`](../../docs/core_catalog/bindings/ui.lm2#L6062)

  # nk_init Инициализирует структуру `nk_context` с callback memory allocation, из которых nuklear может выделить memory. Используется внутри `nk_init_default` и обеспечивает интерфейс распределения кухонной мойки для nuklear. Может быть полезно для таких случаев, как мониторинг потребления memory.

  **Результат:** либо `false(0)` в случае неудачи, либо `true(1)` в случае успеха.

  **Форма вызова [`nk_init`](../../docs/core_catalog/bindings/ui.lm2#L6062):**

  ```lm2
  ui\nuklear\nk_init(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  nk_bool nk_init(struct nk_context *ctx, const struct nk_allocator *alloc, const struct nk_user_font *font);
  ```

  parameter | Описание
  ------------|---------------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:19658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19658) · [Адаптер LMX: ui.lm2:6048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6048)

  Источник: [nuklear.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-627) · [Адаптер LMX: ui.lm2:6048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6048) · [nuklear.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-645) · [Адаптер LMX: ui.lm2:6048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6048)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_49f6b38ad3558d85).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:645 (nuklear: nk_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-645) · [Адаптер LMX: ui.lm2:6048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6048)

- [`ui\nk_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L6418)

  Инициализирует структуру `nk_context` из двух разных фиксированных или растущих buffer.

  **Результат:** либо `false(0)` в случае неудачи, либо `true(1)` в случае успеха.

  **Форма вызова [`nk_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L6418):**

  ```lm2
  ui\nuklear\nk_init_custom(input_arg1 input_cmds input_pool input_arg4)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Первый buffer предназначен для размещения команд рисования, а второй buffer используется для размещения окон, панелей и таблиц состояний.

  ```c
  nk_bool nk_init_custom(struct nk_context *ctx, struct nk_buffer *cmds, struct nk_buffer *pool, const struct nk_user_font *font);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:19637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19637) · [Адаптер LMX: ui.lm2:6402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6402)

  Источник: [nuklear.h:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-647) · [Адаптер LMX: ui.lm2:6402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6402) · [nuklear.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-665) · [Адаптер LMX: ui.lm2:6402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6402)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0d577a8be5aa08e0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:665 (nuklear: nk_init_custom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-665) · [Адаптер LMX: ui.lm2:6402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6402)

- [`ui\nk_init_default`](../../docs/core_catalog/bindings/ui.lm2#L6307)

  # nk_init_default Инициализирует структуру `nk_context` с помощью allocator стандартной библиотеки по умолчанию. Следует использовать, если вы не хотите возиться с управлением memory в nuklear.

  **Результат:** либо `false(0)` в случае неудачи, либо `true(1)` в случае успеха.

  **Форма вызова [`nk_init_default`](../../docs/core_catalog/bindings/ui.lm2#L6307):**

  ```lm2
  ui\nuklear\nk_init_default(input_arg1 input_arg2)
  ```

  <a id="worked-capi_24bfb7f80e50d418"></a>
  **Пример на LMX · `nk_init_default`**

  Сохраним ответ `nk_init_default` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  ui\nuklear\nk_bool: flag := ui\nuklear\nk_init_default(inputStructNkContext1 inputStructNkUserFont2)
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

  **Реализация в заголовке:** [nuklear.h:19616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19616) · [Адаптер LMX: ui.lm2:6296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6296)

  Источник: [nuklear.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-584) · [Адаптер LMX: ui.lm2:6296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6296) · [nuklear.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-600) · [Адаптер LMX: ui.lm2:6296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6296)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_24bfb7f80e50d418).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:600 (nuklear: nk_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-600) · [Адаптер LMX: ui.lm2:6296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6296)

- [`ui\nk_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L6043)

  # nk_init_fixed Инициализирует структуру `nk_context` из одного блока memory фиксированного размера. Следует использовать, если вы хотите получить полный контроль над управлением memory nuklear. Особенно рекомендуется для систем с небольшим объемом memory или систем с виртуальной memory. В последнем случае вы можете просто выделить, например, 16 МБ виртуальной memory, и фактически будет выделен только необходимый объем memory.

  **Результат:** либо `false(0)` в случае неудачи, либо `true(1)` в случае успеха.

  **Форма вызова [`nk_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L6043):**

  ```lm2
  ui\nuklear\nk_init_fixed(input_arg1 input_memory input_size input_arg4)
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

  **Реализация в заголовке:** [nuklear.h:19626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19626) · [Адаптер LMX: ui.lm2:6026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6026)

  Источник: [nuklear.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-602) · [Адаптер LMX: ui.lm2:6026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6026) · [nuklear.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-625) · [Адаптер LMX: ui.lm2:6026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6026)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_08f70698b1f2d195).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:625 (nuklear: nk_init_fixed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-625) · [Адаптер LMX: ui.lm2:6026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6026)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `handler`, `userdata` | SDL получает новый обработчик проверок и данные, которые будет передавать ему. |
| `arg1` (`ctx`), `handle` | Nk_set_user_data сохраняет handle в контексте Nuklear для последующих команд отрисовки. |

- [`ui\SetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10548)

  Установите определяемый приложением обработчик утверждений.

  **Форма вызова [`SDL_SetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10548):**

  ```lm2
  ui\sdl\SetAssertionHandler(input_handler input_userdata)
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

  Источник: [SDL_assert.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-581) · [Адаптер LMX: ui.lm2:10540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10540) · [SDL_assert.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_assert.h&lang=ru#line-604) · [Адаптер LMX: ui.lm2:10540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10540)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea4710800147be40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetAssertionHandler](https://wiki.libsdl.org/SDL3/SDL_SetAssertionHandler) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\nk_set_user_data`](../../docs/core_catalog/bindings/ui.lm2#L5942)

  Устанавливает текущие переданные пользовательские данные, передаваемые в каждую команду рисования.

  **Форма вызова [`nk_set_user_data`](../../docs/core_catalog/bindings/ui.lm2#L5942):**

  ```lm2
  ui\nuklear\nk_set_user_data(input_arg1 input_handle)
  ```

  <a id="worked-capi_a6ec798f94be84f4"></a>
  **Пример на LMX · `nk_set_user_data`**

  Вызовем `nk_set_user_data` только при изменении настроек.

  ```lm2
  if: settingsChanged
      ui\nuklear\nk_set_user_data(inputStructNkContext1 handle)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_set_user_data(struct nk_context *ctx, nk_handle data);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:19671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19671) · [Адаптер LMX: ui.lm2:5935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5935)

  Источник: [nuklear.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-695) · [Адаптер LMX: ui.lm2:5935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5935) · [nuklear.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-706) · [Адаптер LMX: ui.lm2:5935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5935)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a6ec798f94be84f4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:706 (nuklear: nk_set_user_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-706) · [Адаптер LMX: ui.lm2:5935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5935)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Arg1 — буфер b у nk_buffer_free или контекст ctx у nk_free. Соответствующая функция освобождает принадлежащую объекту память.

- [`ui\nk_buffer_free`](../../docs/core_catalog/bindings/ui.lm2#L8478)

  **Форма вызова [`nk_buffer_free`](../../docs/core_catalog/bindings/ui.lm2#L8478):**

  ```lm2
  ui\nuklear\nk_buffer_free(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:8802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8802) · [Адаптер LMX: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8467)

  Источник: [nuklear.h:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4467) · [Адаптер LMX: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8467) · [nuklear.h:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4445) · [Адаптер LMX: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8467)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_62b3da4a532fcdc9).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4467 (nuklear: nk_buffer_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4467) · [Адаптер LMX: ui.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8467)

- [`ui\nk_free`](../../docs/core_catalog/bindings/ui.lm2#L8594)

  Освобождает всю memory, выделенную nuklear; Не требуется, если context был инициализирован с помощью `nk_init_fixed`.

  **Форма вызова [`nk_free`](../../docs/core_catalog/bindings/ui.lm2#L8594):**

  ```lm2
  ui\nuklear\nk_free(input_arg1)
  ```

  <a id="worked-capi_8d121012a0f9d66e"></a>
  **Пример на LMX · `nk_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      ui\nuklear\nk_free(inputStructNkContext1)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `nk_free`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_free(struct nk_context *ctx);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:19680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19680) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-682) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [nuklear.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-692) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8d121012a0f9d66e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:692 (nuklear: nk_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-692) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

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

- [`ui\mu_begin`](../../docs/core_catalog/bindings/ui.lm2#L757)

  **Форма вызова [`mu_begin`](../../docs/core_catalog/bindings/ui.lm2#L757):**

  ```lm2
  ui\microui\mu_begin(input_ctx)
  ```

  **Реализация C:** [microui.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-138)

  Источник: [microui.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-221) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_cd5612ad9db98577).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:221 (microui: mu_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-221) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

- [`ui\mu_begin_popup`](../../docs/core_catalog/bindings/ui.lm2#L61)

  **Форма вызова [`mu_begin_popup`](../../docs/core_catalog/bindings/ui.lm2#L61):**

  ```lm2
  ui\microui\mu_begin_popup(input_ctx input_name)
  ```

  **Реализация C:** [microui.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1179)

  Источник: [microui.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-291) · [Адаптер LMX: ui.lm2:54](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-54) · [microui.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-291) · [Адаптер LMX: ui.lm2:54](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_7f2c7a678beb9097).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:291 (microui: mu_begin_popup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-291) · [Адаптер LMX: ui.lm2:54](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-54)

- [`ui\mu_begin_window_ex`](../../docs/core_catalog/bindings/ui.lm2#L169)

  **Форма вызова [`mu_begin_window_ex`](../../docs/core_catalog/bindings/ui.lm2#L169):**

  ```lm2
  ui\microui\mu_begin_window_ex(input_ctx input_title input_rect input_opt)
  ```

  **Реализация C:** [microui.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1083)

  Источник: [microui.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-288) · [Адаптер LMX: ui.lm2:158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-158) · [microui.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-288) · [Адаптер LMX: ui.lm2:158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-158)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_b96ef646545a947b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:288 (microui: mu_begin_window_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-288) · [Адаптер LMX: ui.lm2:158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-158)

- [`ui\mu_bring_to_front`](../../docs/core_catalog/bindings/ui.lm2#L534)

  **Форма вызова [`mu_bring_to_front`](../../docs/core_catalog/bindings/ui.lm2#L534):**

  ```lm2
  ui\microui\mu_bring_to_front(input_ctx input_cnt)
  ```

  **Реализация C:** [microui.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-337)

  Источник: [microui.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-233) · [Адаптер LMX: ui.lm2:528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-528) · [microui.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-233) · [Адаптер LMX: ui.lm2:528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-528)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_b37e0f4a1dcce090).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:233 (microui: mu_bring_to_front)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-233) · [Адаптер LMX: ui.lm2:528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-528)

- [`ui\mu_end`](../../docs/core_catalog/bindings/ui.lm2#L762)

  **Форма вызова [`mu_end`](../../docs/core_catalog/bindings/ui.lm2#L762):**

  ```lm2
  ui\microui\mu_end(input_ctx)
  ```

  **Реализация C:** [microui.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-156)

  Источник: [microui.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-222) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_5aec43c5e9520547).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:222 (microui: mu_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-222) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

- [`ui\mu_end_popup`](../../docs/core_catalog/bindings/ui.lm2#L772)

  **Форма вызова [`mu_end_popup`](../../docs/core_catalog/bindings/ui.lm2#L772):**

  ```lm2
  ui\microui\mu_end_popup(input_ctx)
  ```

  **Реализация C:** [microui.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1186)

  Источник: [microui.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-292) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_78bd37124d0e84ff).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:292 (microui: mu_end_popup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-292) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

- [`ui\mu_end_window`](../../docs/core_catalog/bindings/ui.lm2#L782)

  **Форма вызова [`mu_end_window`](../../docs/core_catalog/bindings/ui.lm2#L782):**

  ```lm2
  ui\microui\mu_end_window(input_ctx)
  ```

  **Реализация C:** [microui.c:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1162)

  Источник: [microui.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-289) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_4c3ba45c0ba43af6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:289 (microui: mu_end_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-289) · [Адаптер LMX: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-753)

- [`ui\mu_open_popup`](../../docs/core_catalog/bindings/ui.lm2#L82)

  **Форма вызова [`mu_open_popup`](../../docs/core_catalog/bindings/ui.lm2#L82):**

  ```lm2
  ui\microui\mu_open_popup(input_ctx input_name)
  ```

  **Реализация C:** [microui.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1168)

  Источник: [microui.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-290) · [Адаптер LMX: ui.lm2:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-76) · [microui.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-290) · [Адаптер LMX: ui.lm2:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_bacfa7b7bef63452).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:290 (microui: mu_open_popup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-290) · [Адаптер LMX: ui.lm2:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-76)

- [`ui\nk__begin`](../../docs/core_catalog/bindings/ui.lm2#L8543)

  Возвращает iterator списка команд рисования для перебора всех команд рисования, накопленных за один frame.

  **Результат:** pointer команды рисования, указывающий на первую команду в списке команд рисования

  **Форма вызова [`nk__begin`](../../docs/core_catalog/bindings/ui.lm2#L8543):**

  ```lm2
  ui\nuklear\nk__begin(input_arg1)
  ```

  <a id="worked-capi_4751e2be561dd940"></a>
  **Пример на LMX · `nk__begin`**

  Сохраним адрес, возвращённый `nk__begin`, и проверим его перед обращением к данным.

  ```lm2
  const: @ui\nuklear\struct_nk_command: address := ui\nuklear\nk__begin(inputStructNkContext1)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  const struct nk_command* nk__begin(struct nk_context*);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:19902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19902) · [Адаптер LMX: ui.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8535)

  Источник: [nuklear.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1226) · [Адаптер LMX: ui.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8535) · [nuklear.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1239) · [Адаптер LMX: ui.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8535)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4751e2be561dd940).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1239 (nuklear: nk__begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1239) · [Адаптер LMX: ui.lm2:8535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8535)

- [`ui\nk_begin`](../../docs/core_catalog/bindings/ui.lm2#L4679)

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

  **Форма вызова [`nk_begin`](../../docs/core_catalog/bindings/ui.lm2#L4679):**

  ```lm2
  ui\nuklear\nk_begin(input_ctx input_title input_bounds input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  nk_bool nk_begin(struct nk_context *ctx, const char *title, struct nk_rect bounds, nk_flags flags);
  ```

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:20913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-20913) · [Адаптер LMX: ui.lm2:4661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4661)

  Источник: [nuklear.h:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1539) · [Адаптер LMX: ui.lm2:4661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4661) · [nuklear.h:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1559) · [Адаптер LMX: ui.lm2:4661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4661)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1781e192a863ac77).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1559 (nuklear: nk_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1559) · [Адаптер LMX: ui.lm2:4661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4661)

- [`ui\nk_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3235)

  # # nk_begin_titled Расширенное окно начинается с отдельного заголовка и идентификатора, что позволяет разрешить несколько окон с одинаковым заголовком, но без имени.

  **Результат:** `true(1)`, если окно может быть заполнено виджетами с этого момента до `nk_end` или `false(0)` в противном случае, например, если оно свернуто.

  **Форма вызова [`nk_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3235):**

  ```lm2
  ui\nuklear\nk_begin_titled(input_ctx input_name input_title input_bounds input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  nk_bool nk_begin_titled(struct nk_context *ctx, const char *name, const char *title, struct nk_rect bounds, nk_flags flags);
  ```

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:20919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-20919) · [Адаптер LMX: ui.lm2:3215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3215)

  Источник: [nuklear.h:1561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1561) · [Адаптер LMX: ui.lm2:3215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3215) · [nuklear.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1582) · [Адаптер LMX: ui.lm2:3215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3215)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_401c05d6bc0b40fc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1582 (nuklear: nk_begin_titled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1582) · [Адаптер LMX: ui.lm2:3215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3215)

- [`ui\nk_end`](../../docs/core_catalog/bindings/ui.lm2#L8752)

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

  **Форма вызова [`nk_end`](../../docs/core_catalog/bindings/ui.lm2#L8752):**

  ```lm2
  ui\nuklear\nk_end(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_end(struct nk_context *ctx);
  ```

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21074) · [Адаптер LMX: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8746)

  Источник: [nuklear.h:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1584) · [Адаптер LMX: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8746) · [nuklear.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1598) · [Адаптер LMX: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8746)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_497ecf63b66acc89).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1598 (nuklear: nk_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1598) · [Адаптер LMX: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8746)

- [`ui\nk_group_begin`](../../docs/core_catalog/bindings/ui.lm2#L4287)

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

  **Форма вызова [`nk_group_begin`](../../docs/core_catalog/bindings/ui.lm2#L4287):**

  ```lm2
  ui\nuklear\nk_group_begin(input_arg1 input_title input_arg3)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:23535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23535) · [Адаптер LMX: ui.lm2:4273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4273)

  Источник: [nuklear.h:2889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2889) · [Адаптер LMX: ui.lm2:4273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4273) · [nuklear.h:2903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2903) · [Адаптер LMX: ui.lm2:4273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4273)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cb04848447116e60).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2903 (nuklear: nk_group_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2903) · [Адаптер LMX: ui.lm2:4273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4273)

- [`ui\nk_group_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3210)

  Запускает новую группу виджетов. Требуется предыдущая function макетирования для указания позиции/размера. ```c nk_bool nk_group_begin_titled(struct nk_context*, const char *name, const char *title, nk_flags); ```

  **Результат:** `true(1)`, если отображается и заполняется виджетами, или `false(0)` в противном случае.

  **Форма вызова [`nk_group_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3210):**

  ```lm2
  ui\nuklear\nk_group_begin_titled(input_arg1 input_name input_title input_arg4)
  ```

  **Реализация в заголовке:** [nuklear.h:23496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23496) · [Адаптер LMX: ui.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3195)

  Источник: [nuklear.h:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2905) · [Адаптер LMX: ui.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3195) · [nuklear.h:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2918) · [Адаптер LMX: ui.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3195)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e0cdf75283f456e4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2918 (nuklear: nk_group_begin_titled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2918) · [Адаптер LMX: ui.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3195)

- [`ui\nk_group_end`](../../docs/core_catalog/bindings/ui.lm2#L8601)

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

  **Форма вызова [`nk_group_end`](../../docs/core_catalog/bindings/ui.lm2#L8601):**

  ```lm2
  ui\nuklear\nk_group_end(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:23540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23540) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2920) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [nuklear.h:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2931) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e72ff9a24cc37db1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2931 (nuklear: nk_group_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2931) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_input_begin`](../../docs/core_catalog/bindings/ui.lm2#L8617)

  Начинает процесс зеркального отображения ввода со сброса текста, прокрутки мыши, предыдущего положения и перемещения мыши, а также переходов между состояниями клавиш.

  **Форма вызова [`nk_input_begin`](../../docs/core_catalog/bindings/ui.lm2#L8617):**

  ```lm2
  ui\nuklear\nk_input_begin(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_input_begin(struct nk_context*);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:18290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18290) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-835) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [nuklear.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-846) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ed63e76093658728).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:846 (nuklear: nk_input_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-846) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_input_end`](../../docs/core_catalog/bindings/ui.lm2#L8624)

  Завершите процесс зеркалирования ввода, сбросив состояние захвата мыши, чтобы гарантировать, что курсор мыши не будет захватываться бесконечно.

  **Форма вызова [`nk_input_end`](../../docs/core_catalog/bindings/ui.lm2#L8624):**

  ```lm2
  ui\nuklear\nk_input_end(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_input_end(struct nk_context *ctx);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:18310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18310) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-957) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [nuklear.h:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-968) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_21e730ebd98c38d0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:968 (nuklear: nk_input_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-968) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_list_view_begin`](../../docs/core_catalog/bindings/ui.lm2#L6501)

  **Форма вызова [`nk_list_view_begin`](../../docs/core_catalog/bindings/ui.lm2#L6501):**

  ```lm2
  ui\nuklear\nk_list_view_begin(input_arg1 input_out input_id input_arg4 input_row_height input_row_count)
  ```

  **Реализация в заголовке:** [nuklear.h:23631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23631) · [Адаптер LMX: ui.lm2:6485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6485)

  Источник: [nuklear.h:3302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3302) · [Адаптер LMX: ui.lm2:6485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6485) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:6485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6485)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8351092d0cc2791f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3302 (nuklear: nk_list_view_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3302) · [Адаптер LMX: ui.lm2:6485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-6485)

- [`ui\nk_list_view_end`](../../docs/core_catalog/bindings/ui.lm2#L8828)

  **Форма вызова [`nk_list_view_end`](../../docs/core_catalog/bindings/ui.lm2#L8828):**

  ```lm2
  ui\nuklear\nk_list_view_end(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:23689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23689) · [Адаптер LMX: ui.lm2:8824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8824)

  Источник: [nuklear.h:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3303) · [Адаптер LMX: ui.lm2:8824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8824) · [nuklear.h:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3303) · [Адаптер LMX: ui.lm2:8824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8824)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1a59149d7f1a8fbd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3303 (nuklear: nk_list_view_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3303) · [Адаптер LMX: ui.lm2:8824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8824)

- [`ui\nk_popup_begin`](../../docs/core_catalog/bindings/ui.lm2#L5049)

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

  **Форма вызова [`nk_popup_begin`](../../docs/core_catalog/bindings/ui.lm2#L5049):**

  ```lm2
  ui\nuklear\nk_popup_begin(input_arg1 input_arg2 input_arg3 input_arg4 input_bounds)
  ```

  **Реализация в заголовке:** [nuklear.h:21468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21468) · [Адаптер LMX: ui.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5035)

  Источник: [nuklear.h:3780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3780) · [Адаптер LMX: ui.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5035) · [overview.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-125)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cb19a20e33be4fe6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3780 (nuklear: nk_popup_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3780) · [Адаптер LMX: ui.lm2:5035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5035)

- [`ui\nk_popup_end`](../../docs/core_catalog/bindings/ui.lm2#L8698)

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

  **Форма вызова [`nk_popup_end`](../../docs/core_catalog/bindings/ui.lm2#L8698):**

  ```lm2
  ui\nuklear\nk_popup_end(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:21660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21660) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:3782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3782) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [overview.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-131)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ac5885985bc8ee3e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3782 (nuklear: nk_popup_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3782) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_style_hide_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8710)

  **Форма вызова [`nk_style_hide_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8710):**

  ```lm2
  ui\nuklear\nk_style_hide_cursor(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:19566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19566) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:3937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3937) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c5a0c684f76a5114).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3937 (nuklear: nk_style_hide_cursor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3937) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_style_item_hide`](../../docs/core_catalog/bindings/ui.lm2#L8098)

  **Форма вызова [`nk_style_item_hide`](../../docs/core_catalog/bindings/ui.lm2#L8098):**

  ```lm2
  ui\nuklear\nk_style_item_hide()
  ```

  **Реализация в заголовке:** [nuklear.h:18790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18790) · [Адаптер LMX: ui.lm2:8093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8093)

  Источник: [nuklear.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5654) · [Адаптер LMX: ui.lm2:8093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8093)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7db956857cc70ed3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:5654 (nuklear: nk_style_item_hide)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-5654) · [Адаптер LMX: ui.lm2:8093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8093)

- [`ui\nk_style_show_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8716)

  **Форма вызова [`nk_style_show_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8716):**

  ```lm2
  ui\nuklear\nk_style_show_cursor(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:19561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19561) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:3936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3936) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2442a1e628b1408d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3936 (nuklear: nk_style_show_cursor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3936) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_window_collapse`](../../docs/core_catalog/bindings/ui.lm2#L3342)

  # # nk_window_collapse Обновляет состояние свертывания окна с именем ```c void nk_window_collapse(struct nk_context*, const char *name, enum nk_collapse_states state); ```.

  **Форма вызова [`nk_window_collapse`](../../docs/core_catalog/bindings/ui.lm2#L3342):**

  ```lm2
  ui\nuklear\nk_window_collapse(input_ctx input_name input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21380) · [Адаптер LMX: ui.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3332)

  Источник: [nuklear.h:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2086) · [Адаптер LMX: ui.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3332) · [nuklear.h:2100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2100) · [Адаптер LMX: ui.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3332)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_01b1405ed6a0267e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2100 (nuklear: nk_window_collapse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2100) · [Адаптер LMX: ui.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3332)

- [`ui\nk_window_collapse_if`](../../docs/core_catalog/bindings/ui.lm2#L3359)

  # # nk_window_collapse_if Обновляет состояние свертывания окна с заданным именем, если данное условие выполняется ```c void nk_window_collapse_if(struct nk_context*, const char *name, enum nk_collapse_states, int cond); ```

  **Форма вызова [`nk_window_collapse_if`](../../docs/core_catalog/bindings/ui.lm2#L3359):**

  ```lm2
  ui\nuklear\nk_window_collapse_if(input_ctx input_name input_state input_cond)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21398) · [Адаптер LMX: ui.lm2:3347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3347)

  Источник: [nuklear.h:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2102) · [Адаптер LMX: ui.lm2:3347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3347) · [nuklear.h:2117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2117) · [Адаптер LMX: ui.lm2:3347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3347)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b3372cc955e56e13).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2117 (nuklear: nk_window_collapse_if)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2117) · [Адаптер LMX: ui.lm2:3347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3347)

- [`ui\nk_window_find`](../../docs/core_catalog/bindings/ui.lm2#L1920)

  # # nk_window_find Находит и возвращает окно по переданному имени

  **Результат:** структура `nk_window`, указывающая на идентифицированное окно, или NULL, если окно с данным именем не найдено

  **Форма вызова [`nk_window_find`](../../docs/core_catalog/bindings/ui.lm2#L1920):**

  ```lm2
  ui\nuklear\nk_window_find(input_ctx input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  struct nk_window *nk_window_find(struct nk_context *ctx, const char *name);
  ```

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21317) · [Адаптер LMX: ui.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1910)

  Источник: [nuklear.h:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1600) · [Адаптер LMX: ui.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1910) · [nuklear.h:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1616) · [Адаптер LMX: ui.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1910)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_39b2c246ebed4243).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1616 (nuklear: nk_window_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1616) · [Адаптер LMX: ui.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1910)

- [`ui\nk_window_show`](../../docs/core_catalog/bindings/ui.lm2#L3374)

  # # nk_window_show обновляет состояние видимости окна с именем ```c void nk_window_show(struct nk_context*, const char *name, enum nk_show_states); ```

  **Форма вызова [`nk_window_show`](../../docs/core_catalog/bindings/ui.lm2#L3374):**

  ```lm2
  ui\nuklear\nk_window_show(input_ctx input_name input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21406) · [Адаптер LMX: ui.lm2:3364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3364)

  Источник: [nuklear.h:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2119) · [Адаптер LMX: ui.lm2:3364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3364) · [nuklear.h:2132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2132) · [Адаптер LMX: ui.lm2:3364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3364)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_025f17053cb97ace).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2132 (nuklear: nk_window_show)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2132) · [Адаптер LMX: ui.lm2:3364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3364)

- [`ui\nk_window_show_if`](../../docs/core_catalog/bindings/ui.lm2#L3391)

  # # nk_window_show_if Обновляет состояние видимости окна с заданным именем, если выполняется заданное условие ```c void nk_window_show_if(struct nk_context*, const char *name, enum nk_show_states, int cond); ```

  **Форма вызова [`nk_window_show_if`](../../docs/core_catalog/bindings/ui.lm2#L3391):**

  ```lm2
  ui\nuklear\nk_window_show_if(input_ctx input_name input_state input_cond)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21423) · [Адаптер LMX: ui.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3379)

  Источник: [nuklear.h:2134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2134) · [Адаптер LMX: ui.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3379) · [nuklear.h:2149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2149) · [Адаптер LMX: ui.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3379)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5d38556863a2f341).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2149 (nuklear: nk_window_show_if)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2149) · [Адаптер LMX: ui.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3379)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx` | Контекст текущего окна для запроса размеров, области содержимого, фокуса и активности. |
| `name` | Имя конкретного контейнера или окна для запроса его состояния. |

- [`ui\mu_get_container`](../../docs/core_catalog/bindings/ui.lm2#L72)

  **Форма вызова [`mu_get_container`](../../docs/core_catalog/bindings/ui.lm2#L72):**

  ```lm2
  ui\microui\mu_get_container(input_ctx input_name)
  ```

  **Реализация C:** [microui.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-331)

  Источник: [microui.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-232) · [Адаптер LMX: ui.lm2:65](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-65) · [microui.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-232) · [Адаптер LMX: ui.lm2:65](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-65)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_d263b1f54cb7ebdf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:232 (microui: mu_get_container)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-232) · [Адаптер LMX: ui.lm2:65](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-65)

- [`ui\mu_get_current_container`](../../docs/core_catalog/bindings/ui.lm2#L749)

  **Форма вызова [`mu_get_current_container`](../../docs/core_catalog/bindings/ui.lm2#L749):**

  ```lm2
  ui\microui\mu_get_current_container(input_ctx)
  ```

  **Реализация C:** [microui.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-304)

  Источник: [microui.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-231) · [Адаптер LMX: ui.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-744)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_f3759cab1bd9548c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:231 (microui: mu_get_current_container)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-231) · [Адаптер LMX: ui.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-744)

- [`ui\nk_item_is_any_active`](../../docs/core_catalog/bindings/ui.lm2#L8261)

  # # nk_item_is_any_active

  **Результат:** если какое-либо окно наведено или какой-либо виджет в данный момент активен.
  Может использоваться, чтобы решить, должен ли ввод обрабатываться UI или вашей конкретной обработкой ввода.
  Примером может быть UI и 3D-камера для перемещения внутри трехмерного пространства.

  ```c
  nk_bool nk_item_is_any_active(struct nk_context*);
  ```

  parameter | Описание
  ------------|----------------------------------------------------------- `true(1)`, если какое-либо окно наведено или какой-либо элемент активен, или `false(0)` в противном случае

  **Форма вызова [`nk_item_is_any_active`](../../docs/core_catalog/bindings/ui.lm2#L8261):**

  ```lm2
  ui\nuklear\nk_item_is_any_active(input_ctx)
  ```

  **Реализация в заголовке:** [nuklear.h:21250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21250) · [Адаптер LMX: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8250)

  Источник: [nuklear.h:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1972) · [Адаптер LMX: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8250) · [nuklear.h:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1988) · [Адаптер LMX: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8250)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c39c3e6581821802).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1988 (nuklear: nk_item_is_any_active)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1988) · [Адаптер LMX: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8250)

- [`ui\nk_window_get_content_region`](../../docs/core_catalog/bindings/ui.lm2#L8347)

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

  **Форма вызова [`nk_window_get_content_region`](../../docs/core_catalog/bindings/ui.lm2#L8347):**

  ```lm2
  ui\nuklear\nk_window_get_content_region(input_ctx)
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

  **Реализация в заголовке:** [nuklear.h:21132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21132) · [Адаптер LMX: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8313)

  Источник: [nuklear.h:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1733) · [Адаптер LMX: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8313) · [nuklear.h:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1752) · [Адаптер LMX: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8313)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2ff381b020e1590f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1752 (nuklear: nk_window_get_content_region)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1752) · [Адаптер LMX: ui.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8313)

- [`ui\nk_window_get_content_region_max`](../../docs/core_catalog/bindings/ui.lm2#L8360)

  # # nk_window_get_content_region_max

  **Результат:** нижняя правая позиция экрана видимого в данный момент и необрезанного пространства внутри текущего обрабатываемого окна.

  Структура `nk_vec2` с положением нижнего правого экрана (без offset полосы прокрутки) видимого пространства внутри текущего окна.

  **Форма вызова [`nk_window_get_content_region_max`](../../docs/core_catalog/bindings/ui.lm2#L8360):**

  ```lm2
  ui\nuklear\nk_window_get_content_region_max(input_ctx)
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

  **Реализация в заголовке:** [nuklear.h:21149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21149) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351)

  Источник: [nuklear.h:1775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1775) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351) · [nuklear.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1794) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9cc8bcbc39b46d05).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1794 (nuklear: nk_window_get_content_region_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1794) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351)

- [`ui\nk_window_get_content_region_min`](../../docs/core_catalog/bindings/ui.lm2#L8370)

  # # nk_window_get_content_region_min

  **Результат:** верхняя левая позиция видимого в данный момент и необрезанного пространства внутри текущего обрабатываемого окна.

  **Форма вызова [`nk_window_get_content_region_min`](../../docs/core_catalog/bindings/ui.lm2#L8370):**

  ```lm2
  ui\nuklear\nk_window_get_content_region_min(input_ctx)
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

  **Реализация в заголовке:** [nuklear.h:21140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21140) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351)

  Источник: [nuklear.h:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1754) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351) · [nuklear.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1773) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f57870da2e627d6c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1773 (nuklear: nk_window_get_content_region_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1773) · [Адаптер LMX: ui.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8351)

- [`ui\nk_window_get_height`](../../docs/core_catalog/bindings/ui.lm2#L8239)

  # # nk_window_get_height

  **Результат:** высота текущего обрабатываемого окна.

  текущая высота окна

  **Форма вызова [`nk_window_get_height`](../../docs/core_catalog/bindings/ui.lm2#L8239):**

  ```lm2
  ui\nuklear\nk_window_get_height(input_ctx)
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

  **Реализация в заголовке:** [nuklear.h:21124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21124) · [Адаптер LMX: ui.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8232)

  Источник: [nuklear.h:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1693) · [Адаптер LMX: ui.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8232) · [nuklear.h:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1710) · [Адаптер LMX: ui.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8232)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_bdfa85cb93b0793e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1710 (nuklear: nk_window_get_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1710) · [Адаптер LMX: ui.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8232)

- [`ui\nk_window_get_width`](../../docs/core_catalog/bindings/ui.lm2#L8246)

  nk_window_get_width

  **Результат:** ширина текущего обрабатываемого окна.

  текущая ширина окна

  **Форма вызова [`nk_window_get_width`](../../docs/core_catalog/bindings/ui.lm2#L8246):**

  ```lm2
  ui\nuklear\nk_window_get_width(input_ctx)
  ```

  <a id="worked-capi_7bec1053f7d2c881"></a>
  **Пример на LMX · `nk_window_get_width`**

  Измерим отклонение результата `nk_window_get_width` от опорного значения `reference`.

  ```lm2
  float: observed := ui\nuklear\nk_window_get_width(ctx)
  float: difference := observed - reference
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

  **Реализация в заголовке:** [nuklear.h:21116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21116) · [Адаптер LMX: ui.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8232)

  Источник: [nuklear.h:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1675) · [Адаптер LMX: ui.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8232) · [nuklear.h:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1691) · [Адаптер LMX: ui.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8232)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7bec1053f7d2c881).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1691 (nuklear: nk_window_get_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1691) · [Адаптер LMX: ui.lm2:8232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8232)

- [`ui\nk_window_has_focus`](../../docs/core_catalog/bindings/ui.lm2#L8269)

  # # nk_window_has_focus

  **Результат:** если обрабатываемое в данный момент окно активно, `false(0)`, если текущее окно не активно, или `true(1)`, если оно активно

  **Форма вызова [`nk_window_has_focus`](../../docs/core_catalog/bindings/ui.lm2#L8269):**

  ```lm2
  ui\nuklear\nk_window_has_focus(input_ctx)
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

  **Реализация в заголовке:** [nuklear.h:21199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21199) · [Адаптер LMX: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8250)

  Источник: [nuklear.h:1853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1853) · [Адаптер LMX: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8250) · [nuklear.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1869) · [Адаптер LMX: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8250)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_22bbcc1e9c6fa228).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1869 (nuklear: nk_window_has_focus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1869) · [Адаптер LMX: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8250)

- [`ui\nk_window_is_active`](../../docs/core_catalog/bindings/ui.lm2#L1873)

  # # nk_window_is_active По какой-то причине то же, что и nk_window_has_focus ```c nk_bool nk_window_is_active(struct nk_context *ctx, const char *name); ```

  **Результат:** `true(1)`, если текущее окно активно, или `false(0)` окно не найдено или не активно.

  **Форма вызова [`nk_window_is_active`](../../docs/core_catalog/bindings/ui.lm2#L1873):**

  ```lm2
  ui\nuklear\nk_window_is_active(input_ctx input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21302) · [Адаптер LMX: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1863)

  Источник: [nuklear.h:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1941) · [Адаптер LMX: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1863) · [nuklear.h:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1955) · [Адаптер LMX: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1863)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_14f0c6c51a7d24c8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1955 (nuklear: nk_window_is_active)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1955) · [Адаптер LMX: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1863)

- [`ui\nk_window_is_any_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8278)

  # # nk_window_is_any_hovered

  **Результат:** если наведено любое окно

  ```c
  nk_bool nk_window_is_any_hovered(struct nk_context*);
  ```

  parameter | Описание
  ------------|----------------------------------------------------------- `true(1)`, если наведено какое-либо окно, или `false(0)` в противном случае

  **Форма вызова [`nk_window_is_any_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8278):**

  ```lm2
  ui\nuklear\nk_window_is_any_hovered(input_ctx)
  ```

  **Реализация в заголовке:** [nuklear.h:21223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21223) · [Адаптер LMX: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8250)

  Источник: [nuklear.h:1957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1957) · [Адаптер LMX: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8250) · [nuklear.h:1970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1970) · [Адаптер LMX: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8250)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c15626a7b4bdf484).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1970 (nuklear: nk_window_is_any_hovered)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1970) · [Адаптер LMX: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8250)

- [`ui\nk_window_is_collapsed`](../../docs/core_catalog/bindings/ui.lm2#L1895)

  # # nk_window_is_collapsed

  **Результат:** если окно с данным именем в данный момент свернуто/свернуто

  ```c
  nk_bool nk_window_is_collapsed(struct nk_context *ctx, const char *name);
  ```

  parameter | Описание
  ------------|----------------------------------------------------------- `true(1)`, если текущее окно свернуто, и `false(0)`, если окно не найдено или не свернуто

  **Форма вызова [`nk_window_is_collapsed`](../../docs/core_catalog/bindings/ui.lm2#L1895):**

  ```lm2
  ui\nuklear\nk_window_is_collapsed(input_ctx input_name)
  ```

  **Реализация в заголовке:** [nuklear.h:21257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21257) · [Адаптер LMX: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1863)

  Источник: [nuklear.h:1889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1889) · [Адаптер LMX: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1863) · [nuklear.h:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1905) · [Адаптер LMX: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1863)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_46cda6dda97548c5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1905 (nuklear: nk_window_is_collapsed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1905) · [Адаптер LMX: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1863)

- [`ui\nk_window_is_hidden`](../../docs/core_catalog/bindings/ui.lm2#L1906)

  # # nk_window_is_hidden

  **Результат:** если окно с данным именем скрыто

  ```c
  nk_bool nk_window_is_hidden(struct nk_context *ctx, const char *name);
  ```

  parameter | Описание
  ------------|----------------------------------------------------------- `true(1)`, если текущее окно скрыто или окно `false(0)` не найдено или не видно

  **Форма вызова [`nk_window_is_hidden`](../../docs/core_catalog/bindings/ui.lm2#L1906):**

  ```lm2
  ui\nuklear\nk_window_is_hidden(input_ctx input_name)
  ```

  **Реализация в заголовке:** [nuklear.h:21287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21287) · [Адаптер LMX: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1863)

  Источник: [nuklear.h:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1924) · [Адаптер LMX: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1863) · [nuklear.h:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1939) · [Адаптер LMX: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1863)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a5c0017a31a4ea13).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1939 (nuklear: nk_window_is_hidden)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1939) · [Адаптер LMX: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1863)

- [`ui\nk_window_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8285)

  # # nk_window_is_hovered Возврат, если текущее окно наведено

  **Результат:** `true(1)`, если текущее окно наведено, или `false(0)` в противном случае.

  **Форма вызова [`nk_window_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8285):**

  ```lm2
  ui\nuklear\nk_window_is_hovered(input_ctx)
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

  **Реализация в заголовке:** [nuklear.h:21208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21208) · [Адаптер LMX: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8250)

  Источник: [nuklear.h:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1871) · [Адаптер LMX: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8250) · [nuklear.h:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1887) · [Адаптер LMX: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8250)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d1653c6c04ea3c32).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1887 (nuklear: nk_window_is_hovered)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1887) · [Адаптер LMX: ui.lm2:8250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8250)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx` | Контекст, в котором меняется фокус. |
| `id`, `name` | Mu_set_focus выбирает элемент по id; nk_window_set_focus — окно по name. |

- [`ui\mu_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L383)

  **Форма вызова [`mu_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L383):**

  ```lm2
  ui\microui\mu_set_focus(input_ctx input_id)
  ```

  **Реализация C:** [microui.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-213)

  Источник: [microui.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-223) · [Адаптер LMX: ui.lm2:377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-377) · [microui.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-223) · [Адаптер LMX: ui.lm2:377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-377)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_df77cc2472027e23).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:223 (microui: mu_set_focus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-223) · [Адаптер LMX: ui.lm2:377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-377)

- [`ui\nk_window_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L3190)

  # # nk_window_set_focus Устанавливает окно с заданным именем как активное ```c void nk_window_set_focus(struct nk_context*, const char *name); ```

  **Форма вызова [`nk_window_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L3190):**

  ```lm2
  ui\nuklear\nk_window_set_focus(input_ctx input_name)
  ```

  <a id="worked-capi_8ffda1c85d951b9d"></a>
  **Пример на LMX · `nk_window_set_focus`**

  Вызовем `nk_window_set_focus` только при изменении настроек.

  ```lm2
  if: settingsChanged
      ui\nuklear\nk_window_set_focus(ctx name)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21432) · [Адаптер LMX: ui.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3174)

  Источник: [nuklear.h:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2038) · [Адаптер LMX: ui.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3174) · [nuklear.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2051) · [Адаптер LMX: ui.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3174)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8ffda1c85d951b9d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2051 (nuklear: nk_window_set_focus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2051) · [Адаптер LMX: ui.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3174)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`), `ctx` | Контекст текущего всплывающего окна либо содержащий именованные окна. |
| `name` | Имя окна для закрытия или проверки is_closed. |

- [`ui\nk_popup_close`](../../docs/core_catalog/bindings/ui.lm2#L8692)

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

  **Форма вызова [`nk_popup_close`](../../docs/core_catalog/bindings/ui.lm2#L8692):**

  ```lm2
  ui\nuklear\nk_popup_close(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:21648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21648) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

  Источник: [nuklear.h:3781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3781) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547) · [overview.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-867)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f25c3740b48aa74f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:3781 (nuklear: nk_popup_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-3781) · [Адаптер LMX: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8547)

- [`ui\nk_window_close`](../../docs/core_catalog/bindings/ui.lm2#L3182)

  # # nk_window_close Закрывает окно и помечает его для освобождения в конце frame ```c void nk_window_close(struct nk_context *ctx, const char *name); ```

  **Форма вызова [`nk_window_close`](../../docs/core_catalog/bindings/ui.lm2#L3182):**

  ```lm2
  ui\nuklear\nk_window_close(input_ctx input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter | Описание
  ------------|-----------------------------------------------------------

  </details>

  **Реализация в заголовке:** [nuklear.h:21326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21326) · [Адаптер LMX: ui.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3174)

  Источник: [nuklear.h:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2071) · [Адаптер LMX: ui.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3174) · [nuklear.h:2084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2084) · [Адаптер LMX: ui.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3174)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_81682c171170f2e5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:2084 (nuklear: nk_window_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-2084) · [Адаптер LMX: ui.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3174)

- [`ui\nk_window_is_closed`](../../docs/core_catalog/bindings/ui.lm2#L1884)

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

  **Форма вызова [`nk_window_is_closed`](../../docs/core_catalog/bindings/ui.lm2#L1884):**

  ```lm2
  ui\nuklear\nk_window_is_closed(input_ctx input_name)
  ```

  <a id="worked-capi_76a3eaa3ba1ebda7"></a>
  **Пример на LMX · `nk_window_is_closed`**

  Сохраним ответ `nk_window_is_closed` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  ui\nuklear\nk_bool: flag := ui\nuklear\nk_window_is_closed(ctx name)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [nuklear.h:21272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21272) · [Адаптер LMX: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1863)

  Источник: [nuklear.h:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1907) · [Адаптер LMX: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1863) · [nuklear.h:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1922) · [Адаптер LMX: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1863)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_76a3eaa3ba1ebda7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:1922 (nuklear: nk_window_is_closed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-1922) · [Адаптер LMX: ui.lm2:1863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-1863)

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

- [`ui\mu_input_keydown`](../../docs/core_catalog/bindings/ui.lm2#L247)

  **Форма вызова [`mu_input_keydown`](../../docs/core_catalog/bindings/ui.lm2#L247):**

  ```lm2
  ui\microui\mu_input_keydown(input_ctx input_key)
  ```

  **Реализация C:** [microui.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-404)

  Источник: [microui.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-243) · [Адаптер LMX: ui.lm2:241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-241) · [microui.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-243) · [Адаптер LMX: ui.lm2:241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-241)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_eedd50edf66365f2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:243 (microui: mu_input_keydown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-243) · [Адаптер LMX: ui.lm2:241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-241)

- [`ui\mu_input_keyup`](../../docs/core_catalog/bindings/ui.lm2#L253)

  **Форма вызова [`mu_input_keyup`](../../docs/core_catalog/bindings/ui.lm2#L253):**

  ```lm2
  ui\microui\mu_input_keyup(input_ctx input_key)
  ```

  **Реализация C:** [microui.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-410)

  Источник: [microui.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-244) · [Адаптер LMX: ui.lm2:241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-241) · [microui.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-244) · [Адаптер LMX: ui.lm2:241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-241)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_042c8cf174be87d0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:244 (microui: mu_input_keyup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-244) · [Адаптер LMX: ui.lm2:241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-241)

- [`ui\mu_input_mousedown`](../../docs/core_catalog/bindings/ui.lm2#L330)

  **Форма вызова [`mu_input_mousedown`](../../docs/core_catalog/bindings/ui.lm2#L330):**

  ```lm2
  ui\microui\mu_input_mousedown(input_ctx input_x input_y input_btn)
  ```

  **Реализация C:** [microui.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-385)

  Источник: [microui.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-240) · [Адаптер LMX: ui.lm2:320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-320) · [microui.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-240) · [Адаптер LMX: ui.lm2:320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-320)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_8613e02d94caf006).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:240 (microui: mu_input_mousedown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-240) · [Адаптер LMX: ui.lm2:320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-320)

- [`ui\mu_input_mousemove`](../../docs/core_catalog/bindings/ui.lm2#L308)

  ========================================================================= * обработчики ввода *=========================================================================

  **Форма вызова [`mu_input_mousemove`](../../docs/core_catalog/bindings/ui.lm2#L308):**

  ```lm2
  ui\microui\mu_input_mousemove(input_ctx input_x input_y)
  ```

  **Реализация C:** [microui.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-380)

  Источник: [microui.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-376) · [microui.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-239) · [Адаптер LMX: ui.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-298)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_1d0c0b2ac3a89ace).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:239 (microui: mu_input_mousemove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-239) · [Адаптер LMX: ui.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-298)

- [`ui\mu_input_mouseup`](../../docs/core_catalog/bindings/ui.lm2#L338)

  **Форма вызова [`mu_input_mouseup`](../../docs/core_catalog/bindings/ui.lm2#L338):**

  ```lm2
  ui\microui\mu_input_mouseup(input_ctx input_x input_y input_btn)
  ```

  **Реализация C:** [microui.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-392)

  Источник: [microui.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-241) · [Адаптер LMX: ui.lm2:320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-320) · [microui.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-241) · [Адаптер LMX: ui.lm2:320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-320)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_82c3ed0e056e3cf9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:241 (microui: mu_input_mouseup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-241) · [Адаптер LMX: ui.lm2:320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-320)

- [`ui\mu_mouse_over`](../../docs/core_catalog/bindings/ui.lm2#L438)

  **Форма вызова [`mu_mouse_over`](../../docs/core_catalog/bindings/ui.lm2#L438):**

  ```lm2
  ui\microui\mu_mouse_over(input_ctx input_rect)
  ```

  **Реализация C:** [microui.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-672)

  Источник: [microui.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-265) · [Адаптер LMX: ui.lm2:431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-431) · [microui.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-265) · [Адаптер LMX: ui.lm2:431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-431)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_c0803dc311e54d6c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: microui.h:265 (microui: mu_mouse_over)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=ru#line-265) · [Адаптер LMX: ui.lm2:431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-431)

- [`ui\nk_input_char`](../../docs/core_catalog/bindings/ui.lm2#L3139)

  Копирует один символ ASCII во внутренний текстовый buffer.

  **Форма вызова [`nk_input_char`](../../docs/core_catalog/bindings/ui.lm2#L3139):**

  ```lm2
  ui\nuklear\nk_input_char(input_arg1 input_arg2)
  ```

  <a id="worked-capi_97c6f2dfbb6c9b56"></a>
  **Пример на LMX · `nk_input_char`**

  Посчитаем вызовы `nk_input_char` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui\nuklear\nk_input_char(inputStructNkContext1 inputChar2)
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

  **Реализация в заголовке:** [nuklear.h:18405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18405) · [Адаптер LMX: ui.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3132)

  Источник: [nuklear.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-908) · [Адаптер LMX: ui.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3132) · [nuklear.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-924) · [Адаптер LMX: ui.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3132)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_97c6f2dfbb6c9b56).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:924 (nuklear: nk_input_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-924) · [Адаптер LMX: ui.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-3132)

- [`ui\nk_input_key`](../../docs/core_catalog/bindings/ui.lm2#L4975)

  Отражает состояние определенного ключа в Nuklear

  **Форма вызова [`nk_input_key`](../../docs/core_catalog/bindings/ui.lm2#L4975):**

  ```lm2
  ui\nuklear\nk_input_key(input_arg1 input_arg2 input_down)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_input_key(struct nk_context*, enum nk_keys key, nk_bool down);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:18337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18337) · [Адаптер LMX: ui.lm2:4964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4964)

  Источник: [nuklear.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-862) · [Адаптер LMX: ui.lm2:4964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4964) · [nuklear.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-874) · [Адаптер LMX: ui.lm2:4964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4964)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9aa49e8dcd45ec22).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:874 (nuklear: nk_input_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-874) · [Адаптер LMX: ui.lm2:4964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-4964)

- [`ui\nk_input_motion`](../../docs/core_catalog/bindings/ui.lm2#L5701)

  Отражает текущую позицию мыши в Nuklear

  **Форма вызова [`nk_input_motion`](../../docs/core_catalog/bindings/ui.lm2#L5701):**

  ```lm2
  ui\nuklear\nk_input_motion(input_arg1 input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ```c
  void nk_input_motion(struct nk_context *ctx, int x, int y);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:18325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18325) · [Адаптер LMX: ui.lm2:5692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5692)

  Источник: [nuklear.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-848) · [Адаптер LMX: ui.lm2:5692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5692) · [nuklear.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-860) · [Адаптер LMX: ui.lm2:5692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5692)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4c23222a9cbe76be).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:860 (nuklear: nk_input_motion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-860) · [Адаптер LMX: ui.lm2:5692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5692)

- [`ui\nk_input_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L2260)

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

  **Форма вызова [`nk_input_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L2260):**

  ```lm2
  ui\nuklear\nk_input_mouse_clicked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация в заголовке:** [nuklear.h:18640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18640) · [Адаптер LMX: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2226)

  Источник: [nuklear.h:4974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4974) · [Адаптер LMX: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2226) · [node_editor.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-197)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c75069b08a92e28c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4974 (nuklear: nk_input_mouse_clicked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4974) · [Адаптер LMX: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2226)

- [`ui\nk_input_unicode`](../../docs/core_catalog/bindings/ui.lm2#L5955)

  Преобразует руну Юникода в UTF-8  и копирует результат во внутренний текстовый buffer.

  **Форма вызова [`nk_input_unicode`](../../docs/core_catalog/bindings/ui.lm2#L5955):**

  ```lm2
  ui\nuklear\nk_input_unicode(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: сохраняет до NK_INPUT_MAX byte между `nk_input_begin` и `nk_input_end`.

  ```c
  void nk_input_unicode(struct nk_context*, nk_rune rune);
  ```

  </details>

  **Реализация в заголовке:** [nuklear.h:18414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18414) · [Адаптер LMX: ui.lm2:5947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5947)

  Источник: [nuklear.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-941) · [Адаптер LMX: ui.lm2:5947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5947) · [nuklear.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-955) · [Адаптер LMX: ui.lm2:5947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5947)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_588a399f23546598).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:955 (nuklear: nk_input_unicode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-955) · [Адаптер LMX: ui.lm2:5947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-5947)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`i`) | Сохранённое состояние ввода Nuklear, которое читают проверки. |
| `arg2` (`id`), `arg2` (`key`) | Id выбирает кнопку мыши, key — клавишу. Pressed/released проверяет переход состояния, down — текущее нажатие. |

- [`ui\nk_input_has_mouse_click`](../../docs/core_catalog/bindings/ui.lm2#L2200)

  **Форма вызова [`nk_input_has_mouse_click`](../../docs/core_catalog/bindings/ui.lm2#L2200):**

  ```lm2
  ui\nuklear\nk_input_has_mouse_click(input_arg1 input_arg2)
  ```

  <a id="worked-capi_f583d75d667aab78"></a>
  **Пример на LMX · `nk_input_has_mouse_click`**

  Сохраним ответ `nk_input_has_mouse_click` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  ui\nuklear\nk_bool: flag := ui\nuklear\nk_input_has_mouse_click(inputStructNkInput1 inputEnumNkButtons2)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [nuklear.h:18423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18423) · [Адаптер LMX: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2192)

  Источник: [nuklear.h:4960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4960) · [Адаптер LMX: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2192) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4955) · [Адаптер LMX: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2192)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f583d75d667aab78).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4960 (nuklear: nk_input_has_mouse_click)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4960) · [Адаптер LMX: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2192)

- [`ui\nk_input_is_key_down`](../../docs/core_catalog/bindings/ui.lm2#L2306)

  **Форма вызова [`nk_input_is_key_down`](../../docs/core_catalog/bindings/ui.lm2#L2306):**

  ```lm2
  ui\nuklear\nk_input_is_key_down(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:18695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18695) · [Адаптер LMX: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2298)

  Источник: [nuklear.h:4980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4980) · [Адаптер LMX: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2298) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4955) · [Адаптер LMX: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2298)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4e8dd2f6a89c5a4a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4980 (nuklear: nk_input_is_key_down)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4980) · [Адаптер LMX: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2298)

- [`ui\nk_input_is_key_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2313)

  **Форма вызова [`nk_input_is_key_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2313):**

  ```lm2
  ui\nuklear\nk_input_is_key_pressed(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:18675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18675) · [Адаптер LMX: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2298)

  Источник: [nuklear.h:4978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4978) · [Адаптер LMX: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2298) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4955) · [Адаптер LMX: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2298)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9e704cbe91da003f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4978 (nuklear: nk_input_is_key_pressed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4978) · [Адаптер LMX: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2298)

- [`ui\nk_input_is_key_released`](../../docs/core_catalog/bindings/ui.lm2#L2320)

  **Форма вызова [`nk_input_is_key_released`](../../docs/core_catalog/bindings/ui.lm2#L2320):**

  ```lm2
  ui\nuklear\nk_input_is_key_released(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:18685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18685) · [Адаптер LMX: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2298)

  Источник: [nuklear.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4979) · [Адаптер LMX: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2298) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4955) · [Адаптер LMX: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2298)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9d2de3c33ee982fd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4979 (nuklear: nk_input_is_key_released)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4979) · [Адаптер LMX: ui.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2298)

- [`ui\nk_input_is_mouse_down`](../../docs/core_catalog/bindings/ui.lm2#L2207)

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

  **Форма вызова [`nk_input_is_mouse_down`](../../docs/core_catalog/bindings/ui.lm2#L2207):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_down(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:18647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18647) · [Адаптер LMX: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2192)

  Источник: [nuklear.h:4975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4975) · [Адаптер LMX: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2192) · [node_editor.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-335)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_74362c17943e7200).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4975 (nuklear: nk_input_is_mouse_down)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4975) · [Адаптер LMX: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2192)

- [`ui\nk_input_is_mouse_moved`](../../docs/core_catalog/bindings/ui.lm2#L8415)

  **Форма вызова [`nk_input_is_mouse_moved`](../../docs/core_catalog/bindings/ui.lm2#L8415):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_moved(input_arg1)
  ```

  **Реализация в заголовке:** [nuklear.h:18669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18669) · [Адаптер LMX: ui.lm2:8409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8409)

  Источник: [nuklear.h:4973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4973) · [Адаптер LMX: ui.lm2:8409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8409) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4955) · [Адаптер LMX: ui.lm2:8409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8409)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_528c2ca2d5124a46).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4973 (nuklear: nk_input_is_mouse_moved)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4973) · [Адаптер LMX: ui.lm2:8409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-8409)

- [`ui\nk_input_is_mouse_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2214)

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

  **Форма вызова [`nk_input_is_mouse_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2214):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_pressed(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:18653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18653) · [Адаптер LMX: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2192)

  Источник: [nuklear.h:4976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4976) · [Адаптер LMX: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2192) · [overview.c:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=ru#line-1498)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_68c2fd4c63cab2fa).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4976 (nuklear: nk_input_is_mouse_pressed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4976) · [Адаптер LMX: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2192)

- [`ui\nk_input_is_mouse_released`](../../docs/core_catalog/bindings/ui.lm2#L2221)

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

  **Форма вызова [`nk_input_is_mouse_released`](../../docs/core_catalog/bindings/ui.lm2#L2221):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_released(input_arg1 input_arg2)
  ```

  **Реализация в заголовке:** [nuklear.h:18663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18663) · [Адаптер LMX: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2192)

  Источник: [nuklear.h:4977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4977) · [Адаптер LMX: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2192) · [node_editor.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=ru#line-259)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6c29172f4ff28a2b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Исходник C: nuklear.h:4977 (nuklear: nk_input_is_mouse_released)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-4977) · [Адаптер LMX: ui.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-2192)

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

- [`ui\ShowFileDialogWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L10661)

  Создайте и запустите диалог файла с указанными свойствами.

  **Форма вызова [`SDL_ShowFileDialogWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L10661):**

  ```lm2
  ui\sdl\ShowFileDialogWithProperties(input_type input_callback input_userdata input_props)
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

  Источник: [SDL_dialog.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=ru#line-279) · [Адаптер LMX: ui.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10649) · [SDL_dialog.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=ru#line-326) · [Адаптер LMX: ui.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10649)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8badd6c6b18d578).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowFileDialogWithProperties](https://wiki.libsdl.org/SDL3/SDL_ShowFileDialogWithProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L10849)

  Создайте модальное окно сообщения.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ShowMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L10849):**

  ```lm2
  ui\sdl\ShowMessageBox(input_messageboxdata input_buttonid)
  ```

  <a id="worked-capi_02c36f684424171f"></a>
  **Пример на LMX · `SDL_ShowMessageBox`**

  Сохраним ответ `ShowMessageBox` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\sdl\ShowMessageBox(messageboxdata buttonid)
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

  Источник: [SDL_messagebox.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_messagebox.h&lang=ru#line-141) · [Адаптер LMX: ui.lm2:10839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10839) · [SDL_messagebox.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_messagebox.h&lang=ru#line-177) · [Адаптер LMX: ui.lm2:10839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10839)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02c36f684424171f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowMessageBox](https://wiki.libsdl.org/SDL3/SDL_ShowMessageBox) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowOpenFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10644)

  Отображает диалоговое окно, позволяющее пользователю выбрать файл в своей файловой системе.

  **Форма вызова [`SDL_ShowOpenFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10644):**

  ```lm2
  ui\sdl\ShowOpenFileDialog(input_callback input_userdata input_window input_filters input_nfilters input_default_location input_allow_many)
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

  Источник: [SDL_dialog.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=ru#line-115) · [Адаптер LMX: ui.lm2:10620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10620) · [SDL_dialog.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=ru#line-166) · [Адаптер LMX: ui.lm2:10620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10620)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2287105fb45b2c39).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowOpenFileDialog](https://wiki.libsdl.org/SDL3/SDL_ShowOpenFileDialog) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowOpenFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L10590)

  Отображает диалоговое окно, позволяющее пользователю выбрать папку в своей файловой системе.

  **Форма вызова [`SDL_ShowOpenFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L10590):**

  ```lm2
  ui\sdl\ShowOpenFolderDialog(input_callback input_userdata input_window input_default_location input_allow_many)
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

  Источник: [SDL_dialog.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=ru#line-217) · [Адаптер LMX: ui.lm2:10573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10573) · [SDL_dialog.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=ru#line-260) · [Адаптер LMX: ui.lm2:10573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10573)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d1bdfdf185259ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowOpenFolderDialog](https://wiki.libsdl.org/SDL3/SDL_ShowOpenFolderDialog) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowSaveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10615)

  Отображает диалоговое окно, позволяющее пользователю выбрать новый или существующий файл в своей файловой системе.

  **Форма вызова [`SDL_ShowSaveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10615):**

  ```lm2
  ui\sdl\ShowSaveFileDialog(input_callback input_userdata input_window input_filters input_nfilters input_default_location)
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

  Источник: [SDL_dialog.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=ru#line-168) · [Адаптер LMX: ui.lm2:10595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10595) · [SDL_dialog.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_dialog.h&lang=ru#line-215) · [Адаптер LMX: ui.lm2:10595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10595)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d899c41dee1cde08).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowSaveFileDialog](https://wiki.libsdl.org/SDL3/SDL_ShowSaveFileDialog) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowSimpleMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L10679)

  Отображение простого модального окна сообщения.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ShowSimpleMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L10679):**

  ```lm2
  ui\sdl\ShowSimpleMessageBox(input_flags input_title input_message input_window)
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

  Источник: [SDL_messagebox.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_messagebox.h&lang=ru#line-179) · [Адаптер LMX: ui.lm2:10666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10666) · [SDL_messagebox.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_messagebox.h&lang=ru#line-221) · [Адаптер LMX: ui.lm2:10666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_faab0f52fdcc3ee2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowSimpleMessageBox](https://wiki.libsdl.org/SDL3/SDL_ShowSimpleMessageBox) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\tinyfd_beep`](../../docs/core_catalog/bindings/ui.lm2#L14025)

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

  **Форма вызова [`tinyfd_beep`](../../docs/core_catalog/bindings/ui.lm2#L14025):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_beep()
  ```

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-738) · [tinyfiledialogs.c:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-4713)

  Источник: [tinyfiledialogs.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-120) · [Адаптер LMX: ui.lm2:14017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14017) · [tinyfiledialogs.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-132) · [Адаптер LMX: ui.lm2:14017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14017)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_b0dfe54c34813926).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_colorChooser`](../../docs/core_catalog/bindings/ui.lm2#L13859)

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

  **Форма вызова [`tinyfd_colorChooser`](../../docs/core_catalog/bindings/ui.lm2#L13859):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_colorChooser(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
  ```

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3572) · [tinyfiledialogs.c:8063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-8063)

  Источник: [tinyfiledialogs.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-175) · [Адаптер LMX: ui.lm2:13843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13843) · [tinyfiledialogs.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-177) · [Адаптер LMX: ui.lm2:13843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13843)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_e09d422fd0a1f36f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_colorChooserW`](../../docs/core_catalog/bindings/ui.lm2#L13943)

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

  **Форма вызова [`tinyfd_colorChooserW`](../../docs/core_catalog/bindings/ui.lm2#L13943):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_colorChooserW(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
  ```

  **Реализация C:** [tinyfiledialogs.c:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-2234)

  Источник: [tinyfiledialogs.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-239) · [Адаптер LMX: ui.lm2:13927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13927) · [tinyfiledialogs.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-240) · [Адаптер LMX: ui.lm2:13927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13927)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_21a08e64e3f97f8b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_inputBox`](../../docs/core_catalog/bindings/ui.lm2#L13724)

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

  **Форма вызова [`tinyfd_inputBox`](../../docs/core_catalog/bindings/ui.lm2#L13724):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_inputBox(input_aTitle input_aMessage input_aDefaultInput)
  ```

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3249) · [tinyfiledialogs.c:6074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-6074)

  Источник: [tinyfiledialogs.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-146) · [Адаптер LMX: ui.lm2:13712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13712) · [tinyfiledialogs.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-148) · [Адаптер LMX: ui.lm2:13712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13712)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_bcc1bd1be52c7ed5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_inputBoxW`](../../docs/core_catalog/bindings/ui.lm2#L13788)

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

  **Форма вызова [`tinyfd_inputBoxW`](../../docs/core_catalog/bindings/ui.lm2#L13788):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_inputBoxW(input_aTitle input_aMessage input_aDefaultInput)
  ```

  **Реализация C:** [tinyfiledialogs.c:1734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1734)

  Источник: [tinyfiledialogs.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-207) · [Адаптер LMX: ui.lm2:13776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13776) · [tinyfiledialogs.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-208) · [Адаптер LMX: ui.lm2:13776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13776)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_4353dd9aa618a7a4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_mbcsTo16`](../../docs/core_catalog/bindings/ui.lm2#L13695)

  **Форма вызова [`tinyfd_mbcsTo16`](../../docs/core_catalog/bindings/ui.lm2#L13695):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_mbcsTo16(input_aMbcsString)
  ```

  **Реализация C:** [tinyfiledialogs.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-644)

  Источник: [tinyfiledialogs.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-81) · [Адаптер LMX: ui.lm2:13690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13690) · [tinyfiledialogs.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-644)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_20fbeff760ac15fe).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_mbcsTo8`](../../docs/core_catalog/bindings/ui.lm2#L13686)

  **Форма вызова [`tinyfd_mbcsTo8`](../../docs/core_catalog/bindings/ui.lm2#L13686):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_mbcsTo8(input_aMbcsString)
  ```

  **Реализация C:** [tinyfiledialogs.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-730)

  Источник: [tinyfiledialogs.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-82) · [Адаптер LMX: ui.lm2:13681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13681) · [tinyfiledialogs.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-730)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_2c675eb71d39ace1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_messageBox`](../../docs/core_catalog/bindings/ui.lm2#L13838)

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

  **Форма вызова [`tinyfd_messageBox`](../../docs/core_catalog/bindings/ui.lm2#L13838):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_messageBox(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
  ```

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3108) · [tinyfiledialogs.c:4784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-4784)

  Источник: [tinyfiledialogs.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-138) · [Адаптер LMX: ui.lm2:13822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13822) · [tinyfiledialogs.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-140) · [Адаптер LMX: ui.lm2:13822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13822)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_02ea26d88014973f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_messageBoxW`](../../docs/core_catalog/bindings/ui.lm2#L13964)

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

  **Форма вызова [`tinyfd_messageBoxW`](../../docs/core_catalog/bindings/ui.lm2#L13964):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_messageBoxW(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
  ```

  **Реализация C:** [tinyfiledialogs.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1069)

  Источник: [tinyfiledialogs.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-198) · [Адаптер LMX: ui.lm2:13948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13948) · [tinyfiledialogs.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-199) · [Адаптер LMX: ui.lm2:13948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13948)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_f5ec86f33f5034dc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_notifyPopup`](../../docs/core_catalog/bindings/ui.lm2#L13739)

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

  **Форма вызова [`tinyfd_notifyPopup`](../../docs/core_catalog/bindings/ui.lm2#L13739):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_notifyPopup(input_aTitle input_aMessage input_aIconType)
  ```

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3229) · [tinyfiledialogs.c:5819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-5819)

  Источник: [tinyfiledialogs.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-134) · [Адаптер LMX: ui.lm2:13728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13728) · [hello.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=ru#line-129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_e012504a5eed87b3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_notifyPopupW`](../../docs/core_catalog/bindings/ui.lm2#L13803)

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

  **Форма вызова [`tinyfd_notifyPopupW`](../../docs/core_catalog/bindings/ui.lm2#L13803):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_notifyPopupW(input_aTitle input_aMessage input_aIconType)
  ```

  **Реализация C:** [tinyfiledialogs.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1545)

  Источник: [tinyfiledialogs.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-192) · [Адаптер LMX: ui.lm2:13792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13792) · [tinyfiledialogs.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-193) · [Адаптер LMX: ui.lm2:13792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13792)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_d760b37f9c1e3d0a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_openFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L13908)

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

  **Форма вызова [`tinyfd_openFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L13908):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_openFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
  ```

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3457) · [tinyfiledialogs.c:7146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-7146)

  Источник: [tinyfiledialogs.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-160) · [Адаптер LMX: ui.lm2:13887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13887) · [tinyfiledialogs.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-162) · [Адаптер LMX: ui.lm2:13887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13887)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_41c6386fe1198ce8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_openFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13990)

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

  **Форма вызова [`tinyfd_openFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13990):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_openFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
  ```

  **Реализация C:** [tinyfiledialogs.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1986)

  Источник: [tinyfiledialogs.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-222) · [Адаптер LMX: ui.lm2:13969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13969) · [tinyfiledialogs.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-223) · [Адаптер LMX: ui.lm2:13969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13969)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_333133fe17df35b0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_saveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L13882)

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

  **Форма вызова [`tinyfd_saveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L13882):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_saveFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
  ```

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3387) · [tinyfiledialogs.c:6672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-6672)

  Источник: [tinyfiledialogs.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-152) · [Адаптер LMX: ui.lm2:13864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13864) · [tinyfiledialogs.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-154) · [Адаптер LMX: ui.lm2:13864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13864)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_e20e409a0e200ba2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_saveFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L14013)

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

  **Форма вызова [`tinyfd_saveFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L14013):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_saveFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
  ```

  **Реализация C:** [tinyfiledialogs.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1884)

  Источник: [tinyfiledialogs.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-213) · [Адаптер LMX: ui.lm2:13995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13995) · [tinyfiledialogs.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-214) · [Адаптер LMX: ui.lm2:13995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13995)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_29af67c2bc7f1e25).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_selectFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L13708)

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

  **Форма вызова [`tinyfd_selectFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L13708):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_selectFolderDialog(input_aTitle input_aDefaultPath)
  ```

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3522) · [tinyfiledialogs.c:7736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-7736)

  Источник: [tinyfiledialogs.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-170) · [Адаптер LMX: ui.lm2:13699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13699) · [tinyfiledialogs.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-172) · [Адаптер LMX: ui.lm2:13699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13699)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_b64f9f1d81d3e561).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_selectFolderDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13772)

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

  **Форма вызова [`tinyfd_selectFolderDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13772):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_selectFolderDialogW(input_aTitle input_aDefaultPath)
  ```

  **Реализация C:** [tinyfiledialogs.c:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-2183)

  Источник: [tinyfiledialogs.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-233) · [Адаптер LMX: ui.lm2:13763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13763) · [tinyfiledialogs.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-234) · [Адаптер LMX: ui.lm2:13763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13763)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_36a58701e7a7ff56).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_utf16to8`](../../docs/core_catalog/bindings/ui.lm2#L13812)

  **Форма вызова [`tinyfd_utf16to8`](../../docs/core_catalog/bindings/ui.lm2#L13812):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf16to8(input_aUtf16string)
  ```

  **Реализация C:** [tinyfiledialogs.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-712)

  Источник: [tinyfiledialogs.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-84) · [Адаптер LMX: ui.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13807) · [tinyfiledialogs.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-712)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_9747372ede1a9e45).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_utf16toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L13817)

  **Форма вызова [`tinyfd_utf16toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L13817):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf16toMbcs(input_aUtf16string)
  ```

  **Реализация C:** [tinyfiledialogs.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-686)

  Источник: [tinyfiledialogs.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-80) · [Адаптер LMX: ui.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13807) · [tinyfiledialogs.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-686)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_fc4e34a691923208).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_utf8to16`](../../docs/core_catalog/bindings/ui.lm2#L13758)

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

  **Форма вызова [`tinyfd_utf8to16`](../../docs/core_catalog/bindings/ui.lm2#L13758):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf8to16(input_aUtf8string)
  ```

  **Реализация C:** [tinyfiledialogs.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-662)

  Источник: [tinyfiledialogs.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-83) · [Адаптер LMX: ui.lm2:13753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13753) · [hello.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=ru#line-176)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_a20e1a759424b96a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_utf8toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L13749)

  Вот несколько function, которые помогут вам конвертировать UTF-16 UTF-8 MBSC

  **Форма вызова [`tinyfd_utf8toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L13749):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf8toMbcs(input_aUtf8string)
  ```

  **Реализация C:** [tinyfiledialogs.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-704)

  Источник: [tinyfiledialogs.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-78) · [Адаптер LMX: ui.lm2:13743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13743) · [tinyfiledialogs.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-79) · [Адаптер LMX: ui.lm2:13743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13743)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_a2874539e7fd246d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

ACharVariableName или aIntVariableName — имя глобального строкового или целочисленного параметра tinyfiledialogs, значение которого запрашивается.

- [`ui\tinyfd_getGlobalChar`](../../docs/core_catalog/bindings/ui.lm2#L13666)

  ********** Функции 3 для C# (вам это не нужно в C или C++):

  **Форма вызова [`tinyfd_getGlobalChar`](../../docs/core_catalog/bindings/ui.lm2#L13666):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_getGlobalChar(input_aCharVariableName)
  ```

  <a id="worked-capi_2f500e747cc363d4"></a>
  **Пример на LMX · `tinyfd_getGlobalChar`**

  Сохраним адрес, возвращённый `tinyfd_getGlobalChar`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := ui\tinyfiledialogs\tinyfd_getGlobalChar(aCharVariableName)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [tinyfiledialogs.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-488)

  Источник: [tinyfiledialogs.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-90) · [Адаптер LMX: ui.lm2:13659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13659) · [tinyfiledialogs.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-91) · [Адаптер LMX: ui.lm2:13659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13659)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_2f500e747cc363d4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L13677)

  возвращает -1 при ошибке

  **Форма вызова [`tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L13677):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_getGlobalInt(input_aIntVariableName)
  ```

  **Реализация C:** [tinyfiledialogs.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-498)

  Источник: [tinyfiledialogs.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-92) · [Адаптер LMX: ui.lm2:13670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13670) · [tinyfiledialogs.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-498)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_5ac89950768b6cae).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

  <a id="scenario-more_systems_tinyfd_console_settings"></a>
  **Временно выбрать консольный режим диалогов**

  Сохраним настройку tinyfd_forceConsole и включим консольный режим для последующего вызова диалога. Обращение по имени позволяет настроить библиотеку через её публичные функции.

  ```lm3
  include: "../bindings/ui.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsTinyfdConsoleSettings:
      return: int
      run:
          int: original := ui\tinyfiledialogs\tinyfd_getGlobalInt("tinyfd_forceConsole")
          Standard\assert(original >= 0)
          Standard\assert(ui\tinyfiledialogs\tinyfd_setGlobalInt("tinyfd_forceConsole" 1) = 1)
          Standard\assert(ui\tinyfiledialogs\tinyfd_getGlobalInt("tinyfd_forceConsole") = 1)
          Standard\assert(ui\tinyfiledialogs\tinyfd_setGlobalInt("unknown_setting" 1) = -1)
          Standard\assert(ui\tinyfiledialogs\tinyfd_setGlobalInt("tinyfd_forceConsole" original) = original)
          Standard\assert(ui\tinyfiledialogs\tinyfd_getGlobalInt("tinyfd_forceConsole") = original)
          Standard\puts("dialog console preference set and restored")
          return: 0
  ```

  Чтение возвращает установленное значение 1. Неизвестное имя отвергается значением −1, а исходная настройка восстанавливается.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinyfd_console_settings.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinyfd_console_settings.lm3&lang=ru&ref=main#line-1)

<a id="example-capi_5ac89950768b6cae"></a>
#### Пример на LMX · `tinyfd_getGlobalInt`

Запросим настройку диалогов по имени `lmx_unknown_option`. Имя передаётся строкой C.

```lm2
UnknownOption:
    const: @char: name
    return: int
    run:
        int: option := ui\tinyfiledialogs\tinyfd_getGlobalInt(name)
        return: option = -1
```

Для неизвестного имени библиотека возвращает −1. Этот случай стоит отличать от настройки со значением 0.

[`tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_5ac89950768b6cae) · [Исходные данные](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2#L46) · [Проверка вызова](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2#L59)

**Практические примеры**

- [Временно выбрать консольный режим диалогов](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#scenario-more_systems_tinyfd_console_settings)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

AIntVariableName — имя глобального целочисленного параметра tinyfiledialogs; aValue — новое значение.

- [`ui\tinyfd_setGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L13922)

  возвращает -1 при ошибке

  **Форма вызова [`tinyfd_setGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L13922):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_setGlobalInt(input_aIntVariableName input_aValue)
  ```

  <a id="worked-capi_320c029b6afce95d"></a>
  **Пример на LMX · `tinyfd_setGlobalInt`**

  Сверим ответ `tinyfd_setGlobalInt` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := ui\tinyfiledialogs\tinyfd_setGlobalInt(aIntVariableName aValue)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [tinyfiledialogs.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-513)

  Источник: [tinyfiledialogs.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-93) · [Адаптер LMX: ui.lm2:13913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13913) · [tinyfiledialogs.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-513)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_320c029b6afce95d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

<a id="purpose-clipboard"></a>
## Буфер обмена

Операции передают данные между приложением и системным буфером обмена.

| Аргументы | Назначение и применение |
| --- | --- |
| `mime_type`, `size` | Mime_type выбирает формат данных; GetClipboardData возвращает буфер и записывает его длину в байтах через size. |
| `callback`, `cleanup`, `userdata` | Callback предоставляет данные по запросу, cleanup освобождает принадлежащие приложению ресурсы; оба получают userdata. |
| `num_mime_types`, `mime_types` | При SetClipboardData это входной список форматов и число элементов. В GetClipboardMimeTypes num_mime_types — выходная длина возвращённого списка. |
| `text` | Входной текст, помещаемый в буфер обмена или primary selection. |

- [`ui\ClearClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10881)

  Очистите данные буфера обмена.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ClearClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10881):**

  ```lm2
  ui\sdl\ClearClipboardData()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetClipboardData

  </details>

  **Реализация C:** [SDL_clipboard.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-166)

  Источник: [SDL_clipboard.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-257) · [Адаптер LMX: ui.lm2:10874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10874) · [SDL_clipboard.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-269) · [Адаптер LMX: ui.lm2:10874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10874)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fea59071df487bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Буфер обмена](https://ru.wikipedia.org/wiki/%D0%91%D1%83%D1%84%D0%B5%D1%80_%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ClearClipboardData](https://wiki.libsdl.org/SDL3/SDL_ClearClipboardData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10694)

  Получите данные из буфера обмена для данного type mime.

  **Результат:** извлеченный buffer данных или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10694):**

  ```lm2
  ui\sdl\GetClipboardData(input_mime_type input_size)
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

  Источник: [SDL_clipboard.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-271) · [Адаптер LMX: ui.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10684) · [SDL_clipboard.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-290) · [Адаптер LMX: ui.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10684)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d4626bc4f00b44b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Буфер обмена](https://ru.wikipedia.org/wiki/%D0%91%D1%83%D1%84%D0%B5%D1%80_%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetClipboardData](https://wiki.libsdl.org/SDL3/SDL_GetClipboardData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetClipboardMimeTypes`](../../docs/core_catalog/bindings/ui.lm2#L11087)

  Получите список type mime, доступных в буфере обмена.

  **Результат:** array string с нулевым завершением type mime или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetClipboardMimeTypes`](../../docs/core_catalog/bindings/ui.lm2#L11087):**

  ```lm2
  ui\sdl\GetClipboardMimeTypes(input_num_mime_types)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetClipboardData

  </details>

  **Реализация C:** [SDL_clipboard.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-303)

  Источник: [SDL_clipboard.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-308) · [Адаптер LMX: ui.lm2:11079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11079) · [SDL_clipboard.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-323) · [Адаптер LMX: ui.lm2:11079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11079)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0661b3006e44e296).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Буфер обмена](https://ru.wikipedia.org/wiki/%D0%91%D1%83%D1%84%D0%B5%D1%80_%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetClipboardMimeTypes](https://wiki.libsdl.org/SDL3/SDL_GetClipboardMimeTypes) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10906)

  Получите текст UTF-8  из буфера обмена.

  **Результат:** текст буфера обмена в случае успеха или пустая string в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10906):**

  ```lm2
  ui\sdl\GetClipboardText()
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

  Источник: [SDL_clipboard.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-106) · [Адаптер LMX: ui.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10898) · [SDL_clipboard.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-123) · [Адаптер LMX: ui.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10898)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a9544d9e73ce07f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Буфер обмена](https://ru.wikipedia.org/wiki/%D0%91%D1%83%D1%84%D0%B5%D1%80_%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetClipboardText](https://wiki.libsdl.org/SDL3/SDL_GetClipboardText) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10914)

  Получите UTF-8 text из основного выбора.

  **Результат:** основной текст выбора в случае успеха или пустая string в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10914):**

  ```lm2
  ui\sdl\GetPrimarySelectionText()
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

  Источник: [SDL_clipboard.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-155) · [Адаптер LMX: ui.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10898) · [SDL_clipboard.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-172) · [Адаптер LMX: ui.lm2:10898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10898)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ab9496296345ea8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPrimarySelectionText](https://wiki.libsdl.org/SDL3/SDL_GetPrimarySelectionText) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\HasClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10506)

  Запросить, есть ли в буфере обмена данные для указанного type mime.

  **Результат:** true, если в буфере обмена существуют данные для указанного type mime, и false, если нет.

  **Форма вызова [`SDL_HasClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10506):**

  ```lm2
  ui\sdl\HasClipboardData(input_mime_type)
  ```

  <a id="worked-capi_e638e5dbaeef4456"></a>
  **Пример на LMX · `SDL_HasClipboardData`**

  Сохраним ответ `HasClipboardData` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\sdl\HasClipboardData(mime_type)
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

  Источник: [SDL_clipboard.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-292) · [Адаптер LMX: ui.lm2:10499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10499) · [SDL_clipboard.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-306) · [Адаптер LMX: ui.lm2:10499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10499)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e638e5dbaeef4456).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Буфер обмена](https://ru.wikipedia.org/wiki/%D0%91%D1%83%D1%84%D0%B5%D1%80_%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasClipboardData](https://wiki.libsdl.org/SDL3/SDL_HasClipboardData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\HasClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10888)

  Запросить, существует ли буфер обмена и содержит ли он непустую текстовую string.

  **Результат:** true, если в буфере обмена есть текст, или false, если его нет.

  **Форма вызова [`SDL_HasClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10888):**

  ```lm2
  ui\sdl\HasClipboardText()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetClipboardText
  са: SDL_SetClipboardText

  </details>

  **Реализация C:** [SDL_clipboard.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-400)

  Источник: [SDL_clipboard.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-125) · [Адаптер LMX: ui.lm2:10874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10874) · [SDL_clipboard.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-137) · [Адаптер LMX: ui.lm2:10874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10874)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8c0e017ed255deb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Буфер обмена](https://ru.wikipedia.org/wiki/%D0%91%D1%83%D1%84%D0%B5%D1%80_%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasClipboardText](https://wiki.libsdl.org/SDL3/SDL_HasClipboardText) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\HasPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10895)

  Запросить, существует ли основной выбор и содержит ли он непустую текстовую string.

  **Результат:** true, если основной выбор содержит текст, или false, если его нет.

  **Форма вызова [`SDL_HasPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10895):**

  ```lm2
  ui\sdl\HasPrimarySelectionText()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPrimarySelectionText
  са: SDL_SetPrimarySelectionText

  </details>

  **Реализация C:** [SDL_clipboard.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-469)

  Источник: [SDL_clipboard.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-174) · [Адаптер LMX: ui.lm2:10874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10874) · [SDL_clipboard.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-187) · [Адаптер LMX: ui.lm2:10874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10874)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5b3ee6e4002f4dbd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasPrimarySelectionText](https://wiki.libsdl.org/SDL3/SDL_HasPrimarySelectionText) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10568)

  Предоставьте данные буфера обмена OS.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10568):**

  ```lm2
  ui\sdl\SetClipboardData(input_callback input_cleanup input_userdata input_mime_types input_num_mime_types)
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

  Источник: [SDL_clipboard.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-224) · [Адаптер LMX: ui.lm2:10553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10553) · [SDL_clipboard.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-255) · [Адаптер LMX: ui.lm2:10553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10553)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9ada8f6ba9992000).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Буфер обмена](https://ru.wikipedia.org/wiki/%D0%91%D1%83%D1%84%D0%B5%D1%80_%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetClipboardData](https://wiki.libsdl.org/SDL3/SDL_SetClipboardData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10517)

  Поместите UTF-8 text в буфер обмена.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10517):**

  ```lm2
  ui\sdl\SetClipboardText(input_text)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetClipboardText
  са: SDL_HasClipboardText

  </details>

  **Реализация C:** [SDL_clipboard.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-354)

  Источник: [SDL_clipboard.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-90) · [Адаптер LMX: ui.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10510) · [SDL_clipboard.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-104) · [Адаптер LMX: ui.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10510)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_970dffee0f3123f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Буфер обмена](https://ru.wikipedia.org/wiki/%D0%91%D1%83%D1%84%D0%B5%D1%80_%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetClipboardText](https://wiki.libsdl.org/SDL3/SDL_SetClipboardText) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10524)

  Поместите UTF-8 text в основной выбор.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10524):**

  ```lm2
  ui\sdl\SetPrimarySelectionText(input_text)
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

  Источник: [SDL_clipboard.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-419) · [SDL_clipboard.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_clipboard.h&lang=ru#line-139) · [Адаптер LMX: ui.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10510)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8a3eff3adfa3d1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetPrimarySelectionText](https://wiki.libsdl.org/SDL3/SDL_SetPrimarySelectionText) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-tray"></a>
## Область уведомлений

Значок и меню связывают приложение с областью уведомлений рабочего окружения.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `entry` | Пункт системного tray menu для вызова действия или удаления. |
| `menu`, `pos`, `label`, `flags` | Menu — назначение нового пункта; pos — индекс вставки, -1 добавляет в конец. Label — UTF-8 подпись либо NULL для разделителя; flags задаёт вид и состояние пункта. |

- [`ui\ClickTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11032)

  Имитировать щелчок по входу в лоток.

  **Форма вызова [`SDL_ClickTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11032):**

  ```lm2
  ui\sdl\ClickTrayEntry(input_entry)
  ```

  <a id="worked-capi_230a5b09d3b76da9"></a>
  **Пример на LMX · `SDL_ClickTrayEntry`**

  Посчитаем вызовы `ClickTrayEntry` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ui\sdl\ClickTrayEntry(entry)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-117) · [unix/SDL_tray.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-690) · [windows/SDL_tray.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-677)

  Источник: [SDL_tray.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-443) · [Адаптер LMX: ui.lm2:11027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11027) · [SDL_tray.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-453) · [Адаптер LMX: ui.lm2:11027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11027)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_230a5b09d3b76da9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ClickTrayEntry](https://wiki.libsdl.org/SDL3/SDL_ClickTrayEntry) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\InsertTrayEntryAt`](../../docs/core_catalog/bindings/ui.lm2#L10795)

  Вставьте запись лотка в заданное положение.

  **Результат:** вновь созданная запись или NULL, если pos выходит за пределы.

  **Форма вызова [`SDL_InsertTrayEntryAt`](../../docs/core_catalog/bindings/ui.lm2#L10795):**

  ```lm2
  ui\sdl\InsertTrayEntryAt(input_menu input_pos input_label input_flags)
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

  Источник: [SDL_tray.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-284) · [Адаптер LMX: ui.lm2:10781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10781) · [SDL_tray.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-310) · [Адаптер LMX: ui.lm2:10781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10781)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_308f7972024f983d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_InsertTrayEntryAt](https://wiki.libsdl.org/SDL3/SDL_InsertTrayEntryAt) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\RemoveTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11038)

  Удаляет запись в лотке.

  **Форма вызова [`SDL_RemoveTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11038):**

  ```lm2
  ui\sdl\RemoveTrayEntry(input_entry)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTrayEntries
  са: SDL_InsertTrayEntryAt

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-75) · [unix/SDL_tray.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-462) · [windows/SDL_tray.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-438)

  Источник: [SDL_tray.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-269) · [Адаптер LMX: ui.lm2:11027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11027) · [SDL_tray.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-282) · [Адаптер LMX: ui.lm2:11027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11027)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa29e6af81bb8d3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RemoveTrayEntry](https://wiki.libsdl.org/SDL3/SDL_RemoveTrayEntry) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\UpdateTrays`](../../docs/core_catalog/bindings/ui.lm2#L10940)

  Обновите лотки.

  **Форма вызова [`SDL_UpdateTrays`](../../docs/core_catalog/bindings/ui.lm2#L10940):**

  ```lm2
  ui\sdl\UpdateTrays()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вызывается автоматически event loop и необходимо только в том случае, если вы используете лотки, но не обрабатываете события SDL.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-28) · [unix/SDL_tray.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-235) · [windows/SDL_tray.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-221)

  Источник: [SDL_tray.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-526) · [Адаптер LMX: ui.lm2:10929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10929) · [SDL_tray.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-536) · [Адаптер LMX: ui.lm2:10929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10929)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c1910ac07e6f653).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UpdateTrays](https://wiki.libsdl.org/SDL3/SDL_UpdateTrays) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `icon`, `tooltip` | Изображение и подсказка нового значка в системном tray. |
| `tray`, `entry` | Tray владеет корневым menu, entry — создаваемым submenu. |

- [`ui\CreateTray`](../../docs/core_catalog/bindings/ui.lm2#L10727)

  Создайте значок для размещения на панели задач операционной системы или аналогичный.

  **Результат:** Недавно созданный значок на панели задач.

  **Форма вызова [`SDL_CreateTray`](../../docs/core_catalog/bindings/ui.lm2#L10727):**

  ```lm2
  ui\sdl\CreateTray(input_icon input_tooltip)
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

  Источник: [SDL_tray.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-99) · [Адаптер LMX: ui.lm2:10717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10717) · [SDL_tray.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-121) · [Адаптер LMX: ui.lm2:10717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10717)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a15d25fef74406e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateTray](https://wiki.libsdl.org/SDL3/SDL_CreateTray) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\CreateTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L10952)

  Создайте меню для системного трея.

  **Результат:** вновь созданное меню.

  **Форма вызова [`SDL_CreateTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L10952):**

  ```lm2
  ui\sdl\CreateTrayMenu(input_tray)
  ```

  <a id="worked-capi_edf31518af32e891"></a>
  **Пример на LMX · `SDL_CreateTrayMenu`**

  Сохраним адрес, возвращённый `CreateTrayMenu`, и проверим его перед обращением к данным.

  ```lm2
  @ui\sdl\SDL_TrayMenu: address := ui\sdl\CreateTrayMenu(tray)
  int: hasAddress := address != 0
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

  Источник: [SDL_tray.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-153) · [Адаптер LMX: ui.lm2:10945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10945) · [SDL_tray.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-175) · [Адаптер LMX: ui.lm2:10945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10945)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edf31518af32e891).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateTrayMenu](https://wiki.libsdl.org/SDL3/SDL_CreateTrayMenu) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\CreateTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11009)

  Создайте подменю для записи на панели задач.

  **Результат:** вновь созданное меню.

  **Форма вызова [`SDL_CreateTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11009):**

  ```lm2
  ui\sdl\CreateTraySubmenu(input_entry)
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

  Источник: [SDL_tray.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-177) · [Адаптер LMX: ui.lm2:11002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11002) · [SDL_tray.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-199) · [Адаптер LMX: ui.lm2:11002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11002)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8a61631a186ff30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateTraySubmenu](https://wiki.libsdl.org/SDL3/SDL_CreateTraySubmenu) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Tray — значок системного tray; DestroyTray освобождает его вместе с принадлежащими ему menu и пунктами.

- [`ui\DestroyTray`](../../docs/core_catalog/bindings/ui.lm2#L10968)

  Уничтожает object лотка.

  **Форма вызова [`SDL_DestroyTray`](../../docs/core_catalog/bindings/ui.lm2#L10968):**

  ```lm2
  ui\sdl\DestroyTray(input_tray)
  ```

  <a id="worked-capi_3799887095b125bf"></a>
  **Пример на LMX · `SDL_DestroyTray`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      ui\sdl\DestroyTray(tray)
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

  Источник: [SDL_tray.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-455) · [Адаптер LMX: ui.lm2:10963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10963) · [SDL_tray.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-469) · [Адаптер LMX: ui.lm2:10963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10963)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3799887095b125bf).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DestroyTray](https://wiki.libsdl.org/SDL3/SDL_DestroyTray) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `menu`, `entry`, `tray` | Объект, чьи подпись, состояние, родитель или вложенное menu запрашиваются. |
| `count` | Выходное число пунктов в массиве, возвращаемом GetTrayEntries. |

- [`ui\GetTrayEntries`](../../docs/core_catalog/bindings/ui.lm2#L10810)

  Возвращает список записей в меню по порядку.

  **Результат:** список записей в данном меню, завершающийся NULL. pointer становится недействительным при вызове любой function, которая вставляет или удаляет записи в меню.

  **Форма вызова [`SDL_GetTrayEntries`](../../docs/core_catalog/bindings/ui.lm2#L10810):**

  ```lm2
  ui\sdl\GetTrayEntries(input_menu input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RemoveTrayEntry
  са: SDL_InsertTrayEntryAt

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-69) · [unix/SDL_tray.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-449) · [windows/SDL_tray.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-425)

  Источник: [SDL_tray.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-249) · [Адаптер LMX: ui.lm2:10800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10800) · [SDL_tray.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-267) · [Адаптер LMX: ui.lm2:10800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10800)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52d5000c1990d9ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTrayEntries](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntries) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L10991)

  Проверяет, проверена ли запись.

  **Результат:** true, если запись проверена; ложь в противном случае.

  **Форма вызова [`SDL_GetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L10991):**

  ```lm2
  ui\sdl\GetTrayEntryChecked(input_entry)
  ```

  <a id="worked-capi_0a2d477ff57362d6"></a>
  **Пример на LMX · `SDL_GetTrayEntryChecked`**

  Сохраним ответ `GetTrayEntryChecked` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\sdl\GetTrayEntryChecked(entry)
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

  Источник: [SDL_tray.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-372) · [Адаптер LMX: ui.lm2:10984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10984) · [SDL_tray.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-389) · [Адаптер LMX: ui.lm2:10984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10984)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a2d477ff57362d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTrayEntryChecked](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntryChecked) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L10998)

  Проверяет, включена ли запись.

  **Результат:** true, если запись включена; ложь в противном случае.

  **Форма вызова [`SDL_GetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L10998):**

  ```lm2
  ui\sdl\GetTrayEntryEnabled(input_entry)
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

  Источник: [SDL_tray.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-408) · [Адаптер LMX: ui.lm2:10984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10984) · [SDL_tray.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-423) · [Адаптер LMX: ui.lm2:10984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10984)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40961cf49c36b7c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTrayEntryEnabled](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntryEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L10980)

  Получает метку записи.

  **Результат:** метка записи в UTF-8 encoding.

  **Форма вызова [`SDL_GetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L10980):**

  ```lm2
  ui\sdl\GetTrayEntryLabel(input_entry)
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

  Источник: [SDL_tray.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-334) · [Адаптер LMX: ui.lm2:10973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10973) · [SDL_tray.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-351) · [Адаптер LMX: ui.lm2:10973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10973)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1dca80692455025f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTrayEntryLabel](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntryLabel) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayEntryParent`](../../docs/core_catalog/bindings/ui.lm2#L11016)

  Получает меню, содержащее определенную запись в трее.

  **Результат:** родительское меню.

  **Форма вызова [`SDL_GetTrayEntryParent`](../../docs/core_catalog/bindings/ui.lm2#L11016):**

  ```lm2
  ui\sdl\GetTrayEntryParent(input_entry)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_InsertTrayEntryAt

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-121) · [unix/SDL_tray.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-705) · [windows/SDL_tray.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-692)

  Источник: [SDL_tray.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-471) · [Адаптер LMX: ui.lm2:11002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11002) · [SDL_tray.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-484) · [Адаптер LMX: ui.lm2:11002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11002)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17ab70f30e0d21c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTrayEntryParent](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntryParent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L10959)

  Получает ранее созданное меню панели задач.

  **Результат:** вновь созданное меню.

  **Форма вызова [`SDL_GetTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L10959):**

  ```lm2
  ui\sdl\GetTrayMenu(input_tray)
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

  Источник: [SDL_tray.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-201) · [Адаптер LMX: ui.lm2:10945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10945) · [SDL_tray.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-223) · [Адаптер LMX: ui.lm2:10945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10945)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eb0e8ad859b8d7cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTrayMenu](https://wiki.libsdl.org/SDL3/SDL_GetTrayMenu) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayMenuParentEntry`](../../docs/core_catalog/bindings/ui.lm2#L11061)

  Получает запись, для которой меню является подменю, если текущее меню является подменю.

  **Результат:** родительская запись или NULL, если это меню не является подменю.

  **Форма вызова [`SDL_GetTrayMenuParentEntry`](../../docs/core_catalog/bindings/ui.lm2#L11061):**

  ```lm2
  ui\sdl\GetTrayMenuParentEntry(input_menu)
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

  Источник: [SDL_tray.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-486) · [Адаптер LMX: ui.lm2:11054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11054) · [SDL_tray.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-504) · [Адаптер LMX: ui.lm2:11054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11054)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ec22f6f28c236c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTrayMenuParentEntry](https://wiki.libsdl.org/SDL3/SDL_GetTrayMenuParentEntry) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayMenuParentTray`](../../docs/core_catalog/bindings/ui.lm2#L11050)

  Получает область, для которой это меню является меню первого уровня, если текущее меню не является подменю.

  **Результат:** родительский лоток или NULL, если это меню является подменю.

  **Форма вызова [`SDL_GetTrayMenuParentTray`](../../docs/core_catalog/bindings/ui.lm2#L11050):**

  ```lm2
  ui\sdl\GetTrayMenuParentTray(input_menu)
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

  Источник: [SDL_tray.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-506) · [Адаптер LMX: ui.lm2:11043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11043) · [SDL_tray.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-524) · [Адаптер LMX: ui.lm2:11043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11043)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b669bef41cb8cf07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTrayMenuParentTray](https://wiki.libsdl.org/SDL3/SDL_GetTrayMenuParentTray) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11023)

  Получает ранее созданное подменю записи лотка.

  **Результат:** вновь созданное меню.

  **Форма вызова [`SDL_GetTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11023):**

  ```lm2
  ui\sdl\GetTraySubmenu(input_entry)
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

  Источник: [SDL_tray.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-225) · [Адаптер LMX: ui.lm2:11002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11002) · [SDL_tray.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-247) · [Адаптер LMX: ui.lm2:11002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11002)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7490c721bb8c01b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTraySubmenu](https://wiki.libsdl.org/SDL3/SDL_GetTraySubmenu) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `entry`, `checked`, `enabled`, `label` | Entry — пункт tray menu; setters задают отметку checked, доступность enabled или подпись label. |
| `callback`, `userdata` | Обработчик выбора пункта и данные для его вызова. |
| `tray`, `icon`, `tooltip` | Tray — изменяемый значок; icon заменяет изображение, tooltip — текст подсказки. |

- [`ui\SetTrayEntryCallback`](../../docs/core_catalog/bindings/ui.lm2#L10741)

  Устанавливает callback, который будет вызываться при выборе записи.

  **Форма вызова [`SDL_SetTrayEntryCallback`](../../docs/core_catalog/bindings/ui.lm2#L10741):**

  ```lm2
  ui\sdl\SetTrayEntryCallback(input_entry input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTrayEntries
  са: SDL_InsertTrayEntryAt

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-113) · [unix/SDL_tray.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-680) · [windows/SDL_tray.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-667)

  Источник: [SDL_tray.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-425) · [Адаптер LMX: ui.lm2:10732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10732) · [SDL_tray.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-441) · [Адаптер LMX: ui.lm2:10732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10732)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d14e02d37a6d4bb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTrayEntryCallback](https://wiki.libsdl.org/SDL3/SDL_SetTrayEntryCallback) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L10765)

  Устанавливает, проверяется ли запись.

  **Форма вызова [`SDL_SetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L10765):**

  ```lm2
  ui\sdl\SetTrayEntryChecked(input_entry input_checked)
  ```

  <a id="worked-capi_389d3166311dabee"></a>
  **Пример на LMX · `SDL_SetTrayEntryChecked`**

  Вызовем `SetTrayEntryChecked` только при изменении настроек.

  ```lm2
  if: settingsChanged
      ui\sdl\SetTrayEntryChecked(entry checked)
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

  Источник: [SDL_tray.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-353) · [Адаптер LMX: ui.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10758) · [SDL_tray.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-370) · [Адаптер LMX: ui.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10758)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_389d3166311dabee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTrayEntryChecked](https://wiki.libsdl.org/SDL3/SDL_SetTrayEntryChecked) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L10776)

  Устанавливает, включена ли запись.

  **Форма вызова [`SDL_SetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L10776):**

  ```lm2
  ui\sdl\SetTrayEntryEnabled(input_entry input_enabled)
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

  Источник: [SDL_tray.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-391) · [Адаптер LMX: ui.lm2:10769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10769) · [SDL_tray.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-406) · [Адаптер LMX: ui.lm2:10769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10769)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f4937470efccb31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTrayEntryEnabled](https://wiki.libsdl.org/SDL3/SDL_SetTrayEntryEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L10753)

  Устанавливает метку записи.

  **Форма вызова [`SDL_SetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L10753):**

  ```lm2
  ui\sdl\SetTrayEntryLabel(input_entry input_label)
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

  Источник: [SDL_tray.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-312) · [Адаптер LMX: ui.lm2:10746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10746) · [SDL_tray.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-332) · [Адаптер LMX: ui.lm2:10746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10746)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee54994fe95c8c01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTrayEntryLabel](https://wiki.libsdl.org/SDL3/SDL_SetTrayEntryLabel) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayIcon`](../../docs/core_catalog/bindings/ui.lm2#L10834)

  Обновляет значок значка на панели задач.

  **Форма вызова [`SDL_SetTrayIcon`](../../docs/core_catalog/bindings/ui.lm2#L10834):**

  ```lm2
  ui\sdl\SetTrayIcon(input_tray input_icon)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateTray

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-38) · [unix/SDL_tray.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-330) · [windows/SDL_tray.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-327)

  Источник: [SDL_tray.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-123) · [Адаптер LMX: ui.lm2:10827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10827) · [SDL_tray.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-136) · [Адаптер LMX: ui.lm2:10827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10827)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_18d42047e0c17b7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTrayIcon](https://wiki.libsdl.org/SDL3/SDL_SetTrayIcon) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayTooltip`](../../docs/core_catalog/bindings/ui.lm2#L10822)

  Обновляет подсказку значка на панели задач.

  **Форма вызова [`SDL_SetTrayTooltip`](../../docs/core_catalog/bindings/ui.lm2#L10822):**

  ```lm2
  ui\sdl\SetTrayTooltip(input_tray input_tooltip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем лоток.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateTray

  </details>

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-42) · [unix/SDL_tray.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-354) · [windows/SDL_tray.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-353)

  Источник: [SDL_tray.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-138) · [Адаптер LMX: ui.lm2:10815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10815) · [SDL_tray.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_tray.h&lang=ru#line-151) · [Адаптер LMX: ui.lm2:10815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-10815)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80281af0ef82c1a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTrayTooltip](https://wiki.libsdl.org/SDL3/SDL_SetTrayTooltip) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

[Все группы операторов](../operators.ru.md)
