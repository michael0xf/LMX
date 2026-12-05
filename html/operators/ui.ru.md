# Пользовательский интерфейс

Пользовательский интерфейс — библиотеки microui, Nuklear, SDL 3 и tinyfiledialogs.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ui`.

Интерфейс собирается из окон, размещения и элементов управления. В каждом кадре передают события ввода, строят нужные элементы и получают команды рисования; диалоги и буфер обмена связывают интерфейс с окружением пользователя.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| tinyfiledialogs | [Справка](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L17018) | Системные диалоги сообщений, выбора файла, папки и цвета. |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L12) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L1293) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/ui.lm2#L12913) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`ui\GetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L19712) — Получить текущий обработчик assert.
- [`ui\GetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L19713) — Получить список сработавших проверок assert.
- [`ui\GetDefaultAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L19717)
- [`ui\GetPlatform`](../../docs/core_catalog/bindings/ui.lm2#L19718) — Получить имя платформы.
- [`ui\mu_get_id`](../../docs/core_catalog/bindings/ui.lm2#L19778)
- [`ui\mu_pool_get`](../../docs/core_catalog/bindings/ui.lm2#L19800)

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

- [`ui\OpenURL`](../../docs/core_catalog/bindings/ui.lm2#L19733) — Открыть URL или URI в браузере либо подходящем внешнем приложении.
- [`ui\ReportAssertion`](../../docs/core_catalog/bindings/ui.lm2#L19735)
- [`ui\mu_next_command`](../../docs/core_catalog/bindings/ui.lm2#L19797)
- [`ui\mu_pool_update`](../../docs/core_catalog/bindings/ui.lm2#L19802)
- [`ui\mu_pop_id`](../../docs/core_catalog/bindings/ui.lm2#L19804)
- [`ui\mu_push_command`](../../docs/core_catalog/bindings/ui.lm2#L19806)
- [`ui\mu_push_id`](../../docs/core_catalog/bindings/ui.lm2#L19807)
- [`ui\mu_vec2`](../../docs/core_catalog/bindings/ui.lm2#L19816)
- [`ui\nk__next`](../../docs/core_catalog/bindings/ui.lm2#L19824) — Получить указатель на следующую команду в списке рисования.
- [`ui\nk_buffer_clear`](../../docs/core_catalog/bindings/ui.lm2#L19827)
- [`ui\nk_buffer_info`](../../docs/core_catalog/bindings/ui.lm2#L19829)
- [`ui\nk_buffer_mark`](../../docs/core_catalog/bindings/ui.lm2#L19833)
- [`ui\nk_buffer_memory`](../../docs/core_catalog/bindings/ui.lm2#L19834)
- [`ui\nk_buffer_memory_const`](../../docs/core_catalog/bindings/ui.lm2#L19835)
- [`ui\nk_buffer_push`](../../docs/core_catalog/bindings/ui.lm2#L19836)
- [`ui\nk_buffer_total`](../../docs/core_catalog/bindings/ui.lm2#L19838)
- [`ui\nk_clear`](../../docs/core_catalog/bindings/ui.lm2#L19877) — Сбросить состояние контекста в конце кадра.
- [`ui\nk_convert`](../../docs/core_catalog/bindings/ui.lm2#L19936) — Преобразовать внутренние команды рисования в команды отрисовки вершин и заполнить буферы вершин, команд и индексов.
- [`ui\nk_handle_id`](../../docs/core_catalog/bindings/ui.lm2#L20016)
- [`ui\nk_handle_ptr`](../../docs/core_catalog/bindings/ui.lm2#L20017)
- [`ui\nk_murmur_hash`](../../docs/core_catalog/bindings/ui.lm2#L20140)
- [`ui\nk_vec2`](../../docs/core_catalog/bindings/ui.lm2#L20339)
- [`ui\nk_vec2i`](../../docs/core_catalog/bindings/ui.lm2#L20340)
- [`ui\nk_vec2iv`](../../docs/core_catalog/bindings/ui.lm2#L20341)
- [`ui\nk_vec2v`](../../docs/core_catalog/bindings/ui.lm2#L20342)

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

- [`ui\ResetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L19736) — Очистить список сработавших проверок assert.
- [`ui\mu_init`](../../docs/core_catalog/bindings/ui.lm2#L19780)
- [`ui\mu_pool_init`](../../docs/core_catalog/bindings/ui.lm2#L19801)
- [`ui\nk_buffer_init`](../../docs/core_catalog/bindings/ui.lm2#L19830)
- [`ui\nk_buffer_init_default`](../../docs/core_catalog/bindings/ui.lm2#L19831)
- [`ui\nk_buffer_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L19832)
- [`ui\nk_buffer_reset`](../../docs/core_catalog/bindings/ui.lm2#L19837)
- [`ui\nk_init`](../../docs/core_catalog/bindings/ui.lm2#L20036)
- [`ui\nk_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L20037) — Инициализировать `nk_context` двумя отдельными фиксированными или растущими буферами.
- [`ui\nk_init_default`](../../docs/core_catalog/bindings/ui.lm2#L20038)
- [`ui\nk_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L20039)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `handler`, `userdata` | SDL получает новый обработчик проверок и данные, которые будет передавать ему. |
| `arg1` (`ctx`), `handle` | Nk_set_user_data сохраняет handle в контексте Nuklear для последующих команд отрисовки. |

- [`ui\SetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L19737) — Установить обработчик assert приложения.
- [`ui\nk_set_user_data`](../../docs/core_catalog/bindings/ui.lm2#L20206) — Установить `userdata`, передаваемые каждой команде рисования.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Arg1 — буфер b у nk_buffer_free или контекст ctx у nk_free. Соответствующая функция освобождает принадлежащую объекту память.

- [`ui\nk_buffer_free`](../../docs/core_catalog/bindings/ui.lm2#L19828)
- [`ui\nk_free`](../../docs/core_catalog/bindings/ui.lm2#L20006) — Освободить память контекста; при инициализации через `nk_init_fixed` освобождение не требуется.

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

- [`ui\mu_begin`](../../docs/core_catalog/bindings/ui.lm2#L19754)
- [`ui\mu_begin_popup`](../../docs/core_catalog/bindings/ui.lm2#L19756)
- [`ui\mu_begin_window_ex`](../../docs/core_catalog/bindings/ui.lm2#L19758)
- [`ui\mu_bring_to_front`](../../docs/core_catalog/bindings/ui.lm2#L19759)
- [`ui\mu_end`](../../docs/core_catalog/bindings/ui.lm2#L19770)
- [`ui\mu_end_popup`](../../docs/core_catalog/bindings/ui.lm2#L19772)
- [`ui\mu_end_window`](../../docs/core_catalog/bindings/ui.lm2#L19774)
- [`ui\mu_open_popup`](../../docs/core_catalog/bindings/ui.lm2#L19799)
- [`ui\nk__begin`](../../docs/core_catalog/bindings/ui.lm2#L19817) — Получить итератор команд рисования, накопленных за один кадр.
- [`ui\nk_begin`](../../docs/core_catalog/bindings/ui.lm2#L19825)
- [`ui\nk_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L19826)
- [`ui\nk_end`](../../docs/core_catalog/bindings/ui.lm2#L19972)
- [`ui\nk_group_begin`](../../docs/core_catalog/bindings/ui.lm2#L20008) — Начать новую группу виджетов.
- [`ui\nk_group_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L20009) — Начать новую группу виджетов.
- [`ui\nk_group_end`](../../docs/core_catalog/bindings/ui.lm2#L20010)
- [`ui\nk_input_begin`](../../docs/core_catalog/bindings/ui.lm2#L20041) — Начать сбор ввода: сбросить текст, прокрутку, предыдущую позицию и перемещение мыши, а также переходы состояния клавиш.
- [`ui\nk_input_end`](../../docs/core_catalog/bindings/ui.lm2#L20044) — Завершить сбор ввода, сбросив состояние захвата мыши.
- [`ui\nk_list_view_begin`](../../docs/core_catalog/bindings/ui.lm2#L20120)
- [`ui\nk_list_view_end`](../../docs/core_catalog/bindings/ui.lm2#L20121)
- [`ui\nk_popup_begin`](../../docs/core_catalog/bindings/ui.lm2#L20151)
- [`ui\nk_popup_end`](../../docs/core_catalog/bindings/ui.lm2#L20153)
- [`ui\nk_style_hide_cursor`](../../docs/core_catalog/bindings/ui.lm2#L20265)
- [`ui\nk_style_item_hide`](../../docs/core_catalog/bindings/ui.lm2#L20267)
- [`ui\nk_style_show_cursor`](../../docs/core_catalog/bindings/ui.lm2#L20286)
- [`ui\nk_window_collapse`](../../docs/core_catalog/bindings/ui.lm2#L20355)
- [`ui\nk_window_collapse_if`](../../docs/core_catalog/bindings/ui.lm2#L20356)
- [`ui\nk_window_find`](../../docs/core_catalog/bindings/ui.lm2#L20357)
- [`ui\nk_window_show`](../../docs/core_catalog/bindings/ui.lm2#L20382)
- [`ui\nk_window_show_if`](../../docs/core_catalog/bindings/ui.lm2#L20383)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx` | Контекст текущего окна для запроса размеров, области содержимого, фокуса и активности. |
| `name` | Имя конкретного контейнера или окна для запроса его состояния. |

- [`ui\mu_get_container`](../../docs/core_catalog/bindings/ui.lm2#L19776)
- [`ui\mu_get_current_container`](../../docs/core_catalog/bindings/ui.lm2#L19777)
- [`ui\nk_item_is_any_active`](../../docs/core_catalog/bindings/ui.lm2#L20070)
- [`ui\nk_window_get_content_region`](../../docs/core_catalog/bindings/ui.lm2#L20360)
- [`ui\nk_window_get_content_region_max`](../../docs/core_catalog/bindings/ui.lm2#L20361)
- [`ui\nk_window_get_content_region_min`](../../docs/core_catalog/bindings/ui.lm2#L20362)
- [`ui\nk_window_get_height`](../../docs/core_catalog/bindings/ui.lm2#L20364)
- [`ui\nk_window_get_width`](../../docs/core_catalog/bindings/ui.lm2#L20369)
- [`ui\nk_window_has_focus`](../../docs/core_catalog/bindings/ui.lm2#L20370)
- [`ui\nk_window_is_active`](../../docs/core_catalog/bindings/ui.lm2#L20371)
- [`ui\nk_window_is_any_hovered`](../../docs/core_catalog/bindings/ui.lm2#L20372)
- [`ui\nk_window_is_collapsed`](../../docs/core_catalog/bindings/ui.lm2#L20374)
- [`ui\nk_window_is_hidden`](../../docs/core_catalog/bindings/ui.lm2#L20375)
- [`ui\nk_window_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L20376)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx` | Контекст, в котором меняется фокус. |
| `id`, `name` | Mu_set_focus выбирает элемент по id; nk_window_set_focus — окно по name. |

- [`ui\mu_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L19810)
- [`ui\nk_window_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L20378)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`ctx`), `ctx` | Контекст текущего всплывающего окна либо содержащий именованные окна. |
| `name` | Имя окна для закрытия или проверки is_closed. |

- [`ui\nk_popup_close`](../../docs/core_catalog/bindings/ui.lm2#L20152)
- [`ui\nk_window_close`](../../docs/core_catalog/bindings/ui.lm2#L20354)
- [`ui\nk_window_is_closed`](../../docs/core_catalog/bindings/ui.lm2#L20373)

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

- [`ui\mu_input_keydown`](../../docs/core_catalog/bindings/ui.lm2#L19781)
- [`ui\mu_input_keyup`](../../docs/core_catalog/bindings/ui.lm2#L19782)
- [`ui\mu_input_mousedown`](../../docs/core_catalog/bindings/ui.lm2#L19783)
- [`ui\mu_input_mousemove`](../../docs/core_catalog/bindings/ui.lm2#L19784)
- [`ui\mu_input_mouseup`](../../docs/core_catalog/bindings/ui.lm2#L19785)
- [`ui\mu_mouse_over`](../../docs/core_catalog/bindings/ui.lm2#L19796)
- [`ui\nk_input_char`](../../docs/core_catalog/bindings/ui.lm2#L20043) — Добавить один символ ASCII во внутренний текстовый буфер.
- [`ui\nk_input_key`](../../docs/core_catalog/bindings/ui.lm2#L20065) — Передать состояние заданной клавиши.
- [`ui\nk_input_motion`](../../docs/core_catalog/bindings/ui.lm2#L20066) — Передать текущую позицию мыши.
- [`ui\nk_input_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L20067)
- [`ui\nk_input_unicode`](../../docs/core_catalog/bindings/ui.lm2#L20069) — Преобразовать символ Unicode в UTF-8 и добавить во внутренний текстовый буфер.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `arg1` (`i`) | Сохранённое состояние ввода Nuklear, которое читают проверки. |
| `arg2` (`id`), `arg2` (`key`) | Id выбирает кнопку мыши, key — клавишу. Pressed/released проверяет переход состояния, down — текущее нажатие. |

- [`ui\nk_input_has_mouse_click`](../../docs/core_catalog/bindings/ui.lm2#L20046)
- [`ui\nk_input_is_key_down`](../../docs/core_catalog/bindings/ui.lm2#L20050)
- [`ui\nk_input_is_key_pressed`](../../docs/core_catalog/bindings/ui.lm2#L20051)
- [`ui\nk_input_is_key_released`](../../docs/core_catalog/bindings/ui.lm2#L20052)
- [`ui\nk_input_is_mouse_down`](../../docs/core_catalog/bindings/ui.lm2#L20055)
- [`ui\nk_input_is_mouse_moved`](../../docs/core_catalog/bindings/ui.lm2#L20061)
- [`ui\nk_input_is_mouse_pressed`](../../docs/core_catalog/bindings/ui.lm2#L20062)
- [`ui\nk_input_is_mouse_released`](../../docs/core_catalog/bindings/ui.lm2#L20064)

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

- [`ui\ShowFileDialogWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L19747) — Создать и открыть файловый диалог с заданными свойствами.
- [`ui\ShowMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L19748) — Создать модальное окно сообщения.
- [`ui\ShowOpenFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L19749)
- [`ui\ShowOpenFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L19750)
- [`ui\ShowSaveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L19751)
- [`ui\ShowSimpleMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L19752) — Показать простое модальное окно сообщения.
- [`ui\tinyfd_beep`](../../docs/core_catalog/bindings/ui.lm2#L20384)
- [`ui\tinyfd_colorChooser`](../../docs/core_catalog/bindings/ui.lm2#L20385)
- [`ui\tinyfd_colorChooserW`](../../docs/core_catalog/bindings/ui.lm2#L20386)
- [`ui\tinyfd_inputBox`](../../docs/core_catalog/bindings/ui.lm2#L20389)
- [`ui\tinyfd_inputBoxW`](../../docs/core_catalog/bindings/ui.lm2#L20390)
- [`ui\tinyfd_mbcsTo16`](../../docs/core_catalog/bindings/ui.lm2#L20391)
- [`ui\tinyfd_mbcsTo8`](../../docs/core_catalog/bindings/ui.lm2#L20392)
- [`ui\tinyfd_messageBox`](../../docs/core_catalog/bindings/ui.lm2#L20393)
- [`ui\tinyfd_messageBoxW`](../../docs/core_catalog/bindings/ui.lm2#L20394)
- [`ui\tinyfd_notifyPopup`](../../docs/core_catalog/bindings/ui.lm2#L20395)
- [`ui\tinyfd_notifyPopupW`](../../docs/core_catalog/bindings/ui.lm2#L20396)
- [`ui\tinyfd_openFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L20397)
- [`ui\tinyfd_openFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L20398)
- [`ui\tinyfd_saveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L20399)
- [`ui\tinyfd_saveFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L20400)
- [`ui\tinyfd_selectFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L20401)
- [`ui\tinyfd_selectFolderDialogW`](../../docs/core_catalog/bindings/ui.lm2#L20402)
- [`ui\tinyfd_utf16to8`](../../docs/core_catalog/bindings/ui.lm2#L20404)
- [`ui\tinyfd_utf16toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L20405)
- [`ui\tinyfd_utf8to16`](../../docs/core_catalog/bindings/ui.lm2#L20406)
- [`ui\tinyfd_utf8toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L20407)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

ACharVariableName или aIntVariableName — имя глобального строкового или целочисленного параметра tinyfiledialogs, значение которого запрашивается.

- [`ui\tinyfd_getGlobalChar`](../../docs/core_catalog/bindings/ui.lm2#L20387)
- [`ui\tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L20388)

<a id="example-capi_5ac89950768b6cae"></a>
#### Пример: `ui\tinyfd_getGlobalInt`

Отклонение неизвестного ключа целочисленной настройки.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: ui\tinyfiledialogs\prepared\tinyfd_getGlobalInt(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `aIntVariableName` | Строка `"lmx_unknown_option"` с завершающим NUL; она отсутствует среди распознаваемых глобальных имён. |

В проверке примера ожидается: `-1`.

[Пример на LMX](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx#L61)


### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

AIntVariableName — имя глобального целочисленного параметра tinyfiledialogs; aValue — новое значение.

- [`ui\tinyfd_setGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L20403)

<a id="purpose-clipboard"></a>
## Буфер обмена

Операции передают данные между приложением и системным буфером обмена.

| Аргументы | Назначение и применение |
| --- | --- |
| `mime_type`, `size` | Mime_type выбирает формат данных; GetClipboardData возвращает буфер и записывает его длину в байтах через size. |
| `callback`, `cleanup`, `userdata` | Callback предоставляет данные по запросу, cleanup освобождает принадлежащие приложению ресурсы; оба получают userdata. |
| `num_mime_types`, `mime_types` | При SetClipboardData это входной список форматов и число элементов. В GetClipboardMimeTypes num_mime_types — выходная длина возвращённого списка. |
| `text` | Входной текст, помещаемый в буфер обмена или primary selection. |

- [`ui\ClearClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L19706) — Очистить буфер обмена.
- [`ui\GetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L19714) — Получить данные указанного MIME-типа из буфера обмена.
- [`ui\GetClipboardMimeTypes`](../../docs/core_catalog/bindings/ui.lm2#L19715) — Получить список MIME-типов данных в буфере обмена.
- [`ui\GetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L19716) — Получить текст UTF-8 из буфера обмена.
- [`ui\GetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L19719) — Получить текст UTF-8 из основного выделения.
- [`ui\HasClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L19729) — Проверить наличие данных указанного MIME-типа в буфере обмена.
- [`ui\HasClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L19730) — Проверить наличие непустой текстовой строки в буфере обмена.
- [`ui\HasPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L19731) — Проверить наличие непустой текстовой строки в основном выделении.
- [`ui\SetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L19738) — Предоставить операционной системе данные буфера обмена.
- [`ui\SetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L19739) — Поместить текст UTF-8 в буфер обмена.
- [`ui\SetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L19740) — Поместить текст UTF-8 в основное выделение.

<a id="purpose-tray"></a>
## Область уведомлений

Значок и меню связывают приложение с областью уведомлений рабочего окружения.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `entry` | Пункт системного tray menu для вызова действия или удаления. |
| `menu`, `pos`, `label`, `flags` | Menu — назначение нового пункта; pos — индекс вставки, -1 добавляет в конец. Label — UTF-8 подпись либо NULL для разделителя; flags задаёт вид и состояние пункта. |

- [`ui\ClickTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L19707) — Имитировать щелчок по элементу системного трея.
- [`ui\InsertTrayEntryAt`](../../docs/core_catalog/bindings/ui.lm2#L19732) — Вставить элемент системного трея в заданную позицию.
- [`ui\RemoveTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L19734) — Удалить элемент системного трея.
- [`ui\UpdateTrays`](../../docs/core_catalog/bindings/ui.lm2#L19753)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `icon`, `tooltip` | Изображение и подсказка нового значка в системном tray. |
| `tray`, `entry` | Tray владеет корневым menu, entry — создаваемым submenu. |

- [`ui\CreateTray`](../../docs/core_catalog/bindings/ui.lm2#L19708) — Создать значок в системном трее или его аналоге.
- [`ui\CreateTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L19709) — Создать меню для системного трея.
- [`ui\CreateTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L19710) — Создать подменю элемента системного трея.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Tray — значок системного tray; DestroyTray освобождает его вместе с принадлежащими ему menu и пунктами.

- [`ui\DestroyTray`](../../docs/core_catalog/bindings/ui.lm2#L19711) — Уничтожить объект системного трея.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `menu`, `entry`, `tray` | Объект, чьи подпись, состояние, родитель или вложенное menu запрашиваются. |
| `count` | Выходное число пунктов в массиве, возвращаемом GetTrayEntries. |

- [`ui\GetTrayEntries`](../../docs/core_catalog/bindings/ui.lm2#L19720)
- [`ui\GetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L19721) — Проверить, отмечен ли элемент.
- [`ui\GetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L19722) — Проверить, включён ли элемент.
- [`ui\GetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L19723) — Получить подпись элемента.
- [`ui\GetTrayEntryParent`](../../docs/core_catalog/bindings/ui.lm2#L19724) — Получить меню, содержащее заданный элемент системного трея.
- [`ui\GetTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L19725) — Получить ранее созданное меню системного трея.
- [`ui\GetTrayMenuParentEntry`](../../docs/core_catalog/bindings/ui.lm2#L19726) — Получить родительский элемент, если текущее меню является подменю.
- [`ui\GetTrayMenuParentTray`](../../docs/core_catalog/bindings/ui.lm2#L19727) — Получить объект трея, если текущее меню является его меню первого уровня.
- [`ui\GetTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L19728) — Получить ранее созданное подменю элемента системного трея.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `entry`, `checked`, `enabled`, `label` | Entry — пункт tray menu; setters задают отметку checked, доступность enabled или подпись label. |
| `callback`, `userdata` | Обработчик выбора пункта и данные для его вызова. |
| `tray`, `icon`, `tooltip` | Tray — изменяемый значок; icon заменяет изображение, tooltip — текст подсказки. |

- [`ui\SetTrayEntryCallback`](../../docs/core_catalog/bindings/ui.lm2#L19741) — Установить callback выбора элемента.
- [`ui\SetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L19742) — Установить или снять отметку элемента.
- [`ui\SetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L19743) — Включить или отключить элемент.
- [`ui\SetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L19744) — Установить подпись элемента.
- [`ui\SetTrayIcon`](../../docs/core_catalog/bindings/ui.lm2#L19745) — Обновить изображение значка системного трея.
- [`ui\SetTrayTooltip`](../../docs/core_catalog/bindings/ui.lm2#L19746) — Обновить всплывающую подсказку значка системного трея.

[Все группы операторов](../operators.ru.md)
