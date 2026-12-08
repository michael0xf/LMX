# Пользовательский интерфейс

Пользовательский интерфейс — библиотеки microui, Nuklear, SDL 3 и tinyfiledialogs.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Интерфейс собирается из окон, размещения и элементов управления. В каждом кадре передают события ввода, строят нужные элементы и получают команды рисования; диалоги и буфер обмена связывают интерфейс с окружением пользователя.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| tinyfiledialogs | [Справка](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L13841) | Системные диалоги сообщений, выбора файла, папки и цвета. |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L9) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L916) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L10453) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`ui\GetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L11231)

  Получите текущий обработчик утверждений.

  **Результат:** SDL_AssertionHandler, который вызывается, когда срабатывает утверждение.

  **Форма вызова [`SDL_GetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L11231):**

  ```lm2
  ui\sdl\GetAssertionHandler(input_puserdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_assert.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=ru#line-435)

  Источник: [SDL_assert.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L627) · [SDL_assert.h:650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L650)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73664eb88905c6fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetAssertionHandler](https://wiki.libsdl.org/SDL3/SDL_GetAssertionHandler) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L11083)

  Получите список всех ошибок утверждений.

  **Результат:** список всех неудачных утверждений или NULL, если список пуст. Эта memory не должна изменяться или освобождаться приложением. Этот pointer остается действительным до следующего вызова SDL_Quit() или SDL_ResetAssertionReport().

  **Форма вызова [`SDL_GetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L11083):**

  ```lm2
  ui\sdl\GetAssertionReport()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_assert.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=ru#line-411)

  Источник: [SDL_assert.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L652) · [SDL_assert.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L684)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_544d63b3f2934987).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetAssertionReport](https://wiki.libsdl.org/SDL3/SDL_GetAssertionReport) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetDefaultAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L11017)

  Получите обработчик утверждений по умолчанию.

  **Результат:** SDL_AssertionHandler по умолчанию, который вызывается при срабатывании утверждения.

  **Форма вызова [`SDL_GetDefaultAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L11017):**

  ```lm2
  ui\sdl\GetDefaultAssertionHandler()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_assert.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=ru#line-430)

  Источник: [SDL_assert.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L608) · [SDL_assert.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L625)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ccf9af9e3080c93).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDefaultAssertionHandler](https://wiki.libsdl.org/SDL3/SDL_GetDefaultAssertionHandler) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetPlatform`](../../docs/core_catalog/bindings/ui.lm2#L11028)

  Получите название платформы.

  **Результат:** название платформы. Если правильное имя платформы недоступно, возвращает string, начинающуюся с текста "Unknown".

  **Форма вызова [`SDL_GetPlatform`](../../docs/core_catalog/bindings/ui.lm2#L11028):**

  ```lm2
  ui\sdl\GetPlatform()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL.c&lang=ru#line-761)

  Источник: [SDL.c:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL.c#L760) · [SDL_platform.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_platform.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3160bae6e7be0a26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPlatform](https://wiki.libsdl.org/SDL3/SDL_GetPlatform) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\mu_get_id`](../../docs/core_catalog/bindings/ui.lm2#L214)

  **Форма вызова [`mu_get_id`](../../docs/core_catalog/bindings/ui.lm2#L214):**

  ```lm2
  ui\microui\mu_get_id(input_ctx input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-230)

  Источник: [microui.h:224](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L224) · [microui.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_e77b5d299ed23b20).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_get_id](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L224)

- [`ui\mu_pool_get`](../../docs/core_catalog/bindings/ui.lm2#L563)

  **Форма вызова [`mu_pool_get`](../../docs/core_catalog/bindings/ui.lm2#L563):**

  ```lm2
  ui\microui\mu_pool_get(input_ctx input_items input_len input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-361)

  Источник: [microui.h:236](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L236) · [microui.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_8ba51ec2cbb04ab7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_pool_get](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L236)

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

- [`ui\OpenURL`](../../docs/core_catalog/bindings/ui.lm2#L10692)

  Откройте URL/URI  в браузере или другом подходящем внешнем приложении.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_OpenURL`](../../docs/core_catalog/bindings/ui.lm2#L10692):**

  ```lm2
  ui\sdl\OpenURL(input_url)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_url.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fmisc%2FSDL_url.c&lang=ru#line-25)

  Источник: [SDL_misc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_misc.h#L41) · [SDL_misc.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_misc.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3a20e04451eefcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenURL](https://wiki.libsdl.org/SDL3/SDL_OpenURL) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ReportAssertion`](../../docs/core_catalog/bindings/ui.lm2#L10869)

  Никогда не звоните сюда напрямую.

  **Результат:** утверждать состояние.

  **Форма вызова [`SDL_ReportAssertion`](../../docs/core_catalog/bindings/ui.lm2#L10869):**

  ```lm2
  ui\sdl\ReportAssertion(input_data input_func input_file input_line)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_assert.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=ru#line-317)

  Источник: [SDL_assert.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L348) · [SDL_assert.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c59cc7769ad5c05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReportAssertion](https://wiki.libsdl.org/SDL3/SDL_ReportAssertion) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\mu_next_command`](../../docs/core_catalog/bindings/ui.lm2#L625)

  **Форма вызова [`mu_next_command`](../../docs/core_catalog/bindings/ui.lm2#L625):**

  ```lm2
  ui\microui\mu_next_command(input_ctx input_cmd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-437)

  Источник: [microui.h:248](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L248) · [microui.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_9f68b93aeeb0db4e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_next_command](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L248)

- [`ui\mu_pool_update`](../../docs/core_catalog/bindings/ui.lm2#L547)

  **Форма вызова [`mu_pool_update`](../../docs/core_catalog/bindings/ui.lm2#L547):**

  ```lm2
  ui\microui\mu_pool_update(input_ctx input_items input_idx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-371)

  Источник: [microui.h:237](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L237) · [microui.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_0345c61b95e44f04).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_pool_update](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L237)

- [`ui\mu_pop_id`](../../docs/core_catalog/bindings/ui.lm2#L807)

  **Форма вызова [`mu_pop_id`](../../docs/core_catalog/bindings/ui.lm2#L807):**

  ```lm2
  ui\microui\mu_pop_id(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-244)

  Источник: [microui.h:226](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_2b3284adfe27f1ea).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_pop_id](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L226)

- [`ui\mu_push_command`](../../docs/core_catalog/bindings/ui.lm2#L294)

  ========================================================================= * список команд *=========================================================================

  **Форма вызова [`mu_push_command`](../../docs/core_catalog/bindings/ui.lm2#L294):**

  ```lm2
  ui\microui\mu_push_command(input_ctx input_type input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-427)

  Источник: [microui.c:423](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L423) · [microui.h:247](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_07cc2a8d0a5d8757).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_push_command](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L247)

- [`ui\mu_push_id`](../../docs/core_catalog/bindings/ui.lm2#L226)

  **Форма вызова [`mu_push_id`](../../docs/core_catalog/bindings/ui.lm2#L226):**

  ```lm2
  ui\microui\mu_push_id(input_ctx input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-239)

  Источник: [microui.h:225](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L225) · [microui.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_7665d6b05cc96eb8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_push_id](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L225)

- [`ui\mu_vec2`](../../docs/core_catalog/bindings/ui.lm2#L34)

  **Форма вызова [`mu_vec2`](../../docs/core_catalog/bindings/ui.lm2#L34):**

  ```lm2
  ui\microui\mu_vec2(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-76)

  Источник: [microui.h:216](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L216) · [microui.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_1b7eb576f0330764).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_vec2](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L216)

- [`ui\nk__next`](../../docs/core_catalog/bindings/ui.lm2#L6341)

  Возвращает pointer команды рисования, указывающий на следующую команду в списке команд рисования.

  **Результат:** pointer команды рисования, указывающий на следующую команду в списке команд рисования

  **Форма вызова [`nk__next`](../../docs/core_catalog/bindings/ui.lm2#L6341):**

  ```lm2
  ui\nuklear\nk__next(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:19924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19924)

  Источник: [nuklear.h:1241](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1241) · [nuklear.h:1254](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1254)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e1d2945d4acfb543).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk__next](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1254)

- [`ui\nk_buffer_clear`](../../docs/core_catalog/bindings/ui.lm2#L8709)

  **Форма вызова [`nk_buffer_clear`](../../docs/core_catalog/bindings/ui.lm2#L8709):**

  ```lm2
  ui\nuklear\nk_buffer_clear(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:8792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8792)

  Источник: [nuklear.h:4466](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4466) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e76474596bd4cfc3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_buffer_clear](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4466)

- [`ui\nk_buffer_info`](../../docs/core_catalog/bindings/ui.lm2#L7748)

  **Форма вызова [`nk_buffer_info`](../../docs/core_catalog/bindings/ui.lm2#L7748):**

  ```lm2
  ui\nuklear\nk_buffer_info(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:8812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8812)

  Источник: [nuklear.h:4462](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4462) · [nuklear.h:4462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4462)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_99edc7a4026c9623).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_buffer_info](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4462)

- [`ui\nk_buffer_mark`](../../docs/core_catalog/bindings/ui.lm2#L2956)

  **Форма вызова [`nk_buffer_mark`](../../docs/core_catalog/bindings/ui.lm2#L2956):**

  ```lm2
  ui\nuklear\nk_buffer_mark(input_arg1 input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:8761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8761)

  Источник: [nuklear.h:4464](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4464) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_89300d788921dd2e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_buffer_mark](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4464)

- [`ui\nk_buffer_memory`](../../docs/core_catalog/bindings/ui.lm2#L8700)

  **Форма вызова [`nk_buffer_memory`](../../docs/core_catalog/bindings/ui.lm2#L8700):**

  ```lm2
  ui\nuklear\nk_buffer_memory(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:8824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8824)

  Источник: [nuklear.h:4468](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4468) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_13e4844b579162fe).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_buffer_memory](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4468)

- [`ui\nk_buffer_memory_const`](../../docs/core_catalog/bindings/ui.lm2#L8402)

  **Форма вызова [`nk_buffer_memory_const`](../../docs/core_catalog/bindings/ui.lm2#L8402):**

  ```lm2
  ui\nuklear\nk_buffer_memory_const(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:8831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8831)

  Источник: [nuklear.h:4469](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4469) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_64ee602cbaa3f5d6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_buffer_memory_const](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4469)

- [`ui\nk_buffer_push`](../../docs/core_catalog/bindings/ui.lm2#L2981)

  **Форма вызова [`nk_buffer_push`](../../docs/core_catalog/bindings/ui.lm2#L2981):**

  ```lm2
  ui\nuklear\nk_buffer_push(input_arg1 input_type input_memory input_size input_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:8753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8753)

  Источник: [nuklear.h:4463](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4463) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fea6a344238ea4a7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_buffer_push](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4463)

- [`ui\nk_buffer_total`](../../docs/core_catalog/bindings/ui.lm2#L8412)

  **Форма вызова [`nk_buffer_total`](../../docs/core_catalog/bindings/ui.lm2#L8412):**

  ```lm2
  ui\nuklear\nk_buffer_total(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:8838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8838)

  Источник: [nuklear.h:4470](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4470) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e0d237b60e208c44).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_buffer_total](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4470)

- [`ui\nk_clear`](../../docs/core_catalog/bindings/ui.lm2#L8795)

  Сбрасывает состояние context в конце frame.

  **Форма вызова [`nk_clear`](../../docs/core_catalog/bindings/ui.lm2#L8795):**

  ```lm2
  ui\nuklear\nk_clear(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:19702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19702)

  Источник: [nuklear.h:667](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L667) · [nuklear.h:680](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L680)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_51d1989995c3a660).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_clear](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L680)

- [`ui\nk_convert`](../../docs/core_catalog/bindings/ui.lm2#L6700)

  Преобразует все внутренние команды рисования в команды рисования vertex и заполняет три buffer vertex, командами рисования vertex и index vertex.

  **Результат:** один из error code перечисления nk_convert_result

  parameter | Описание
  --------------------------------|----------------------------------------------------------- NK_CONVERT_SUCCESS | Сигнализирует об успешной команде рисования для преобразования vertex buffer NK_CONVERT_INVALID_PARAM | При вызове function NK_CONVERT_COMMAND_BUFFER_FULL был передан недопустимый argument | Предоставленный buffer для хранения команд рисования заполнен или не удалось выделить дополнительную memory NK_CONVERT_VERTEX_BUFFER_FULL | Предоставленный buffer для хранения vertex заполнен или не удалось выделить дополнительную memory NK_CONVERT_ELEMENT_BUFFER_FULL | Предоставленный buffer для хранения index заполнен или не удалось выделить дополнительную memory.

  **Форма вызова [`nk_convert`](../../docs/core_catalog/bindings/ui.lm2#L6700):**

  ```lm2
  ui\nuklear\nk_convert(input_arg1 input_cmds input_vertices input_elements input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:11031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-11031)

  Источник: [nuklear.h:1270](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1270) · [nuklear.h:1299](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1299)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1b1696673d6f64fd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_convert](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1299)

- [`ui\nk_handle_id`](../../docs/core_catalog/bindings/ui.lm2#L1676)

  **Форма вызова [`nk_handle_id`](../../docs/core_catalog/bindings/ui.lm2#L1676):**

  ```lm2
  ui\nuklear\nk_handle_id(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24625)

  Источник: [nuklear.h:4022](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4022) · [nuklear.h:4022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4022)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ac516eef22e79533).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_handle_id](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4022)

- [`ui\nk_handle_ptr`](../../docs/core_catalog/bindings/ui.lm2#L8345)

  **Форма вызова [`nk_handle_ptr`](../../docs/core_catalog/bindings/ui.lm2#L8345):**

  ```lm2
  ui\nuklear\nk_handle_ptr(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:24618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-24618)

  Источник: [nuklear.h:4021](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4021) · [nuklear.h:4021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4021)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e63e7ddb46512735).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_handle_ptr](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4021)

- [`ui\nk_murmur_hash`](../../docs/core_catalog/bindings/ui.lm2#L1903)

  **Форма вызова [`nk_murmur_hash`](../../docs/core_catalog/bindings/ui.lm2#L1903):**

  ```lm2
  ui\nuklear\nk_murmur_hash(input_key input_len input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:7788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-7788)

  Источник: [nuklear.h:4047](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4047) · [nuklear.h:4047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4047)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ab616455116cd9c1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_murmur_hash](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4047)

- [`ui\nk_vec2`](../../docs/core_catalog/bindings/ui.lm2#L1651)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_vec2`](../../docs/core_catalog/bindings/ui.lm2#L1651):**

  ```lm2
  ui\nuklear\nk_vec2(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:6792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6792)

  Источник: [nuklear.h:4050](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4050) · [canvas.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b428487a7d4e1d0f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_vec2](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4050)

- [`ui\nk_vec2i`](../../docs/core_catalog/bindings/ui.lm2#L1752)

  **Форма вызова [`nk_vec2i`](../../docs/core_catalog/bindings/ui.lm2#L1752):**

  ```lm2
  ui\nuklear\nk_vec2i(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:6799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6799)

  Источник: [nuklear.h:4051](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4051) · [nuklear.h:4051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4051)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_26d1a063be19cc6d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_vec2i](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4051)

- [`ui\nk_vec2iv`](../../docs/core_catalog/bindings/ui.lm2#L1090)

  **Форма вызова [`nk_vec2iv`](../../docs/core_catalog/bindings/ui.lm2#L1090):**

  ```lm2
  ui\nuklear\nk_vec2iv(input_xy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:6812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6812)

  Источник: [nuklear.h:4053](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4053) · [nuklear.h:4053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4053)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_fa456cd26b908126).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_vec2iv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4053)

- [`ui\nk_vec2v`](../../docs/core_catalog/bindings/ui.lm2#L1035)

  **Форма вызова [`nk_vec2v`](../../docs/core_catalog/bindings/ui.lm2#L1035):**

  ```lm2
  ui\nuklear\nk_vec2v(input_xy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:6807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-6807)

  Источник: [nuklear.h:4052](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4052) · [nuklear.h:4052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4052)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_90960ed95cbdea23).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_vec2v](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4052)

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

- [`ui\ResetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L11091)

  Очистите список всех ошибок утверждений.

  **Форма вызова [`SDL_ResetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L11091):**

  ```lm2
  ui\sdl\ResetAssertionReport()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_assert.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=ru#line-416)

  Источник: [SDL_assert.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L686) · [SDL_assert.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L702)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86308883e385fc95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ResetAssertionReport](https://wiki.libsdl.org/SDL3/SDL_ResetAssertionReport) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\mu_init`](../../docs/core_catalog/bindings/ui.lm2#L787)

  **Форма вызова [`mu_init`](../../docs/core_catalog/bindings/ui.lm2#L787):**

  ```lm2
  ui\microui\mu_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-130)

  Источник: [microui.h:220](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L220)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_1369b8d08ade99f6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_init](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L220)

- [`ui\mu_pool_init`](../../docs/core_catalog/bindings/ui.lm2#L573)

  ========================================================================= * пул *=========================================================================

  **Форма вызова [`mu_pool_init`](../../docs/core_catalog/bindings/ui.lm2#L573):**

  ```lm2
  ui\microui\mu_pool_init(input_ctx input_items input_len input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-346)

  Источник: [microui.c:342](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L342) · [microui.h:235](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_6e65f834d74a240c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_pool_init](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L235)

- [`ui\nk_buffer_init`](../../docs/core_catalog/bindings/ui.lm2#L3010)

  **Форма вызова [`nk_buffer_init`](../../docs/core_catalog/bindings/ui.lm2#L3010):**

  ```lm2
  ui\nuklear\nk_buffer_init(input_arg1 input_arg2 input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:8602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8602)

  Источник: [nuklear.h:4460](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4460) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_02a7b11c0ca4fdf3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_buffer_init](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4460)

- [`ui\nk_buffer_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8721)

  **Форма вызова [`nk_buffer_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8721):**

  ```lm2
  ui\nuklear\nk_buffer_init_default(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:8591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8591)

  Источник: [nuklear.h:4458](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4458) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5896db6b37bc2a1c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_buffer_init_default](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4458)

- [`ui\nk_buffer_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L2995)

  **Форма вызова [`nk_buffer_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L2995):**

  ```lm2
  ui\nuklear\nk_buffer_init_fixed(input_arg1 input_memory input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:8619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8619)

  Источник: [nuklear.h:4461](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4461) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_46ccd7f699686cfc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_buffer_init_fixed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4461)

- [`ui\nk_buffer_reset`](../../docs/core_catalog/bindings/ui.lm2#L2963)

  **Форма вызова [`nk_buffer_reset`](../../docs/core_catalog/bindings/ui.lm2#L2963):**

  ```lm2
  ui\nuklear\nk_buffer_reset(input_arg1 input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:8771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8771)

  Источник: [nuklear.h:4465](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4465) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_73b1e58aecc9daae).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_buffer_reset](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4465)

- [`ui\nk_init`](../../docs/core_catalog/bindings/ui.lm2#L6312)

  # nk_init Инициализирует структуру `nk_context` с callback memory allocation, из которых nuklear может выделить memory. Используется внутри `nk_init_default` и обеспечивает интерфейс распределения кухонной мойки для nuklear. Может быть полезно для таких случаев, как мониторинг потребления memory.

  **Результат:** либо `false(0)` в случае неудачи, либо `true(1)` в случае успеха.

  **Форма вызова [`nk_init`](../../docs/core_catalog/bindings/ui.lm2#L6312):**

  ```lm2
  ui\nuklear\nk_init(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:19658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19658)

  Источник: [nuklear.h:627](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L627) · [nuklear.h:645](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L645)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_49f6b38ad3558d85).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_init](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L645)

- [`ui\nk_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L6668)

  Инициализирует структуру `nk_context` из двух разных фиксированных или растущих buffer.

  **Результат:** либо `false(0)` в случае неудачи, либо `true(1)` в случае успеха.

  **Форма вызова [`nk_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L6668):**

  ```lm2
  ui\nuklear\nk_init_custom(input_arg1 input_cmds input_pool input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:19637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19637)

  Источник: [nuklear.h:647](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L647) · [nuklear.h:665](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L665)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_0d577a8be5aa08e0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_init_custom](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L665)

- [`ui\nk_init_default`](../../docs/core_catalog/bindings/ui.lm2#L6557)

  # nk_init_default Инициализирует структуру `nk_context` с помощью allocator стандартной библиотеки по умолчанию. Следует использовать, если вы не хотите возиться с управлением memory в nuklear.

  **Результат:** либо `false(0)` в случае неудачи, либо `true(1)` в случае успеха.

  **Форма вызова [`nk_init_default`](../../docs/core_catalog/bindings/ui.lm2#L6557):**

  ```lm2
  ui\nuklear\nk_init_default(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:19616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19616)

  Источник: [nuklear.h:584](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L584) · [nuklear.h:600](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_24bfb7f80e50d418).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_init_default](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L600)

- [`ui\nk_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L6293)

  # nk_init_fixed Инициализирует структуру `nk_context` из одного блока memory фиксированного размера. Следует использовать, если вы хотите получить полный контроль над управлением memory nuklear. Особенно рекомендуется для систем с небольшим объемом memory или систем с виртуальной memory. В последнем случае вы можете просто выделить, например, 16 МБ виртуальной memory, и фактически будет выделен только необходимый объем memory.

  **Результат:** либо `false(0)` в случае неудачи, либо `true(1)` в случае успеха.

  **Форма вызова [`nk_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L6293):**

  ```lm2
  ui\nuklear\nk_init_fixed(input_arg1 input_memory input_size input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:19626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19626)

  Источник: [nuklear.h:602](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L602) · [nuklear.h:625](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L625)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_08f70698b1f2d195).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_init_fixed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L625)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `handler`, `userdata` | SDL получает новый обработчик проверок и данные, которые будет передавать ему. |
| `arg1` (`ctx`), `handle` | Nk_set_user_data сохраняет handle в контексте Nuklear для последующих команд отрисовки. |

- [`ui\SetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10705)

  Установите определяемый приложением обработчик утверждений.

  **Форма вызова [`SDL_SetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L10705):**

  ```lm2
  ui\sdl\SetAssertionHandler(input_handler input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_assert.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_assert.c&lang=ru#line-400)

  Источник: [SDL_assert.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L581) · [SDL_assert.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea4710800147be40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetAssertionHandler](https://wiki.libsdl.org/SDL3/SDL_SetAssertionHandler) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\nk_set_user_data`](../../docs/core_catalog/bindings/ui.lm2#L6192)

  Устанавливает текущие переданные пользовательские данные, передаваемые в каждую команду рисования.

  **Форма вызова [`nk_set_user_data`](../../docs/core_catalog/bindings/ui.lm2#L6192):**

  ```lm2
  ui\nuklear\nk_set_user_data(input_arg1 input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:19671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19671)

  Источник: [nuklear.h:695](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L695) · [nuklear.h:706](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L706)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a6ec798f94be84f4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_set_user_data](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L706)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Arg1 — буфер b у nk_buffer_free или контекст ctx у nk_free. Соответствующая функция освобождает принадлежащую объекту память.

- [`ui\nk_buffer_free`](../../docs/core_catalog/bindings/ui.lm2#L8715)

  **Форма вызова [`nk_buffer_free`](../../docs/core_catalog/bindings/ui.lm2#L8715):**

  ```lm2
  ui\nuklear\nk_buffer_free(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:8802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-8802)

  Источник: [nuklear.h:4467](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4467) · [nuklear.h:4445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4445)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_62b3da4a532fcdc9).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_buffer_free](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4467)

- [`ui\nk_free`](../../docs/core_catalog/bindings/ui.lm2#L8831)

  Освобождает всю memory, выделенную nuklear; Не требуется, если context был инициализирован с помощью `nk_init_fixed`.

  **Форма вызова [`nk_free`](../../docs/core_catalog/bindings/ui.lm2#L8831):**

  ```lm2
  ui\nuklear\nk_free(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:19680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19680)

  Источник: [nuklear.h:682](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L682) · [nuklear.h:692](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L692)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8d121012a0f9d66e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_free](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L692)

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

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-138)

  Источник: [microui.h:221](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_cd5612ad9db98577).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_begin](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L221)

- [`ui\mu_begin_popup`](../../docs/core_catalog/bindings/ui.lm2#L61)

  **Форма вызова [`mu_begin_popup`](../../docs/core_catalog/bindings/ui.lm2#L61):**

  ```lm2
  ui\microui\mu_begin_popup(input_ctx input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1179)

  Источник: [microui.h:291](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L291) · [microui.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_7f2c7a678beb9097).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_begin_popup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L291)

- [`ui\mu_begin_window_ex`](../../docs/core_catalog/bindings/ui.lm2#L169)

  **Форма вызова [`mu_begin_window_ex`](../../docs/core_catalog/bindings/ui.lm2#L169):**

  ```lm2
  ui\microui\mu_begin_window_ex(input_ctx input_title input_rect input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1083)

  Источник: [microui.h:288](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L288) · [microui.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_b96ef646545a947b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_begin_window_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L288)

- [`ui\mu_bring_to_front`](../../docs/core_catalog/bindings/ui.lm2#L534)

  **Форма вызова [`mu_bring_to_front`](../../docs/core_catalog/bindings/ui.lm2#L534):**

  ```lm2
  ui\microui\mu_bring_to_front(input_ctx input_cnt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-337)

  Источник: [microui.h:233](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L233) · [microui.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_b37e0f4a1dcce090).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_bring_to_front](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L233)

- [`ui\mu_end`](../../docs/core_catalog/bindings/ui.lm2#L762)

  **Форма вызова [`mu_end`](../../docs/core_catalog/bindings/ui.lm2#L762):**

  ```lm2
  ui\microui\mu_end(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-156)

  Источник: [microui.h:222](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_5aec43c5e9520547).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_end](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L222)

- [`ui\mu_end_popup`](../../docs/core_catalog/bindings/ui.lm2#L772)

  **Форма вызова [`mu_end_popup`](../../docs/core_catalog/bindings/ui.lm2#L772):**

  ```lm2
  ui\microui\mu_end_popup(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1186)

  Источник: [microui.h:292](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_78bd37124d0e84ff).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_end_popup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L292)

- [`ui\mu_end_window`](../../docs/core_catalog/bindings/ui.lm2#L782)

  **Форма вызова [`mu_end_window`](../../docs/core_catalog/bindings/ui.lm2#L782):**

  ```lm2
  ui\microui\mu_end_window(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1162)

  Источник: [microui.h:289](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_4c3ba45c0ba43af6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_end_window](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L289)

- [`ui\mu_open_popup`](../../docs/core_catalog/bindings/ui.lm2#L82)

  **Форма вызова [`mu_open_popup`](../../docs/core_catalog/bindings/ui.lm2#L82):**

  ```lm2
  ui\microui\mu_open_popup(input_ctx input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-1168)

  Источник: [microui.h:290](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L290) · [microui.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_bacfa7b7bef63452).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_open_popup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L290)

- [`ui\nk__begin`](../../docs/core_catalog/bindings/ui.lm2#L8780)

  Возвращает iterator списка команд рисования для перебора всех команд рисования, накопленных за один frame.

  **Результат:** pointer команды рисования, указывающий на первую команду в списке команд рисования

  **Форма вызова [`nk__begin`](../../docs/core_catalog/bindings/ui.lm2#L8780):**

  ```lm2
  ui\nuklear\nk__begin(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:19902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19902)

  Источник: [nuklear.h:1226](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1226) · [nuklear.h:1239](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1239)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4751e2be561dd940).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk__begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1239)

- [`ui\nk_begin`](../../docs/core_catalog/bindings/ui.lm2#L4929)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_begin`](../../docs/core_catalog/bindings/ui.lm2#L4929):**

  ```lm2
  ui\nuklear\nk_begin(input_ctx input_title input_bounds input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:20913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-20913)

  Источник: [nuklear.h:1539](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1539) · [nuklear.h:1559](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1559)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1781e192a863ac77).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1559)

- [`ui\nk_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3485)

  # # nk_begin_titled Расширенное окно начинается с отдельного заголовка и идентификатора, что позволяет разрешить несколько окон с одинаковым заголовком, но без имени.

  **Результат:** `true(1)`, если окно может быть заполнено виджетами с этого момента до `nk_end` или `false(0)` в противном случае, например, если оно свернуто.

  **Форма вызова [`nk_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3485):**

  ```lm2
  ui\nuklear\nk_begin_titled(input_ctx input_name input_title input_bounds input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:20919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-20919)

  Источник: [nuklear.h:1561](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1561) · [nuklear.h:1582](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1582)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_401c05d6bc0b40fc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_begin_titled](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1582)

- [`ui\nk_end`](../../docs/core_catalog/bindings/ui.lm2#L8989)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_end`](../../docs/core_catalog/bindings/ui.lm2#L8989):**

  ```lm2
  ui\nuklear\nk_end(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21074)

  Источник: [nuklear.h:1584](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1584) · [nuklear.h:1598](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1598)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_497ecf63b66acc89).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1598)

- [`ui\nk_group_begin`](../../docs/core_catalog/bindings/ui.lm2#L4537)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_group_begin`](../../docs/core_catalog/bindings/ui.lm2#L4537):**

  ```lm2
  ui\nuklear\nk_group_begin(input_arg1 input_title input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:23535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23535)

  Источник: [nuklear.h:2889](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2889) · [nuklear.h:2903](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2903)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cb04848447116e60).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_group_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2903)

- [`ui\nk_group_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3460)

  Запускает новую группу виджетов. Требуется предыдущая function макетирования для указания позиции/размера. ```c nk_bool nk_group_begin_titled(struct nk_context*, const char *name, const char *title, nk_flags); ```

  **Результат:** `true(1)`, если отображается и заполняется виджетами, или `false(0)` в противном случае.

  **Форма вызова [`nk_group_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L3460):**

  ```lm2
  ui\nuklear\nk_group_begin_titled(input_arg1 input_name input_title input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:23496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23496)

  Источник: [nuklear.h:2905](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2905) · [nuklear.h:2918](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2918)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e0cdf75283f456e4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_group_begin_titled](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2918)

- [`ui\nk_group_end`](../../docs/core_catalog/bindings/ui.lm2#L8838)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_group_end`](../../docs/core_catalog/bindings/ui.lm2#L8838):**

  ```lm2
  ui\nuklear\nk_group_end(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:23540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23540)

  Источник: [nuklear.h:2920](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2920) · [nuklear.h:2931](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2931)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_e72ff9a24cc37db1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_group_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2931)

- [`ui\nk_input_begin`](../../docs/core_catalog/bindings/ui.lm2#L8854)

  Начинает процесс зеркального отображения ввода со сброса текста, прокрутки мыши, предыдущего положения и перемещения мыши, а также переходов между состояниями клавиш.

  **Форма вызова [`nk_input_begin`](../../docs/core_catalog/bindings/ui.lm2#L8854):**

  ```lm2
  ui\nuklear\nk_input_begin(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18290)

  Источник: [nuklear.h:835](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L835) · [nuklear.h:846](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L846)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ed63e76093658728).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L846)

- [`ui\nk_input_end`](../../docs/core_catalog/bindings/ui.lm2#L8861)

  Завершите процесс зеркалирования ввода, сбросив состояние захвата мыши, чтобы гарантировать, что курсор мыши не будет захватываться бесконечно.

  **Форма вызова [`nk_input_end`](../../docs/core_catalog/bindings/ui.lm2#L8861):**

  ```lm2
  ui\nuklear\nk_input_end(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18310)

  Источник: [nuklear.h:957](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L957) · [nuklear.h:968](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L968)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_21e730ebd98c38d0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L968)

- [`ui\nk_list_view_begin`](../../docs/core_catalog/bindings/ui.lm2#L6751)

  **Форма вызова [`nk_list_view_begin`](../../docs/core_catalog/bindings/ui.lm2#L6751):**

  ```lm2
  ui\nuklear\nk_list_view_begin(input_arg1 input_out input_id input_arg4 input_row_height input_row_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:23631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23631)

  Источник: [nuklear.h:3302](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3302) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8351092d0cc2791f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_list_view_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3302)

- [`ui\nk_list_view_end`](../../docs/core_catalog/bindings/ui.lm2#L9065)

  **Форма вызова [`nk_list_view_end`](../../docs/core_catalog/bindings/ui.lm2#L9065):**

  ```lm2
  ui\nuklear\nk_list_view_end(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:23689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-23689)

  Источник: [nuklear.h:3303](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3303) · [nuklear.h:3303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3303)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_1a59149d7f1a8fbd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_list_view_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3303)

- [`ui\nk_popup_begin`](../../docs/core_catalog/bindings/ui.lm2#L5299)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_popup_begin`](../../docs/core_catalog/bindings/ui.lm2#L5299):**

  ```lm2
  ui\nuklear\nk_popup_begin(input_arg1 input_arg2 input_arg3 input_arg4 input_bounds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21468)

  Источник: [nuklear.h:3780](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3780) · [overview.c:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_cb19a20e33be4fe6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_popup_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3780)

- [`ui\nk_popup_end`](../../docs/core_catalog/bindings/ui.lm2#L8935)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_popup_end`](../../docs/core_catalog/bindings/ui.lm2#L8935):**

  ```lm2
  ui\nuklear\nk_popup_end(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21660)

  Источник: [nuklear.h:3782](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3782) · [overview.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_ac5885985bc8ee3e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_popup_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3782)

- [`ui\nk_style_hide_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8947)

  **Форма вызова [`nk_style_hide_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8947):**

  ```lm2
  ui\nuklear\nk_style_hide_cursor(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:19566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19566)

  Источник: [nuklear.h:3937](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3937) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c5a0c684f76a5114).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_style_hide_cursor](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3937)

- [`ui\nk_style_item_hide`](../../docs/core_catalog/bindings/ui.lm2#L8335)

  **Форма вызова [`nk_style_item_hide`](../../docs/core_catalog/bindings/ui.lm2#L8335):**

  ```lm2
  ui\nuklear\nk_style_item_hide()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [nuklear.h:18790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18790)

  Источник: [nuklear.h:5654](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5654)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7db956857cc70ed3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_style_item_hide](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5654)

- [`ui\nk_style_show_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8953)

  **Форма вызова [`nk_style_show_cursor`](../../docs/core_catalog/bindings/ui.lm2#L8953):**

  ```lm2
  ui\nuklear\nk_style_show_cursor(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:19561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-19561)

  Источник: [nuklear.h:3936](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3936) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2442a1e628b1408d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_style_show_cursor](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3936)

- [`ui\nk_window_collapse`](../../docs/core_catalog/bindings/ui.lm2#L3592)

  # # nk_window_collapse Обновляет состояние свертывания окна с именем ```c void nk_window_collapse(struct nk_context*, const char *name, enum nk_collapse_states state); ```.

  **Форма вызова [`nk_window_collapse`](../../docs/core_catalog/bindings/ui.lm2#L3592):**

  ```lm2
  ui\nuklear\nk_window_collapse(input_ctx input_name input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21380)

  Источник: [nuklear.h:2086](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2086) · [nuklear.h:2100](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2100)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_01b1405ed6a0267e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_collapse](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2100)

- [`ui\nk_window_collapse_if`](../../docs/core_catalog/bindings/ui.lm2#L3609)

  # # nk_window_collapse_if Обновляет состояние свертывания окна с заданным именем, если данное условие выполняется ```c void nk_window_collapse_if(struct nk_context*, const char *name, enum nk_collapse_states, int cond); ```

  **Форма вызова [`nk_window_collapse_if`](../../docs/core_catalog/bindings/ui.lm2#L3609):**

  ```lm2
  ui\nuklear\nk_window_collapse_if(input_ctx input_name input_state input_cond)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21398)

  Источник: [nuklear.h:2102](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2102) · [nuklear.h:2117](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2117)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_b3372cc955e56e13).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_collapse_if](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2117)

- [`ui\nk_window_find`](../../docs/core_catalog/bindings/ui.lm2#L2170)

  # # nk_window_find Находит и возвращает окно по переданному имени

  **Результат:** структура `nk_window`, указывающая на идентифицированное окно, или NULL, если окно с данным именем не найдено

  **Форма вызова [`nk_window_find`](../../docs/core_catalog/bindings/ui.lm2#L2170):**

  ```lm2
  ui\nuklear\nk_window_find(input_ctx input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21317)

  Источник: [nuklear.h:1600](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1600) · [nuklear.h:1616](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1616)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_39b2c246ebed4243).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_find](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1616)

- [`ui\nk_window_show`](../../docs/core_catalog/bindings/ui.lm2#L3624)

  # # nk_window_show обновляет состояние видимости окна с именем ```c void nk_window_show(struct nk_context*, const char *name, enum nk_show_states); ```

  **Форма вызова [`nk_window_show`](../../docs/core_catalog/bindings/ui.lm2#L3624):**

  ```lm2
  ui\nuklear\nk_window_show(input_ctx input_name input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21406)

  Источник: [nuklear.h:2119](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2119) · [nuklear.h:2132](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2132)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_025f17053cb97ace).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_show](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2132)

- [`ui\nk_window_show_if`](../../docs/core_catalog/bindings/ui.lm2#L3641)

  # # nk_window_show_if Обновляет состояние видимости окна с заданным именем, если выполняется заданное условие ```c void nk_window_show_if(struct nk_context*, const char *name, enum nk_show_states, int cond); ```

  **Форма вызова [`nk_window_show_if`](../../docs/core_catalog/bindings/ui.lm2#L3641):**

  ```lm2
  ui\nuklear\nk_window_show_if(input_ctx input_name input_state input_cond)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21423)

  Источник: [nuklear.h:2134](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2134) · [nuklear.h:2149](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2149)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_5d38556863a2f341).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_show_if](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2149)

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

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-331)

  Источник: [microui.h:232](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L232) · [microui.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_d263b1f54cb7ebdf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_get_container](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L232)

- [`ui\mu_get_current_container`](../../docs/core_catalog/bindings/ui.lm2#L749)

  **Форма вызова [`mu_get_current_container`](../../docs/core_catalog/bindings/ui.lm2#L749):**

  ```lm2
  ui\microui\mu_get_current_container(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-304)

  Источник: [microui.h:231](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_f3759cab1bd9548c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_get_current_container](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L231)

- [`ui\nk_item_is_any_active`](../../docs/core_catalog/bindings/ui.lm2#L8498)

  # # nk_item_is_any_active

  **Результат:** если какое-либо окно наведено или какой-либо виджет в данный момент активен.
  Может использоваться, чтобы решить, должен ли ввод обрабатываться UI или вашей конкретной обработкой ввода.
  Примером может быть UI и 3D-камера для перемещения внутри трехмерного пространства.


  ```c
  nk_bool nk_item_is_any_active(struct nk_context*);
  ```



  parameter | Описание
  ------------|----------------------------------------------------------- `true(1)`, если какое-либо окно наведено или какой-либо элемент активен, или `false(0)` в противном случае

  **Форма вызова [`nk_item_is_any_active`](../../docs/core_catalog/bindings/ui.lm2#L8498):**

  ```lm2
  ui\nuklear\nk_item_is_any_active(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21250)

  Источник: [nuklear.h:1972](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1972) · [nuklear.h:1988](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1988)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c39c3e6581821802).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_item_is_any_active](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1988)

- [`ui\nk_window_get_content_region`](../../docs/core_catalog/bindings/ui.lm2#L8584)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_window_get_content_region`](../../docs/core_catalog/bindings/ui.lm2#L8584):**

  ```lm2
  ui\nuklear\nk_window_get_content_region(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21132)

  Источник: [nuklear.h:1733](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1733) · [nuklear.h:1752](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1752)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_2ff381b020e1590f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_get_content_region](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1752)

- [`ui\nk_window_get_content_region_max`](../../docs/core_catalog/bindings/ui.lm2#L8597)

  # # nk_window_get_content_region_max

  **Результат:** нижняя правая позиция экрана видимого в данный момент и необрезанного пространства внутри текущего обрабатываемого окна.

  Структура `nk_vec2` с положением нижнего правого экрана (без offset полосы прокрутки) видимого пространства внутри текущего окна.

  **Форма вызова [`nk_window_get_content_region_max`](../../docs/core_catalog/bindings/ui.lm2#L8597):**

  ```lm2
  ui\nuklear\nk_window_get_content_region_max(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21149)

  Источник: [nuklear.h:1775](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1775) · [nuklear.h:1794](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1794)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9cc8bcbc39b46d05).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_get_content_region_max](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1794)

- [`ui\nk_window_get_content_region_min`](../../docs/core_catalog/bindings/ui.lm2#L8607)

  # # nk_window_get_content_region_min

  **Результат:** верхняя левая позиция видимого в данный момент и необрезанного пространства внутри текущего обрабатываемого окна.

  **Форма вызова [`nk_window_get_content_region_min`](../../docs/core_catalog/bindings/ui.lm2#L8607):**

  ```lm2
  ui\nuklear\nk_window_get_content_region_min(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21140)

  Источник: [nuklear.h:1754](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1754) · [nuklear.h:1773](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1773)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f57870da2e627d6c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_get_content_region_min](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1773)

- [`ui\nk_window_get_height`](../../docs/core_catalog/bindings/ui.lm2#L8476)

  # # nk_window_get_height

  **Результат:** высота текущего обрабатываемого окна.

  текущая высота окна

  **Форма вызова [`nk_window_get_height`](../../docs/core_catalog/bindings/ui.lm2#L8476):**

  ```lm2
  ui\nuklear\nk_window_get_height(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21124)

  Источник: [nuklear.h:1693](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1693) · [nuklear.h:1710](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1710)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_bdfa85cb93b0793e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_get_height](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1710)

- [`ui\nk_window_get_width`](../../docs/core_catalog/bindings/ui.lm2#L8483)

  nk_window_get_width

  **Результат:** ширина текущего обрабатываемого окна.

  текущая ширина окна

  **Форма вызова [`nk_window_get_width`](../../docs/core_catalog/bindings/ui.lm2#L8483):**

  ```lm2
  ui\nuklear\nk_window_get_width(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21116)

  Источник: [nuklear.h:1675](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1675) · [nuklear.h:1691](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1691)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_7bec1053f7d2c881).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_get_width](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1691)

- [`ui\nk_window_has_focus`](../../docs/core_catalog/bindings/ui.lm2#L8506)

  # # nk_window_has_focus

  **Результат:** если обрабатываемое в данный момент окно активно, `false(0)`, если текущее окно не активно, или `true(1)`, если оно активно

  **Форма вызова [`nk_window_has_focus`](../../docs/core_catalog/bindings/ui.lm2#L8506):**

  ```lm2
  ui\nuklear\nk_window_has_focus(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21199)

  Источник: [nuklear.h:1853](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1853) · [nuklear.h:1869](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1869)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_22bbcc1e9c6fa228).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_has_focus](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1869)

- [`ui\nk_window_is_active`](../../docs/core_catalog/bindings/ui.lm2#L2123)

  # # nk_window_is_active По какой-то причине то же, что и nk_window_has_focus ```c nk_bool nk_window_is_active(struct nk_context *ctx, const char *name); ```

  **Результат:** `true(1)`, если текущее окно активно, или `false(0)` окно не найдено или не активно.

  **Форма вызова [`nk_window_is_active`](../../docs/core_catalog/bindings/ui.lm2#L2123):**

  ```lm2
  ui\nuklear\nk_window_is_active(input_ctx input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21302)

  Источник: [nuklear.h:1941](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1941) · [nuklear.h:1955](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1955)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_14f0c6c51a7d24c8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_is_active](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1955)

- [`ui\nk_window_is_any_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8515)

  # # nk_window_is_any_hovered

  **Результат:** если наведено любое окно

  ```c
  nk_bool nk_window_is_any_hovered(struct nk_context*);
  ```



  parameter | Описание
  ------------|----------------------------------------------------------- `true(1)`, если наведено какое-либо окно, или `false(0)` в противном случае

  **Форма вызова [`nk_window_is_any_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8515):**

  ```lm2
  ui\nuklear\nk_window_is_any_hovered(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21223)

  Источник: [nuklear.h:1957](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1957) · [nuklear.h:1970](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1970)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c15626a7b4bdf484).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_is_any_hovered](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1970)

- [`ui\nk_window_is_collapsed`](../../docs/core_catalog/bindings/ui.lm2#L2145)

  # # nk_window_is_collapsed

  **Результат:** если окно с данным именем в данный момент свернуто/свернуто

  ```c
  nk_bool nk_window_is_collapsed(struct nk_context *ctx, const char *name);
  ```



  parameter | Описание
  ------------|----------------------------------------------------------- `true(1)`, если текущее окно свернуто, и `false(0)`, если окно не найдено или не свернуто

  **Форма вызова [`nk_window_is_collapsed`](../../docs/core_catalog/bindings/ui.lm2#L2145):**

  ```lm2
  ui\nuklear\nk_window_is_collapsed(input_ctx input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21257)

  Источник: [nuklear.h:1889](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1889) · [nuklear.h:1905](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1905)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_46cda6dda97548c5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_is_collapsed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1905)

- [`ui\nk_window_is_hidden`](../../docs/core_catalog/bindings/ui.lm2#L2156)

  # # nk_window_is_hidden

  **Результат:** если окно с данным именем скрыто

  ```c
  nk_bool nk_window_is_hidden(struct nk_context *ctx, const char *name);
  ```



  parameter | Описание
  ------------|----------------------------------------------------------- `true(1)`, если текущее окно скрыто или окно `false(0)` не найдено или не видно

  **Форма вызова [`nk_window_is_hidden`](../../docs/core_catalog/bindings/ui.lm2#L2156):**

  ```lm2
  ui\nuklear\nk_window_is_hidden(input_ctx input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21287)

  Источник: [nuklear.h:1924](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1924) · [nuklear.h:1939](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1939)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_a5c0017a31a4ea13).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_is_hidden](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1939)

- [`ui\nk_window_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8522)

  # # nk_window_is_hovered Возврат, если текущее окно наведено

  **Результат:** `true(1)`, если текущее окно наведено, или `false(0)` в противном случае.

  **Форма вызова [`nk_window_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8522):**

  ```lm2
  ui\nuklear\nk_window_is_hovered(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21208)

  Источник: [nuklear.h:1871](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1871) · [nuklear.h:1887](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1887)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_d1653c6c04ea3c32).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_is_hovered](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1887)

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

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-213)

  Источник: [microui.h:223](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L223) · [microui.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_df77cc2472027e23).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_set_focus](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L223)

- [`ui\nk_window_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L3440)

  # # nk_window_set_focus Устанавливает окно с заданным именем как активное ```c void nk_window_set_focus(struct nk_context*, const char *name); ```

  **Форма вызова [`nk_window_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L3440):**

  ```lm2
  ui\nuklear\nk_window_set_focus(input_ctx input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21432)

  Источник: [nuklear.h:2038](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2038) · [nuklear.h:2051](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2051)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_8ffda1c85d951b9d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_set_focus](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2051)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`), `ctx` | Контекст текущего всплывающего окна либо содержащий именованные окна. |
| `name` | Имя окна для закрытия или проверки is_closed. |

- [`ui\nk_popup_close`](../../docs/core_catalog/bindings/ui.lm2#L8929)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_popup_close`](../../docs/core_catalog/bindings/ui.lm2#L8929):**

  ```lm2
  ui\nuklear\nk_popup_close(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21648)

  Источник: [nuklear.h:3781](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3781) · [overview.c:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L867)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f25c3740b48aa74f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_popup_close](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3781)

- [`ui\nk_window_close`](../../docs/core_catalog/bindings/ui.lm2#L3432)

  # # nk_window_close Закрывает окно и помечает его для освобождения в конце frame ```c void nk_window_close(struct nk_context *ctx, const char *name); ```

  **Форма вызова [`nk_window_close`](../../docs/core_catalog/bindings/ui.lm2#L3432):**

  ```lm2
  ui\nuklear\nk_window_close(input_ctx input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21326)

  Источник: [nuklear.h:2071](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2071) · [nuklear.h:2084](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2084)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_81682c171170f2e5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_close](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2084)

- [`ui\nk_window_is_closed`](../../docs/core_catalog/bindings/ui.lm2#L2134)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_window_is_closed`](../../docs/core_catalog/bindings/ui.lm2#L2134):**

  ```lm2
  ui\nuklear\nk_window_is_closed(input_ctx input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:21272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-21272)

  Источник: [nuklear.h:1907](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1907) · [nuklear.h:1922](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1922)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_76a3eaa3ba1ebda7).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_window_is_closed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1922)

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

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-404)

  Источник: [microui.h:243](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L243) · [microui.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_eedd50edf66365f2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_input_keydown](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L243)

- [`ui\mu_input_keyup`](../../docs/core_catalog/bindings/ui.lm2#L253)

  **Форма вызова [`mu_input_keyup`](../../docs/core_catalog/bindings/ui.lm2#L253):**

  ```lm2
  ui\microui\mu_input_keyup(input_ctx input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-410)

  Источник: [microui.h:244](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L244) · [microui.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_042c8cf174be87d0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_input_keyup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L244)

- [`ui\mu_input_mousedown`](../../docs/core_catalog/bindings/ui.lm2#L330)

  **Форма вызова [`mu_input_mousedown`](../../docs/core_catalog/bindings/ui.lm2#L330):**

  ```lm2
  ui\microui\mu_input_mousedown(input_ctx input_x input_y input_btn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-385)

  Источник: [microui.h:240](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L240) · [microui.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_8613e02d94caf006).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_input_mousedown](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L240)

- [`ui\mu_input_mousemove`](../../docs/core_catalog/bindings/ui.lm2#L308)

  ========================================================================= * обработчики ввода *=========================================================================

  **Форма вызова [`mu_input_mousemove`](../../docs/core_catalog/bindings/ui.lm2#L308):**

  ```lm2
  ui\microui\mu_input_mousemove(input_ctx input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-380)

  Источник: [microui.c:376](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L376) · [microui.h:239](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_1d0c0b2ac3a89ace).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_input_mousemove](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L239)

- [`ui\mu_input_mouseup`](../../docs/core_catalog/bindings/ui.lm2#L338)

  **Форма вызова [`mu_input_mouseup`](../../docs/core_catalog/bindings/ui.lm2#L338):**

  ```lm2
  ui\microui\mu_input_mouseup(input_ctx input_x input_y input_btn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-392)

  Источник: [microui.h:241](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L241) · [microui.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_82c3ed0e056e3cf9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_input_mouseup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L241)

- [`ui\mu_mouse_over`](../../docs/core_catalog/bindings/ui.lm2#L438)

  **Форма вызова [`mu_mouse_over`](../../docs/core_catalog/bindings/ui.lm2#L438):**

  ```lm2
  ui\microui\mu_mouse_over(input_ctx input_rect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [microui.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=ru#line-672)

  Источник: [microui.h:265](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L265) · [microui.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_microui.ru.md#method-capi_c0803dc311e54d6c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: microui: mu_mouse_over](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L265)

- [`ui\nk_input_char`](../../docs/core_catalog/bindings/ui.lm2#L3389)

  Копирует один символ ASCII во внутренний текстовый buffer.

  **Форма вызова [`nk_input_char`](../../docs/core_catalog/bindings/ui.lm2#L3389):**

  ```lm2
  ui\nuklear\nk_input_char(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18405)

  Источник: [nuklear.h:908](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L908) · [nuklear.h:924](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L924)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_97c6f2dfbb6c9b56).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_char](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L924)

- [`ui\nk_input_key`](../../docs/core_catalog/bindings/ui.lm2#L5225)

  Отражает состояние определенного ключа в Nuklear

  **Форма вызова [`nk_input_key`](../../docs/core_catalog/bindings/ui.lm2#L5225):**

  ```lm2
  ui\nuklear\nk_input_key(input_arg1 input_arg2 input_down)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18337)

  Источник: [nuklear.h:862](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L862) · [nuklear.h:874](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L874)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9aa49e8dcd45ec22).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_key](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L874)

- [`ui\nk_input_motion`](../../docs/core_catalog/bindings/ui.lm2#L5951)

  Отражает текущую позицию мыши в Nuklear

  **Форма вызова [`nk_input_motion`](../../docs/core_catalog/bindings/ui.lm2#L5951):**

  ```lm2
  ui\nuklear\nk_input_motion(input_arg1 input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18325)

  Источник: [nuklear.h:848](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L848) · [nuklear.h:860](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L860)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4c23222a9cbe76be).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_motion](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L860)

- [`ui\nk_input_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L2510)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_input_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L2510):**

  ```lm2
  ui\nuklear\nk_input_mouse_clicked(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18640)

  Источник: [nuklear.h:4974](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4974) · [node_editor.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_c75069b08a92e28c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_mouse_clicked](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4974)

- [`ui\nk_input_unicode`](../../docs/core_catalog/bindings/ui.lm2#L6205)

  Преобразует руну Юникода в UTF-8  и копирует результат во внутренний текстовый buffer.

  **Форма вызова [`nk_input_unicode`](../../docs/core_catalog/bindings/ui.lm2#L6205):**

  ```lm2
  ui\nuklear\nk_input_unicode(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18414)

  Источник: [nuklear.h:941](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L941) · [nuklear.h:955](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L955)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_588a399f23546598).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_unicode](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L955)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`i`) | Сохранённое состояние ввода Nuklear, которое читают проверки. |
| `arg2` (`id`), `arg2` (`key`) | Id выбирает кнопку мыши, key — клавишу. Pressed/released проверяет переход состояния, down — текущее нажатие. |

- [`ui\nk_input_has_mouse_click`](../../docs/core_catalog/bindings/ui.lm2#L2450)

  **Форма вызова [`nk_input_has_mouse_click`](../../docs/core_catalog/bindings/ui.lm2#L2450):**

  ```lm2
  ui\nuklear\nk_input_has_mouse_click(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18423)

  Источник: [nuklear.h:4960](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4960) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_f583d75d667aab78).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_has_mouse_click](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4960)

- [`ui\nk_input_is_key_down`](../../docs/core_catalog/bindings/ui.lm2#L2556)

  **Форма вызова [`nk_input_is_key_down`](../../docs/core_catalog/bindings/ui.lm2#L2556):**

  ```lm2
  ui\nuklear\nk_input_is_key_down(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18695)

  Источник: [nuklear.h:4980](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4980) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_4e8dd2f6a89c5a4a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_is_key_down](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4980)

- [`ui\nk_input_is_key_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2563)

  **Форма вызова [`nk_input_is_key_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2563):**

  ```lm2
  ui\nuklear\nk_input_is_key_pressed(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18675)

  Источник: [nuklear.h:4978](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4978) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9e704cbe91da003f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_is_key_pressed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4978)

- [`ui\nk_input_is_key_released`](../../docs/core_catalog/bindings/ui.lm2#L2570)

  **Форма вызова [`nk_input_is_key_released`](../../docs/core_catalog/bindings/ui.lm2#L2570):**

  ```lm2
  ui\nuklear\nk_input_is_key_released(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18685)

  Источник: [nuklear.h:4979](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4979) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_9d2de3c33ee982fd).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_is_key_released](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4979)

- [`ui\nk_input_is_mouse_down`](../../docs/core_catalog/bindings/ui.lm2#L2457)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_input_is_mouse_down`](../../docs/core_catalog/bindings/ui.lm2#L2457):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_down(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18647)

  Источник: [nuklear.h:4975](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4975) · [node_editor.c:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_74362c17943e7200).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_is_mouse_down](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4975)

- [`ui\nk_input_is_mouse_moved`](../../docs/core_catalog/bindings/ui.lm2#L8652)

  **Форма вызова [`nk_input_is_mouse_moved`](../../docs/core_catalog/bindings/ui.lm2#L8652):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_moved(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18669)

  Источник: [nuklear.h:4973](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4973) · [nuklear.h:4955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4955)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_528c2ca2d5124a46).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_is_mouse_moved](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4973)

- [`ui\nk_input_is_mouse_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2464)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_input_is_mouse_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2464):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_pressed(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18653)

  Источник: [nuklear.h:4976](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4976) · [overview.c:1498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1498)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_68c2fd4c63cab2fa).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_is_mouse_pressed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4976)

- [`ui\nk_input_is_mouse_released`](../../docs/core_catalog/bindings/ui.lm2#L2471)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT OR Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Основное приложение предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Форма вызова [`nk_input_is_mouse_released`](../../docs/core_catalog/bindings/ui.lm2#L2471):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_released(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [nuklear.h:18663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=ru#line-18663)

  Источник: [nuklear.h:4977](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4977) · [node_editor.c:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#method-capi_6c29172f4ff28a2b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Immediate mode (computer graphics) (англ.)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: nuklear: nk_input_is_mouse_released](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4977)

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

- [`ui\ShowFileDialogWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L10818)

  Создайте и запустите диалог файла с указанными свойствами.

  **Форма вызова [`SDL_ShowFileDialogWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L10818):**

  ```lm2
  ui\sdl\ShowFileDialogWithProperties(input_type input_callback input_userdata input_props)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_dialog.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fdialog%2FSDL_dialog.c&lang=ru#line-26)

  Источник: [SDL_dialog.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L279) · [SDL_dialog.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L326)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8badd6c6b18d578).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowFileDialogWithProperties](https://wiki.libsdl.org/SDL3/SDL_ShowFileDialogWithProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L11006)

  Создайте модальное окно сообщения.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ShowMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L11006):**

  ```lm2
  ui\sdl\ShowMessageBox(input_messageboxdata input_buttonid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_video.c:5975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-5975)

  Источник: [SDL_messagebox.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_messagebox.h#L141) · [SDL_messagebox.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_messagebox.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02c36f684424171f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowMessageBox](https://wiki.libsdl.org/SDL3/SDL_ShowMessageBox) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowOpenFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10801)

  Отображает диалоговое окно, позволяющее пользователю выбрать файл в своей файловой системе.

  **Форма вызова [`SDL_ShowOpenFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10801):**

  ```lm2
  ui\sdl\ShowOpenFileDialog(input_callback input_userdata input_window input_filters input_nfilters input_default_location input_allow_many)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_dialog.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fdialog%2FSDL_dialog.c&lang=ru#line-67)

  Источник: [SDL_dialog.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L115) · [SDL_dialog.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2287105fb45b2c39).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowOpenFileDialog](https://wiki.libsdl.org/SDL3/SDL_ShowOpenFileDialog) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowOpenFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L10747)

  Отображает диалоговое окно, позволяющее пользователю выбрать папку в своей файловой системе.

  **Форма вызова [`SDL_ShowOpenFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L10747):**

  ```lm2
  ui\sdl\ShowOpenFolderDialog(input_callback input_userdata input_window input_default_location input_allow_many)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_dialog.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fdialog%2FSDL_dialog.c&lang=ru#line-112)

  Источник: [SDL_dialog.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L217) · [SDL_dialog.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d1bdfdf185259ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowOpenFolderDialog](https://wiki.libsdl.org/SDL3/SDL_ShowOpenFolderDialog) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowSaveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10772)

  Отображает диалоговое окно, позволяющее пользователю выбрать новый или существующий файл в своей файловой системе.

  **Форма вызова [`SDL_ShowSaveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L10772):**

  ```lm2
  ui\sdl\ShowSaveFileDialog(input_callback input_userdata input_window input_filters input_nfilters input_default_location)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_dialog.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fdialog%2FSDL_dialog.c&lang=ru#line-90)

  Источник: [SDL_dialog.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L168) · [SDL_dialog.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d899c41dee1cde08).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowSaveFileDialog](https://wiki.libsdl.org/SDL3/SDL_ShowSaveFileDialog) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\ShowSimpleMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L10836)

  Отображение простого модального окна сообщения.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ShowSimpleMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L10836):**

  ```lm2
  ui\sdl\ShowSimpleMessageBox(input_flags input_title input_message input_window)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_video.c:6101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6101)

  Источник: [SDL_messagebox.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_messagebox.h#L179) · [SDL_messagebox.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_messagebox.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_faab0f52fdcc3ee2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ShowSimpleMessageBox](https://wiki.libsdl.org/SDL3/SDL_ShowSimpleMessageBox) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\tinyfd_beep`](../../docs/core_catalog/bindings/ui.lm2#L14210)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Win32.

  **Форма вызова [`tinyfd_beep`](../../docs/core_catalog/bindings/ui.lm2#L14210):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_beep()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-738) · [tinyfiledialogs.c:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-4713)

  Источник: [tinyfiledialogs.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L120) · [tinyfiledialogs.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_b0dfe54c34813926).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_colorChooser`](../../docs/core_catalog/bindings/ui.lm2#L14044)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Windows либо внешние программы диалогов POSIX с резервным выводом в консоль.

  **Форма вызова [`tinyfd_colorChooser`](../../docs/core_catalog/bindings/ui.lm2#L14044):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_colorChooser(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3572) · [tinyfiledialogs.c:8063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-8063)

  Источник: [tinyfiledialogs.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L175) · [tinyfiledialogs.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_e09d422fd0a1f36f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_colorChooserW`](../../docs/core_catalog/bindings/ui.lm2#L14128)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Win32.

  **Форма вызова [`tinyfd_colorChooserW`](../../docs/core_catalog/bindings/ui.lm2#L14128):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_colorChooserW(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tinyfiledialogs.c:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-2234)

  Источник: [tinyfiledialogs.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L239) · [tinyfiledialogs.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_21a08e64e3f97f8b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_inputBox`](../../docs/core_catalog/bindings/ui.lm2#L13909)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Windows либо внешние программы диалогов POSIX с резервным выводом в консоль.

  **Форма вызова [`tinyfd_inputBox`](../../docs/core_catalog/bindings/ui.lm2#L13909):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_inputBox(input_aTitle input_aMessage input_aDefaultInput)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3249) · [tinyfiledialogs.c:6074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-6074)

  Источник: [tinyfiledialogs.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L146) · [tinyfiledialogs.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_bcc1bd1be52c7ed5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_inputBoxW`](../../docs/core_catalog/bindings/ui.lm2#L13973)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Win32.

  **Форма вызова [`tinyfd_inputBoxW`](../../docs/core_catalog/bindings/ui.lm2#L13973):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_inputBoxW(input_aTitle input_aMessage input_aDefaultInput)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tinyfiledialogs.c:1734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1734)

  Источник: [tinyfiledialogs.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L207) · [tinyfiledialogs.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_4353dd9aa618a7a4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_mbcsTo16`](../../docs/core_catalog/bindings/ui.lm2#L13880)

  **Форма вызова [`tinyfd_mbcsTo16`](../../docs/core_catalog/bindings/ui.lm2#L13880):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_mbcsTo16(input_aMbcsString)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tinyfiledialogs.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-644)

  Источник: [tinyfiledialogs.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L81) · [tinyfiledialogs.c:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L644)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_20fbeff760ac15fe).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_mbcsTo8`](../../docs/core_catalog/bindings/ui.lm2#L13871)

  **Форма вызова [`tinyfd_mbcsTo8`](../../docs/core_catalog/bindings/ui.lm2#L13871):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_mbcsTo8(input_aMbcsString)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tinyfiledialogs.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-730)

  Источник: [tinyfiledialogs.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L82) · [tinyfiledialogs.c:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L730)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_2c675eb71d39ace1).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_messageBox`](../../docs/core_catalog/bindings/ui.lm2#L14023)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Windows либо внешние программы диалогов POSIX с резервным выводом в консоль.

  **Форма вызова [`tinyfd_messageBox`](../../docs/core_catalog/bindings/ui.lm2#L14023):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_messageBox(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3108) · [tinyfiledialogs.c:4784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-4784)

  Источник: [tinyfiledialogs.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L138) · [tinyfiledialogs.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_02ea26d88014973f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_messageBoxW`](../../docs/core_catalog/bindings/ui.lm2#L14149)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Win32.

  **Форма вызова [`tinyfd_messageBoxW`](../../docs/core_catalog/bindings/ui.lm2#L14149):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_messageBoxW(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tinyfiledialogs.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1069)

  Источник: [tinyfiledialogs.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L198) · [tinyfiledialogs.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_f5ec86f33f5034dc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_notifyPopup`](../../docs/core_catalog/bindings/ui.lm2#L13924)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Windows либо внешние программы диалогов POSIX с резервным выводом в консоль.

  **Форма вызова [`tinyfd_notifyPopup`](../../docs/core_catalog/bindings/ui.lm2#L13924):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_notifyPopup(input_aTitle input_aMessage input_aIconType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3229) · [tinyfiledialogs.c:5819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-5819)

  Источник: [tinyfiledialogs.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L134) · [hello.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_e012504a5eed87b3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_notifyPopupW`](../../docs/core_catalog/bindings/ui.lm2#L13988)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Win32.

  **Форма вызова [`tinyfd_notifyPopupW`](../../docs/core_catalog/bindings/ui.lm2#L13988):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_notifyPopupW(input_aTitle input_aMessage input_aIconType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tinyfiledialogs.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1545)

  Источник: [tinyfiledialogs.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L192) · [tinyfiledialogs.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_d760b37f9c1e3d0a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_openFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L14093)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Windows либо внешние программы диалогов POSIX с резервным выводом в консоль.

  **Форма вызова [`tinyfd_openFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L14093):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_openFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3457) · [tinyfiledialogs.c:7146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-7146)

  Источник: [tinyfiledialogs.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L160) · [tinyfiledialogs.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_41c6386fe1198ce8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_openFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L14175)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Win32.

  **Форма вызова [`tinyfd_openFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L14175):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_openFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tinyfiledialogs.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1986)

  Источник: [tinyfiledialogs.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L222) · [tinyfiledialogs.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_333133fe17df35b0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_saveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L14067)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Windows либо внешние программы диалогов POSIX с резервным выводом в консоль.

  **Форма вызова [`tinyfd_saveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L14067):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_saveFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3387) · [tinyfiledialogs.c:6672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-6672)

  Источник: [tinyfiledialogs.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L152) · [tinyfiledialogs.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_e20e409a0e200ba2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_saveFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L14198)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Win32.

  **Форма вызова [`tinyfd_saveFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L14198):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_saveFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tinyfiledialogs.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1884)

  Источник: [tinyfiledialogs.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L213) · [tinyfiledialogs.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_29af67c2bc7f1e25).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_selectFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L13893)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Windows либо внешние программы диалогов POSIX с резервным выводом в консоль.

  **Форма вызова [`tinyfd_selectFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L13893):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_selectFolderDialog(input_aTitle input_aDefaultPath)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [tinyfiledialogs.c:3522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3522) · [tinyfiledialogs.c:7736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-7736)

  Источник: [tinyfiledialogs.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L170) · [tinyfiledialogs.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_b64f9f1d81d3e561).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_selectFolderDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13957)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Win32.

  **Форма вызова [`tinyfd_selectFolderDialogW`](../../docs/core_catalog/bindings/ui.lm2#L13957):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_selectFolderDialogW(input_aTitle input_aDefaultPath)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tinyfiledialogs.c:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-2183)

  Источник: [tinyfiledialogs.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L233) · [tinyfiledialogs.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_36a58701e7a7ff56).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_utf16to8`](../../docs/core_catalog/bindings/ui.lm2#L13997)

  **Форма вызова [`tinyfd_utf16to8`](../../docs/core_catalog/bindings/ui.lm2#L13997):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf16to8(input_aUtf16string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tinyfiledialogs.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-712)

  Источник: [tinyfiledialogs.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L84) · [tinyfiledialogs.c:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L712)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_9747372ede1a9e45).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_utf16toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L14002)

  **Форма вызова [`tinyfd_utf16toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L14002):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf16toMbcs(input_aUtf16string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tinyfiledialogs.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-686)

  Источник: [tinyfiledialogs.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L80) · [tinyfiledialogs.c:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L686)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_fc4e34a691923208).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_utf8to16`](../../docs/core_catalog/bindings/ui.lm2#L13943)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Windows либо внешние программы диалогов POSIX с резервным выводом в консоль.

  **Форма вызова [`tinyfd_utf8to16`](../../docs/core_catalog/bindings/ui.lm2#L13943):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf8to16(input_aUtf8string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tinyfiledialogs.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-662)

  Источник: [tinyfiledialogs.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L83) · [hello.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_a20e1a759424b96a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_utf8toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L13934)

  Вот несколько function, которые помогут вам конвертировать UTF-16 UTF-8 MBSC

  **Форма вызова [`tinyfd_utf8toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L13934):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_utf8toMbcs(input_aUtf8string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tinyfiledialogs.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-704)

  Источник: [tinyfiledialogs.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L78) · [tinyfiledialogs.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_a2874539e7fd246d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

ACharVariableName или aIntVariableName — имя глобального строкового или целочисленного параметра tinyfiledialogs, значение которого запрашивается.

- [`ui\tinyfd_getGlobalChar`](../../docs/core_catalog/bindings/ui.lm2#L13851)

  ********** Функции 3 для C# (вам это не нужно в C или C++):

  **Форма вызова [`tinyfd_getGlobalChar`](../../docs/core_catalog/bindings/ui.lm2#L13851):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_getGlobalChar(input_aCharVariableName)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tinyfiledialogs.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-488)

  Источник: [tinyfiledialogs.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L90) · [tinyfiledialogs.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_2f500e747cc363d4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

- [`ui\tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L13862)

  возвращает -1 при ошибке

  **Форма вызова [`tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L13862):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_getGlobalInt(input_aIntVariableName)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tinyfiledialogs.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-498)

  Источник: [tinyfiledialogs.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L92) · [tinyfiledialogs.c:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#method-capi_5ac89950768b6cae).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

<a id="example-capi_5ac89950768b6cae"></a>
#### Шаблон вызова: `ui\tinyfd_getGlobalInt`

Отклонение неизвестного ключа целочисленной настройки.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        const_char_ptr: aIntVariableName
        return: int
        run:
            return: ui\tinyfd_getGlobalInt(aIntVariableName)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `aIntVariableName` | NUL-terminated string "lmx_unknown_option"; it is not one of the recognized global names. |

Проверка ожидает нативный результат: `-1`.

[Пример LMX](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

AIntVariableName — имя глобального целочисленного параметра tinyfiledialogs; aValue — новое значение.

- [`ui\tinyfd_setGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L14107)

  возвращает -1 при ошибке

  **Форма вызова [`tinyfd_setGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L14107):**

  ```lm2
  ui\tinyfiledialogs\tinyfd_setGlobalInt(input_aIntVariableName input_aValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tinyfiledialogs.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-513)

  Источник: [tinyfiledialogs.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L93) · [tinyfiledialogs.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L513)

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

- [`ui\ClearClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L11038)

  Очистите данные буфера обмена.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ClearClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L11038):**

  ```lm2
  ui\sdl\ClearClipboardData()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_clipboard.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-166)

  Источник: [SDL_clipboard.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L257) · [SDL_clipboard.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9fea59071df487bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Буфер обмена](https://ru.wikipedia.org/wiki/%D0%91%D1%83%D1%84%D0%B5%D1%80_%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ClearClipboardData](https://wiki.libsdl.org/SDL3/SDL_ClearClipboardData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10851)

  Получите данные из буфера обмена для данного type mime.

  **Результат:** извлеченный buffer данных или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10851):**

  ```lm2
  ui\sdl\GetClipboardData(input_mime_type input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_clipboard.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-196)

  Источник: [SDL_clipboard.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L271) · [SDL_clipboard.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d4626bc4f00b44b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Буфер обмена](https://ru.wikipedia.org/wiki/%D0%91%D1%83%D1%84%D0%B5%D1%80_%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetClipboardData](https://wiki.libsdl.org/SDL3/SDL_GetClipboardData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetClipboardMimeTypes`](../../docs/core_catalog/bindings/ui.lm2#L11244)

  Получите список type mime, доступных в буфере обмена.

  **Результат:** array string с нулевым завершением type mime или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetClipboardMimeTypes`](../../docs/core_catalog/bindings/ui.lm2#L11244):**

  ```lm2
  ui\sdl\GetClipboardMimeTypes(input_num_mime_types)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_clipboard.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-303)

  Источник: [SDL_clipboard.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L308) · [SDL_clipboard.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0661b3006e44e296).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Буфер обмена](https://ru.wikipedia.org/wiki/%D0%91%D1%83%D1%84%D0%B5%D1%80_%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetClipboardMimeTypes](https://wiki.libsdl.org/SDL3/SDL_GetClipboardMimeTypes) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L11063)

  Получите текст UTF-8  из буфера обмена.

  **Результат:** текст буфера обмена в случае успеха или пустая string в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L11063):**

  ```lm2
  ui\sdl\GetClipboardText()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_clipboard.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-372)

  Источник: [SDL_clipboard.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L106) · [SDL_clipboard.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a9544d9e73ce07f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Буфер обмена](https://ru.wikipedia.org/wiki/%D0%91%D1%83%D1%84%D0%B5%D1%80_%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetClipboardText](https://wiki.libsdl.org/SDL3/SDL_GetClipboardText) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L11071)

  Получите UTF-8 text из основного выбора.

  **Результат:** основной текст выбора в случае успеха или пустая string в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L11071):**

  ```lm2
  ui\sdl\GetPrimarySelectionText()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_clipboard.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-449)

  Источник: [SDL_clipboard.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L155) · [SDL_clipboard.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ab9496296345ea8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPrimarySelectionText](https://wiki.libsdl.org/SDL3/SDL_GetPrimarySelectionText) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\HasClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10663)

  Запросить, есть ли в буфере обмена данные для указанного type mime.

  **Результат:** true, если в буфере обмена существуют данные для указанного type mime, и false, если нет.

  **Форма вызова [`SDL_HasClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10663):**

  ```lm2
  ui\sdl\HasClipboardData(input_mime_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_clipboard.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-247)

  Источник: [SDL_clipboard.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L292) · [SDL_clipboard.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e638e5dbaeef4456).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Буфер обмена](https://ru.wikipedia.org/wiki/%D0%91%D1%83%D1%84%D0%B5%D1%80_%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasClipboardData](https://wiki.libsdl.org/SDL3/SDL_HasClipboardData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\HasClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L11045)

  Запросить, существует ли буфер обмена и содержит ли он непустую текстовую string.

  **Результат:** true, если в буфере обмена есть текст, или false, если его нет.

  **Форма вызова [`SDL_HasClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L11045):**

  ```lm2
  ui\sdl\HasClipboardText()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_clipboard.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-400)

  Источник: [SDL_clipboard.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L125) · [SDL_clipboard.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8c0e017ed255deb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Буфер обмена](https://ru.wikipedia.org/wiki/%D0%91%D1%83%D1%84%D0%B5%D1%80_%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasClipboardText](https://wiki.libsdl.org/SDL3/SDL_HasClipboardText) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\HasPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L11052)

  Запросить, существует ли основной выбор и содержит ли он непустую текстовую string.

  **Результат:** true, если основной выбор содержит текст, или false, если его нет.

  **Форма вызова [`SDL_HasPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L11052):**

  ```lm2
  ui\sdl\HasPrimarySelectionText()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_clipboard.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-469)

  Источник: [SDL_clipboard.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L174) · [SDL_clipboard.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5b3ee6e4002f4dbd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasPrimarySelectionText](https://wiki.libsdl.org/SDL3/SDL_HasPrimarySelectionText) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10725)

  Предоставьте данные буфера обмена OS.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L10725):**

  ```lm2
  ui\sdl\SetClipboardData(input_callback input_cleanup input_userdata input_mime_types input_num_mime_types)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_clipboard.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-96)

  Источник: [SDL_clipboard.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L224) · [SDL_clipboard.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9ada8f6ba9992000).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Буфер обмена](https://ru.wikipedia.org/wiki/%D0%91%D1%83%D1%84%D0%B5%D1%80_%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetClipboardData](https://wiki.libsdl.org/SDL3/SDL_SetClipboardData) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10674)

  Поместите UTF-8 text в буфер обмена.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L10674):**

  ```lm2
  ui\sdl\SetClipboardText(input_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_clipboard.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-354)

  Источник: [SDL_clipboard.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L90) · [SDL_clipboard.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_970dffee0f3123f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Буфер обмена](https://ru.wikipedia.org/wiki/%D0%91%D1%83%D1%84%D0%B5%D1%80_%D0%BE%D0%B1%D0%BC%D0%B5%D0%BD%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetClipboardText](https://wiki.libsdl.org/SDL3/SDL_SetClipboardText) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10681)

  Поместите UTF-8 text в основной выбор.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L10681):**

  ```lm2
  ui\sdl\SetPrimarySelectionText(input_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_clipboard.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_clipboard.c&lang=ru#line-421)

  Источник: [SDL_clipboard.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_clipboard.c#L419) · [SDL_clipboard.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L139)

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

- [`ui\ClickTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11189)

  Имитировать щелчок по входу в лоток.

  **Форма вызова [`SDL_ClickTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11189):**

  ```lm2
  ui\sdl\ClickTrayEntry(input_entry)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-117) · [unix/SDL_tray.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-690) · [windows/SDL_tray.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-677)

  Источник: [SDL_tray.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L443) · [SDL_tray.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_230a5b09d3b76da9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ClickTrayEntry](https://wiki.libsdl.org/SDL3/SDL_ClickTrayEntry) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\InsertTrayEntryAt`](../../docs/core_catalog/bindings/ui.lm2#L10952)

  Вставьте запись лотка в заданное положение.

  **Результат:** вновь созданная запись или NULL, если pos выходит за пределы.

  **Форма вызова [`SDL_InsertTrayEntryAt`](../../docs/core_catalog/bindings/ui.lm2#L10952):**

  ```lm2
  ui\sdl\InsertTrayEntryAt(input_menu input_pos input_label input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-79) · [unix/SDL_tray.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-502) · [windows/SDL_tray.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-478)

  Источник: [SDL_tray.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L284) · [SDL_tray.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_308f7972024f983d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_InsertTrayEntryAt](https://wiki.libsdl.org/SDL3/SDL_InsertTrayEntryAt) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\RemoveTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11195)

  Удаляет запись в лотке.

  **Форма вызова [`SDL_RemoveTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11195):**

  ```lm2
  ui\sdl\RemoveTrayEntry(input_entry)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-75) · [unix/SDL_tray.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-462) · [windows/SDL_tray.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-438)

  Источник: [SDL_tray.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L269) · [SDL_tray.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa29e6af81bb8d3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RemoveTrayEntry](https://wiki.libsdl.org/SDL3/SDL_RemoveTrayEntry) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\UpdateTrays`](../../docs/core_catalog/bindings/ui.lm2#L11097)

  Обновите лотки.

  **Форма вызова [`SDL_UpdateTrays`](../../docs/core_catalog/bindings/ui.lm2#L11097):**

  ```lm2
  ui\sdl\UpdateTrays()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-28) · [unix/SDL_tray.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-235) · [windows/SDL_tray.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-221)

  Источник: [SDL_tray.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L526) · [SDL_tray.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L536)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c1910ac07e6f653).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UpdateTrays](https://wiki.libsdl.org/SDL3/SDL_UpdateTrays) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `icon`, `tooltip` | Изображение и подсказка нового значка в системном tray. |
| `tray`, `entry` | Tray владеет корневым menu, entry — создаваемым submenu. |

- [`ui\CreateTray`](../../docs/core_catalog/bindings/ui.lm2#L10884)

  Создайте значок для размещения на панели задач операционной системы или аналогичный.

  **Результат:** Недавно созданный значок на панели задач.

  **Форма вызова [`SDL_CreateTray`](../../docs/core_catalog/bindings/ui.lm2#L10884):**

  ```lm2
  ui\sdl\CreateTray(input_icon input_tooltip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-32) · [unix/SDL_tray.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-242) · [windows/SDL_tray.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-270)

  Источник: [SDL_tray.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L99) · [SDL_tray.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a15d25fef74406e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateTray](https://wiki.libsdl.org/SDL3/SDL_CreateTray) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\CreateTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L11109)

  Создайте меню для системного трея.

  **Результат:** вновь созданное меню.

  **Форма вызова [`SDL_CreateTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L11109):**

  ```lm2
  ui\sdl\CreateTrayMenu(input_tray)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-46) · [unix/SDL_tray.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-359) · [windows/SDL_tray.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-370)

  Источник: [SDL_tray.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L153) · [SDL_tray.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edf31518af32e891).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateTrayMenu](https://wiki.libsdl.org/SDL3/SDL_CreateTrayMenu) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\CreateTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11166)

  Создайте подменю для записи на панели задач.

  **Результат:** вновь созданное меню.

  **Форма вызова [`SDL_CreateTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11166):**

  ```lm2
  ui\sdl\CreateTraySubmenu(input_entry)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-58) · [unix/SDL_tray.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-398) · [windows/SDL_tray.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-400)

  Источник: [SDL_tray.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L177) · [SDL_tray.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8a61631a186ff30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateTraySubmenu](https://wiki.libsdl.org/SDL3/SDL_CreateTraySubmenu) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Tray — значок системного tray; DestroyTray освобождает его вместе с принадлежащими ему menu и пунктами.

- [`ui\DestroyTray`](../../docs/core_catalog/bindings/ui.lm2#L11125)

  Уничтожает object лотка.

  **Форма вызова [`SDL_DestroyTray`](../../docs/core_catalog/bindings/ui.lm2#L11125):**

  ```lm2
  ui\sdl\DestroyTray(input_tray)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-139) · [unix/SDL_tray.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-730) · [windows/SDL_tray.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-722)

  Источник: [SDL_tray.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L455) · [SDL_tray.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3799887095b125bf).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DestroyTray](https://wiki.libsdl.org/SDL3/SDL_DestroyTray) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `menu`, `entry`, `tray` | Объект, чьи подпись, состояние, родитель или вложенное menu запрашиваются. |
| `count` | Выходное число пунктов в массиве, возвращаемом GetTrayEntries. |

- [`ui\GetTrayEntries`](../../docs/core_catalog/bindings/ui.lm2#L10967)

  Возвращает список записей в меню по порядку.

  **Результат:** список записей в данном меню, завершающийся NULL. pointer становится недействительным при вызове любой function, которая вставляет или удаляет записи в меню.

  **Форма вызова [`SDL_GetTrayEntries`](../../docs/core_catalog/bindings/ui.lm2#L10967):**

  ```lm2
  ui\sdl\GetTrayEntries(input_menu input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-69) · [unix/SDL_tray.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-449) · [windows/SDL_tray.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-425)

  Источник: [SDL_tray.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L249) · [SDL_tray.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52d5000c1990d9ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTrayEntries](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntries) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L11148)

  Проверяет, проверена ли запись.

  **Результат:** true, если запись проверена; ложь в противном случае.

  **Форма вызова [`SDL_GetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L11148):**

  ```lm2
  ui\sdl\GetTrayEntryChecked(input_entry)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-99) · [unix/SDL_tray.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-633) · [windows/SDL_tray.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-628)

  Источник: [SDL_tray.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L372) · [SDL_tray.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a2d477ff57362d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTrayEntryChecked](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntryChecked) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L11155)

  Проверяет, включена ли запись.

  **Результат:** true, если запись включена; ложь в противном случае.

  **Форма вызова [`SDL_GetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L11155):**

  ```lm2
  ui\sdl\GetTrayEntryEnabled(input_entry)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-108) · [unix/SDL_tray.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-663) · [windows/SDL_tray.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-652)

  Источник: [SDL_tray.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L408) · [SDL_tray.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40961cf49c36b7c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTrayEntryEnabled](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntryEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L11137)

  Получает метку записи.

  **Результат:** метка записи в UTF-8 encoding.

  **Форма вызова [`SDL_GetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L11137):**

  ```lm2
  ui\sdl\GetTrayEntryLabel(input_entry)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-89) · [unix/SDL_tray.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-600) · [windows/SDL_tray.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-609)

  Источник: [SDL_tray.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L334) · [SDL_tray.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1dca80692455025f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTrayEntryLabel](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntryLabel) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayEntryParent`](../../docs/core_catalog/bindings/ui.lm2#L11173)

  Получает меню, содержащее определенную запись в трее.

  **Результат:** родительское меню.

  **Форма вызова [`SDL_GetTrayEntryParent`](../../docs/core_catalog/bindings/ui.lm2#L11173):**

  ```lm2
  ui\sdl\GetTrayEntryParent(input_entry)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-121) · [unix/SDL_tray.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-705) · [windows/SDL_tray.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-692)

  Источник: [SDL_tray.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L471) · [SDL_tray.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17ab70f30e0d21c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTrayEntryParent](https://wiki.libsdl.org/SDL3/SDL_GetTrayEntryParent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L11116)

  Получает ранее созданное меню панели задач.

  **Результат:** вновь созданное меню.

  **Форма вызова [`SDL_GetTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L11116):**

  ```lm2
  ui\sdl\GetTrayMenu(input_tray)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-52) · [unix/SDL_tray.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-388) · [windows/SDL_tray.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-390)

  Источник: [SDL_tray.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L201) · [SDL_tray.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eb0e8ad859b8d7cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTrayMenu](https://wiki.libsdl.org/SDL3/SDL_GetTrayMenu) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayMenuParentEntry`](../../docs/core_catalog/bindings/ui.lm2#L11218)

  Получает запись, для которой меню является подменю, если текущее меню является подменю.

  **Результат:** родительская запись или NULL, если это меню не является подменю.

  **Форма вызова [`SDL_GetTrayMenuParentEntry`](../../docs/core_catalog/bindings/ui.lm2#L11218):**

  ```lm2
  ui\sdl\GetTrayMenuParentEntry(input_menu)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-127) · [unix/SDL_tray.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-715) · [windows/SDL_tray.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-702)

  Источник: [SDL_tray.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L486) · [SDL_tray.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ec22f6f28c236c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTrayMenuParentEntry](https://wiki.libsdl.org/SDL3/SDL_GetTrayMenuParentEntry) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTrayMenuParentTray`](../../docs/core_catalog/bindings/ui.lm2#L11207)

  Получает область, для которой это меню является меню первого уровня, если текущее меню не является подменю.

  **Результат:** родительский лоток или NULL, если это меню является подменю.

  **Форма вызова [`SDL_GetTrayMenuParentTray`](../../docs/core_catalog/bindings/ui.lm2#L11207):**

  ```lm2
  ui\sdl\GetTrayMenuParentTray(input_menu)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-133) · [unix/SDL_tray.c:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-720) · [windows/SDL_tray.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-712)

  Источник: [SDL_tray.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L506) · [SDL_tray.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L524)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b669bef41cb8cf07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTrayMenuParentTray](https://wiki.libsdl.org/SDL3/SDL_GetTrayMenuParentTray) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\GetTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11180)

  Получает ранее созданное подменю записи лотка.

  **Результат:** вновь созданное меню.

  **Форма вызова [`SDL_GetTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11180):**

  ```lm2
  ui\sdl\GetTraySubmenu(input_entry)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-64) · [unix/SDL_tray.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-439) · [windows/SDL_tray.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-415)

  Источник: [SDL_tray.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L225) · [SDL_tray.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7490c721bb8c01b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTraySubmenu](https://wiki.libsdl.org/SDL3/SDL_GetTraySubmenu) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `entry`, `checked`, `enabled`, `label` | Entry — пункт tray menu; setters задают отметку checked, доступность enabled или подпись label. |
| `callback`, `userdata` | Обработчик выбора пункта и данные для его вызова. |
| `tray`, `icon`, `tooltip` | Tray — изменяемый значок; icon заменяет изображение, tooltip — текст подсказки. |

- [`ui\SetTrayEntryCallback`](../../docs/core_catalog/bindings/ui.lm2#L10898)

  Устанавливает callback, который будет вызываться при выборе записи.

  **Форма вызова [`SDL_SetTrayEntryCallback`](../../docs/core_catalog/bindings/ui.lm2#L10898):**

  ```lm2
  ui\sdl\SetTrayEntryCallback(input_entry input_callback input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-113) · [unix/SDL_tray.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-680) · [windows/SDL_tray.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-667)

  Источник: [SDL_tray.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L425) · [SDL_tray.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L441)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d14e02d37a6d4bb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTrayEntryCallback](https://wiki.libsdl.org/SDL3/SDL_SetTrayEntryCallback) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L10922)

  Устанавливает, проверяется ли запись.

  **Форма вызова [`SDL_SetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L10922):**

  ```lm2
  ui\sdl\SetTrayEntryChecked(input_entry input_checked)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-95) · [unix/SDL_tray.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-618) · [windows/SDL_tray.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-619)

  Источник: [SDL_tray.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L353) · [SDL_tray.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_389d3166311dabee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTrayEntryChecked](https://wiki.libsdl.org/SDL3/SDL_SetTrayEntryChecked) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L10933)

  Устанавливает, включена ли запись.

  **Форма вызова [`SDL_SetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L10933):**

  ```lm2
  ui\sdl\SetTrayEntryEnabled(input_entry input_enabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-104) · [unix/SDL_tray.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-650) · [windows/SDL_tray.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-643)

  Источник: [SDL_tray.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L391) · [SDL_tray.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f4937470efccb31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTrayEntryEnabled](https://wiki.libsdl.org/SDL3/SDL_SetTrayEntryEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L10910)

  Устанавливает метку записи.

  **Форма вызова [`SDL_SetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L10910):**

  ```lm2
  ui\sdl\SetTrayEntryLabel(input_entry input_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-85) · [unix/SDL_tray.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-587) · [windows/SDL_tray.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-581)

  Источник: [SDL_tray.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L312) · [SDL_tray.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee54994fe95c8c01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTrayEntryLabel](https://wiki.libsdl.org/SDL3/SDL_SetTrayEntryLabel) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayIcon`](../../docs/core_catalog/bindings/ui.lm2#L10991)

  Обновляет значок значка на панели задач.

  **Форма вызова [`SDL_SetTrayIcon`](../../docs/core_catalog/bindings/ui.lm2#L10991):**

  ```lm2
  ui\sdl\SetTrayIcon(input_tray input_icon)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-38) · [unix/SDL_tray.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-330) · [windows/SDL_tray.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-327)

  Источник: [SDL_tray.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L123) · [SDL_tray.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_18d42047e0c17b7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTrayIcon](https://wiki.libsdl.org/SDL3/SDL_SetTrayIcon) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\SetTrayTooltip`](../../docs/core_catalog/bindings/ui.lm2#L10979)

  Обновляет подсказку значка на панели задач.

  **Форма вызова [`SDL_SetTrayTooltip`](../../docs/core_catalog/bindings/ui.lm2#L10979):**

  ```lm2
  ui\sdl\SetTrayTooltip(input_tray input_tooltip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dummy/SDL_tray.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fdummy%2FSDL_tray.c&lang=ru#line-42) · [unix/SDL_tray.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Funix%2FSDL_tray.c&lang=ru#line-354) · [windows/SDL_tray.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ftray%2Fwindows%2FSDL_tray.c&lang=ru#line-353)

  Источник: [SDL_tray.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L138) · [SDL_tray.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80281af0ef82c1a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTrayTooltip](https://wiki.libsdl.org/SDL3/SDL_SetTrayTooltip) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

[Все группы операторов](../operators.ru.md)
