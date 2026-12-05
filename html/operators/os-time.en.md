# Time

Time — the Apache APR, Apache APR-util, gb and SDL 3 libraries.

[All operator groups](../operators.en.md)

Group: `os\time`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Contents

- [Clocks and time measurement](#purpose-clock)
- [Calendar and conversions](#purpose-calendar)
- [Waiting and intervals](#purpose-waiting)

<a id="purpose-clock"></a>
## Clocks and time measurement

- [`os\time\SDL_AddTimer`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4643)
- [`os\time\SDL_AddTimerNS`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4644)
- [`os\time\SDL_Delay`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4854) — Wait a specified number of milliseconds before returning.
- [`os\time\SDL_DelayNS`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4855) — Wait a specified number of nanoseconds before returning.
- [`os\time\SDL_DelayPrecise`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4856) — Wait a specified number of nanoseconds before returning.
- [`os\time\SDL_GetPerformanceCounter`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5250) — Get the current value of the high resolution counter.
- [`os\time\SDL_GetPerformanceFrequency`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5251) — Get the count per second of the high resolution counter.
- [`os\time\SDL_GetTicks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5354) — Get the number of milliseconds that have elapsed since the SDL library initialization.
- [`os\time\SDL_GetTicksNS`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5356) — Get the number of nanoseconds since SDL library initialization.
- [`os\time\SDL_RemoveTimer`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5761) — Remove a timer created with SDL_AddTimer().
- [`os\time\apr_time_clock_hires`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L835) — Improve the clock resolution for the lifetime of the given pool.
- [`os\time\apr_time_now`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L845)
- [`os\time\gb_time_now`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L676)

<a id="purpose-calendar"></a>
## Calendar and conversions

- [`os\time\SDL_DateTimeToTime`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4851) — Converts a calendar time to an SDL_Time in nanoseconds since the epoch.
- [`os\time\SDL_GetDateTimeLocalePreferences`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5084) — Gets the current preferred date and time format for the system locale.
- [`os\time\SDL_TimeToDateTime`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6080) — Converts an SDL_Time in nanoseconds since the epoch to a calendar time in the SDL_DateTime format.
- [`os\time\apr_ctime`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L307) — apr_ctime formats dates in the ctime() format in an efficient manner.
- [`os\time\apr_date_checkmask`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L239) — Compare a string to a mask
- [`os\time\apr_date_parse_http`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L240)
- [`os\time\apr_date_parse_rfc`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L241)
- [`os\time\apr_rfc822_date`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L671) — apr_rfc822_date formats dates in the RFC822 format in an efficient manner.
- [`os\time\apr_strftime`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L764) — Formats the exploded time according to the format specified
- [`os\time\apr_time_exp_gmt`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L837) — Convert a time to its human readable components (GMT).
- [`os\time\apr_time_exp_gmt_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L838) — Convert time value from human readable format to a numeric apr_time_t that always represents GMT.

<a id="purpose-waiting"></a>
## Waiting and intervals

- [`os\time\SDL_GetCurrentTime`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5080) — Gets the current value of the system realtime clock in nanoseconds since Jan 1, 1970 in Universal Coordinated Time (UTC).
- [`os\time\SDL_GetDayOfWeek`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5085) — Get the day of week for a calendar date.
- [`os\time\SDL_GetDayOfYear`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5086) — Get the day of year for a calendar date.
- [`os\time\SDL_GetDaysInMonth`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5087) — Get the number of days in a month for a given year.
- [`os\time\SDL_TimeFromWindows`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6079) — Converts a Windows FILETIME (100-nanosecond intervals since January 1, 1601) to an SDL time.
- [`os\time\SDL_TimeToWindows`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6081) — Converts an SDL time into a Windows FILETIME (100-nanosecond intervals since January 1, 1601).
- [`os\time\apr_sleep`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L726) — Sleep for the specified number of micro-seconds.
- [`os\time\apr_time_ansi_put`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L833) — Convert an ansi time_t to an apr_time_t
- [`os\time\apr_time_exp_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L836) — Convert time value from human readable format to a numeric apr_time_t (elapsed microseconds since the epoch).
- [`os\time\apr_time_exp_lt`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L839) — Convert a time to its human readable components in the local timezone.
- [`os\time\apr_time_exp_tz`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L840) — Convert a time to its human readable components using an offset from GMT.

[All operator groups](../operators.en.md)
