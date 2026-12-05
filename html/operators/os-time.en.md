# Time

Time — the Apache APR, Apache APR-util, gb and SDL 3 libraries.

[All operator groups](../operators.en.md)

Group: `os\time`.

Measure a duration from clock differences and represent a date with calendar fields and a time zone. Units depend on the method; a counter’s frequency converts its readings to seconds.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Contents

- [Clocks and time measurement](#purpose-clock)
- [Calendar and conversions](#purpose-calendar)
- [Waiting and intervals](#purpose-waiting)

<a id="purpose-clock"></a>
## Clocks and time measurement

Counter differences and frequency determine elapsed time.

- `os\time\SDL_AddTimer`
- `os\time\SDL_AddTimerNS`
- `os\time\SDL_Delay` — Wait a specified number of milliseconds before returning.
- `os\time\SDL_DelayNS` — Wait a specified number of nanoseconds before returning.
- `os\time\SDL_DelayPrecise` — Wait a specified number of nanoseconds before returning.
- `os\time\SDL_GetPerformanceCounter` — Get the current value of the high resolution counter.
- `os\time\SDL_GetPerformanceFrequency` — Get the count per second of the high resolution counter.
- `os\time\SDL_GetTicks` — Get the number of milliseconds that have elapsed since the SDL library initialization.
- `os\time\SDL_GetTicksNS` — Get the number of nanoseconds since SDL library initialization.
- `os\time\SDL_RemoveTimer` — Remove a timer created with SDL_AddTimer().
- `os\time\apr_time_clock_hires` — Improve the clock resolution for the lifetime of the given pool.
- `os\time\apr_time_now`
- `os\time\gb_time_now`

<a id="purpose-calendar"></a>
## Calendar and conversions

A calendar representation splits time into a date and time of day under the selected time-zone rules.

- `os\time\SDL_DateTimeToTime` — Converts a calendar time to an SDL_Time in nanoseconds since the epoch.
- `os\time\SDL_GetDateTimeLocalePreferences` — Gets the current preferred date and time format for the system locale.
- `os\time\SDL_TimeToDateTime` — Converts an SDL_Time in nanoseconds since the epoch to a calendar time in the SDL_DateTime format.
- `os\time\apr_ctime` — apr_ctime formats dates in the ctime() format in an efficient manner.
- `os\time\apr_date_checkmask` — Compare a string to a mask
- `os\time\apr_date_parse_http`
- `os\time\apr_date_parse_rfc`
- `os\time\apr_rfc822_date` — apr_rfc822_date formats dates in the RFC822 format in an efficient manner.
- `os\time\apr_strftime` — Formats the exploded time according to the format specified
- `os\time\apr_time_exp_gmt` — Convert a time to its human readable components (GMT).
- `os\time\apr_time_exp_gmt_get` — Convert time value from human readable format to a numeric apr_time_t that always represents GMT.

<a id="purpose-waiting"></a>
## Waiting and intervals

Waiting pauses work for an interval or until a specified condition.

- `os\time\SDL_GetCurrentTime` — Gets the current value of the system realtime clock in nanoseconds since Jan 1, 1970 in Universal Coordinated Time (UTC).
- `os\time\SDL_GetDayOfWeek` — Get the day of week for a calendar date.
- `os\time\SDL_GetDayOfYear` — Get the day of year for a calendar date.
- `os\time\SDL_GetDaysInMonth` — Get the number of days in a month for a given year.
- `os\time\SDL_TimeFromWindows` — Converts a Windows FILETIME (100-nanosecond intervals since January 1, 1601) to an SDL time.
- `os\time\SDL_TimeToWindows` — Converts an SDL time into a Windows FILETIME (100-nanosecond intervals since January 1, 1601).
- `os\time\apr_sleep` — Sleep for the specified number of micro-seconds.
- `os\time\apr_time_ansi_put` — Convert an ansi time_t to an apr_time_t
- `os\time\apr_time_exp_get` — Convert time value from human readable format to a numeric apr_time_t (elapsed microseconds since the epoch).
- `os\time\apr_time_exp_lt` — Convert a time to its human readable components in the local timezone.
- `os\time\apr_time_exp_tz` — Convert a time to its human readable components using an offset from GMT.

[All operator groups](../operators.en.md)
