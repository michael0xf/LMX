# Время

Время — библиотеки Apache APR, Apache APR-util, gb и SDL 3.

[Все группы операторов](../operators.ru.md)

Группа: `os\time`.

Для длительности используют разность показаний часов, а для даты — календарное представление и часовой пояс. Единицы измерения зависят от метода; частота счётчика позволяет перевести его показания в секунды.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Содержание

- [Часы и измерение времени](#purpose-clock)
- [Календарь и преобразования](#purpose-calendar)
- [Ожидание и интервалы](#purpose-waiting)

<a id="purpose-clock"></a>
## Часы и измерение времени

Разность показаний и частота счётчика задают прошедший интервал.

- `os\time\SDL_AddTimer`
- `os\time\SDL_AddTimerNS`
- `os\time\SDL_Delay` — Подождать указанное число миллисекунд перед возвратом.
- `os\time\SDL_DelayNS` — Подождать указанное число наносекунд перед возвратом.
- `os\time\SDL_DelayPrecise` — Подождать указанное число наносекунд перед возвратом.
- `os\time\SDL_GetPerformanceCounter` — Получить текущее значение высокоточного счётчика.
- `os\time\SDL_GetPerformanceFrequency` — Получить число тиков высокоточного счётчика в секунду.
- `os\time\SDL_GetTicks` — Получить число миллисекунд с момента инициализации SDL.
- `os\time\SDL_GetTicksNS` — Получить число наносекунд с момента инициализации SDL.
- `os\time\SDL_RemoveTimer` — Удалить таймер, созданный через `SDL_AddTimer()`.
- `os\time\apr_time_clock_hires` — Повысить разрешение часов на время жизни указанного пула.
- `os\time\apr_time_now`
- `os\time\gb_time_now`

<a id="purpose-calendar"></a>
## Календарь и преобразования

Календарная запись раскладывает время на дату и время суток с выбранными правилами часового пояса.

- `os\time\SDL_DateTimeToTime` — Преобразовать календарное время в `SDL_Time`: число наносекунд от начала эпохи.
- `os\time\SDL_GetDateTimeLocalePreferences` — Получить предпочтительный формат даты и времени для текущей системной локали.
- `os\time\SDL_TimeToDateTime` — Преобразовать `SDL_Time` в наносекундах от начала эпохи в календарное время `SDL_DateTime`.
- `os\time\apr_ctime` — Отформатировать дату через `apr_ctime` в формате `ctime()`.
- `os\time\apr_date_checkmask` — Сравнить строку с маской.
- `os\time\apr_date_parse_http`
- `os\time\apr_date_parse_rfc`
- `os\time\apr_rfc822_date` — Отформатировать дату через `apr_rfc822_date` в формате RFC822.
- `os\time\apr_strftime` — Отформатировать календарные компоненты времени по указанному формату.
- `os\time\apr_time_exp_gmt` — Разложить время на календарные компоненты в GMT.
- `os\time\apr_time_exp_gmt_get` — Преобразовать календарные компоненты времени в `apr_time_t`, всегда представляющий GMT.

<a id="purpose-waiting"></a>
## Ожидание и интервалы

Ожидание приостанавливает работу на заданный интервал или до указанного условия.

- `os\time\SDL_GetCurrentTime` — Получить текущее системное время в наносекундах с 1 января 1970 года по UTC.
- `os\time\SDL_GetDayOfWeek` — Получить день недели для календарной даты.
- `os\time\SDL_GetDayOfYear` — Получить номер дня года для календарной даты.
- `os\time\SDL_GetDaysInMonth` — Получить число дней в месяце указанного года.
- `os\time\SDL_TimeFromWindows` — Преобразовать Windows `FILETIME` — число 100-наносекундных интервалов с 1 января 1601 года — во время SDL.
- `os\time\SDL_TimeToWindows` — Преобразовать время SDL в Windows `FILETIME`: число 100-наносекундных интервалов с 1 января 1601 года.
- `os\time\apr_sleep` — Приостановить выполнение на указанное число микросекунд.
- `os\time\apr_time_ansi_put` — Преобразовать ANSI `time_t` в `apr_time_t`.
- `os\time\apr_time_exp_get` — Преобразовать календарные компоненты времени в `apr_time_t`: число микросекунд от начала эпохи.
- `os\time\apr_time_exp_lt` — Разложить время на календарные компоненты в местном часовом поясе.
- `os\time\apr_time_exp_tz` — Разложить время на календарные компоненты с заданным смещением от GMT.

[Все группы операторов](../operators.ru.md)
