# Время

Время — библиотеки Apache APR, Apache APR-util, gb и SDL 3.

[Все группы операторов](../operators.ru.md)

Группа: `os\time`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Содержание

- [Часы и измерение времени](#purpose-clock)
- [Календарь и преобразования](#purpose-calendar)
- [Ожидание и интервалы](#purpose-waiting)

<a id="purpose-clock"></a>
## Часы и измерение времени

- [`os\time\SDL_AddTimer`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4643)
- [`os\time\SDL_AddTimerNS`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4644)
- [`os\time\SDL_Delay`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4854) — Подождать указанное число миллисекунд перед возвратом.
- [`os\time\SDL_DelayNS`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4855) — Подождать указанное число наносекунд перед возвратом.
- [`os\time\SDL_DelayPrecise`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4856) — Подождать указанное число наносекунд перед возвратом.
- [`os\time\SDL_GetPerformanceCounter`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5250) — Получить текущее значение высокоточного счётчика.
- [`os\time\SDL_GetPerformanceFrequency`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5251) — Получить число тиков высокоточного счётчика в секунду.
- [`os\time\SDL_GetTicks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5354) — Получить число миллисекунд с момента инициализации SDL.
- [`os\time\SDL_GetTicksNS`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5356) — Получить число наносекунд с момента инициализации SDL.
- [`os\time\SDL_RemoveTimer`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5761) — Удалить таймер, созданный через `SDL_AddTimer()`.
- [`os\time\apr_time_clock_hires`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L835) — Повысить разрешение часов на время жизни указанного пула.
- [`os\time\apr_time_now`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L845)
- [`os\time\gb_time_now`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L676)

<a id="purpose-calendar"></a>
## Календарь и преобразования

- [`os\time\SDL_DateTimeToTime`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4851) — Преобразовать календарное время в `SDL_Time`: число наносекунд от начала эпохи.
- [`os\time\SDL_GetDateTimeLocalePreferences`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5084) — Получить предпочтительный формат даты и времени для текущей системной локали.
- [`os\time\SDL_TimeToDateTime`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6080) — Преобразовать `SDL_Time` в наносекундах от начала эпохи в календарное время `SDL_DateTime`.
- [`os\time\apr_ctime`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L307) — Отформатировать дату через `apr_ctime` в формате `ctime()`.
- [`os\time\apr_date_checkmask`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L239) — Сравнить строку с маской.
- [`os\time\apr_date_parse_http`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L240)
- [`os\time\apr_date_parse_rfc`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L241)
- [`os\time\apr_rfc822_date`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L671) — Отформатировать дату через `apr_rfc822_date` в формате RFC822.
- [`os\time\apr_strftime`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L764) — Отформатировать календарные компоненты времени по указанному формату.
- [`os\time\apr_time_exp_gmt`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L837) — Разложить время на календарные компоненты в GMT.
- [`os\time\apr_time_exp_gmt_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L838) — Преобразовать календарные компоненты времени в `apr_time_t`, всегда представляющий GMT.

<a id="purpose-waiting"></a>
## Ожидание и интервалы

- [`os\time\SDL_GetCurrentTime`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5080) — Получить текущее системное время в наносекундах с 1 января 1970 года по UTC.
- [`os\time\SDL_GetDayOfWeek`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5085) — Получить день недели для календарной даты.
- [`os\time\SDL_GetDayOfYear`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5086) — Получить номер дня года для календарной даты.
- [`os\time\SDL_GetDaysInMonth`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5087) — Получить число дней в месяце указанного года.
- [`os\time\SDL_TimeFromWindows`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6079) — Преобразовать Windows `FILETIME` — число 100-наносекундных интервалов с 1 января 1601 года — во время SDL.
- [`os\time\SDL_TimeToWindows`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6081) — Преобразовать время SDL в Windows `FILETIME`: число 100-наносекундных интервалов с 1 января 1601 года.
- [`os\time\apr_sleep`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L726) — Приостановить выполнение на указанное число микросекунд.
- [`os\time\apr_time_ansi_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L833) — Преобразовать ANSI `time_t` в `apr_time_t`.
- [`os\time\apr_time_exp_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L836) — Преобразовать календарные компоненты времени в `apr_time_t`: число микросекунд от начала эпохи.
- [`os\time\apr_time_exp_lt`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L839) — Разложить время на календарные компоненты в местном часовом поясе.
- [`os\time\apr_time_exp_tz`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L840) — Разложить время на календарные компоненты с заданным смещением от GMT.

[Все группы операторов](../operators.ru.md)
