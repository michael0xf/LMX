# Time

Time — the Apache APR, Apache APR-util, gb and SDL 3 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os\time`.

Measure a duration from clock differences and represent a date with calendar fields and a time zone. Units depend on the method; a counter’s frequency converts its readings to seconds.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L16975) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L16656) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L16911) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L17001) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Contents

- [Clocks and time measurement](#purpose-clock)
- [Calendar and conversions](#purpose-calendar)
- [Waiting and intervals](#purpose-waiting)

<a id="purpose-clock"></a>
## Clocks and time measurement

Counter differences and frequency determine elapsed time.

| Arguments | Meaning and use |
| --- | --- |
| `interval` | Initial timer delay: milliseconds for SDL_AddTimer, nanoseconds for SDL_AddTimerNS. |
| `callback`, `userdata` | The callback receives userdata, the timer ID and the current interval. It returns the next interval in the same units; 0 stops repetition. SDL invokes it on a separate thread, so its data must remain available and shared access must be synchronized. |
| `ms`, `ns` | Delay duration: SDL_Delay takes milliseconds; SDL_DelayNS and SDL_DelayPrecise take nanoseconds. The actual delay may be longer. |
| `id` | The ID returned by SDL_AddTimer or SDL_AddTimerNS; SDL_RemoveTimer cancels that timer. |
| `p` | The APR pool whose lifetime bounds the finer clock resolution requested by apr_time_clock_hires. This is the resource owner, not a time value. |

Clock-reading methods take no arguments. SDL_GetTicks/SDL_GetTicksNS return milliseconds/nanoseconds since SDL initialization. Divide the difference between SDL_GetPerformanceCounter readings by SDL_GetPerformanceFrequency to obtain seconds. apr_time_now returns microseconds since the Unix epoch; gb_time_now returns a high-resolution clock reading in seconds, suitable for measuring an interval by subtraction.

- [`os\time\AddTimer`](../../docs/core_catalog/bindings/os.lm2#L17352)
- [`os\time\AddTimerNS`](../../docs/core_catalog/bindings/os.lm2#L17353)
- [`os\time\Delay`](../../docs/core_catalog/bindings/os.lm2#L17355) — Wait a specified number of milliseconds before returning.
- [`os\time\DelayNS`](../../docs/core_catalog/bindings/os.lm2#L17356) — Wait a specified number of nanoseconds before returning.
- [`os\time\DelayPrecise`](../../docs/core_catalog/bindings/os.lm2#L17357) — Wait a specified number of nanoseconds before returning.
- [`os\time\GetPerformanceCounter`](../../docs/core_catalog/bindings/os.lm2#L17363) — Get the current value of the high resolution counter.
- [`os\time\GetPerformanceFrequency`](../../docs/core_catalog/bindings/os.lm2#L17364) — Get the count per second of the high resolution counter.
- [`os\time\GetTicks`](../../docs/core_catalog/bindings/os.lm2#L17365) — Get the number of milliseconds that have elapsed since the SDL library initialization.
- [`os\time\GetTicksNS`](../../docs/core_catalog/bindings/os.lm2#L17366) — Get the number of nanoseconds since SDL library initialization.
- [`os\time\RemoveTimer`](../../docs/core_catalog/bindings/os.lm2#L17367) — Remove a timer created with SDL_AddTimer().
- [`os\time\time_clock_hires`](../../docs/core_catalog/bindings/os.lm2#L17379) — Improve the clock resolution for the lifetime of the given pool.
- [`os\time\time_now`](../../docs/core_catalog/bindings/os.lm2#L17385)
- [`os\time\gb\time_now`](../../docs/core_catalog/bindings/os.lm2#L17000)

<a id="purpose-calendar"></a>
## Calendar and conversions

A calendar representation splits time into a date and time of day under the selected time-zone rules.

| Arguments | Meaning and use |
| --- | --- |
| `dt`, `ticks`, `localTime` | SDL_DateTimeToTime reads the calendar fields in dt and writes ticks; SDL_TimeToDateTime reads ticks and fills dt. SDL_Time is measured in nanoseconds since the Unix epoch. localTime selects local time when converting ticks; false selects UTC. |
| `dateFormat`, `timeFormat` | Output pointers for the system locale's preferred date and time formats. Either may be NULL when that result is not needed. |
| `t`, `date_str` | t is the input APR time in microseconds since the Unix epoch; date_str is the output string. apr_ctime requires APR_CTIME_LEN (25) bytes, and apr_rfc822_date requires APR_RFC822_DATE_LEN (30), including the terminating NUL. |
| `s`, `max`, `retsize` | In apr_strftime, s is the output buffer, max is its byte capacity including room for NUL, and retsize receives the written string length excluding NUL. |
| `format`, `tm` | format is a strftime format string and tm contains the input apr_time_exp_t calendar fields; both are used to produce s. |
| `input`, `result` | apr_time_exp_gmt reads numeric input time and writes calendar fields to result. apr_time_exp_gmt_get reverses this: it reads input fields and writes numeric result time, accounting for the timezone offset. Numeric apr_time_t values use microseconds since the Unix epoch. |
| `date` | Input string for apr_date_parse_http or apr_date_parse_rfc. The result is APR time in microseconds; 0 indicates an invalid or out-of-range date. |
| `data`, `mask` | The input string and apr_date_checkmask pattern: @ means uppercase letter, $ lowercase letter, & hexadecimal digit, # digit, ~ digit or space, and * the remaining text. Other characters match literally; the result is 1 for a match and 0 otherwise. |

- [`os\time\DateTimeToTime`](../../docs/core_catalog/bindings/os.lm2#L17354) — Converts a calendar time to an SDL_Time in nanoseconds since the epoch.
- [`os\time\GetDateTimeLocalePreferences`](../../docs/core_catalog/bindings/os.lm2#L17359) — Gets the current preferred date and time format for the system locale.
- [`os\time\TimeToDateTime`](../../docs/core_catalog/bindings/os.lm2#L17369) — Converts an SDL_Time in nanoseconds since the epoch to a calendar time in the SDL_DateTime format.
- [`os\time\ctime`](../../docs/core_catalog/bindings/os.lm2#L17371) — apr_ctime formats dates in the ctime() format in an efficient manner.
- [`os\time\date_checkmask`](../../docs/core_catalog/bindings/os.lm2#L17372) — Compare a string to a mask
- [`os\time\date_parse_http`](../../docs/core_catalog/bindings/os.lm2#L17373)
- [`os\time\date_parse_rfc`](../../docs/core_catalog/bindings/os.lm2#L17374)
- [`os\time\rfc822_date`](../../docs/core_catalog/bindings/os.lm2#L17375) — apr_rfc822_date formats dates in the RFC822 format in an efficient manner.
- [`os\time\strftime`](../../docs/core_catalog/bindings/os.lm2#L17377) — Formats the exploded time according to the format specified
- [`os\time\time_exp_gmt`](../../docs/core_catalog/bindings/os.lm2#L17381) — Convert a time to its human readable components (GMT).
- [`os\time\time_exp_gmt_get`](../../docs/core_catalog/bindings/os.lm2#L17382) — Convert time value from human readable format to a numeric apr_time_t that always represents GMT.

<a id="purpose-waiting"></a>
## Waiting and intervals

Waiting pauses work for an interval or until a specified condition.

| Arguments | Meaning and use |
| --- | --- |
| `ticks` | An output pointer for the current time in SDL_GetCurrentTime; an input value in SDL_TimeToWindows. SDL_Time stores nanoseconds since the Unix epoch. |
| `year`, `month`, `day` | Calendar date: year, month 1–12 and day of month. SDL_GetDayOfWeek returns 0–6 starting on Sunday; SDL_GetDayOfYear returns 0–365. Invalid dates return -1. SDL_GetDaysInMonth uses only year and month. |
| `dwLowDateTime`, `dwHighDateTime` | The low and high 32-bit words of Windows FILETIME. SDL_TimeFromWindows reads them and returns SDL_Time; SDL_TimeToWindows writes them through the supplied pointers. |
| `t` | The apr_sleep interval in microseconds. This is a delay duration, not an absolute date; the actual delay may be longer. |
| `input`, `result` | apr_time_ansi_put reads time_t and writes APR time. apr_time_exp_get reads calendar fields and writes numeric time; apr_time_exp_lt and apr_time_exp_tz read numeric time and fill calendar fields. result always denotes the output location; numeric APR time uses microseconds since the Unix epoch. |
| `offs` | The offset from GMT in seconds for apr_time_exp_tz; a positive value denotes a timezone east of UTC. apr_time_exp_lt selects the local timezone without this argument. |

- [`os\time\GetCurrentTime`](../../docs/core_catalog/bindings/os.lm2#L17358) — Gets the current value of the system realtime clock in nanoseconds since Jan 1, 1970 in Universal Coordinated Time (UTC).
- [`os\time\GetDayOfWeek`](../../docs/core_catalog/bindings/os.lm2#L17360) — Get the day of week for a calendar date.
- [`os\time\GetDayOfYear`](../../docs/core_catalog/bindings/os.lm2#L17361) — Get the day of year for a calendar date.
- [`os\time\GetDaysInMonth`](../../docs/core_catalog/bindings/os.lm2#L17362) — Get the number of days in a month for a given year.
- [`os\time\TimeFromWindows`](../../docs/core_catalog/bindings/os.lm2#L17368) — Converts a Windows FILETIME (100-nanosecond intervals since January 1, 1601) to an SDL time.
- [`os\time\TimeToWindows`](../../docs/core_catalog/bindings/os.lm2#L17370) — Converts an SDL time into a Windows FILETIME (100-nanosecond intervals since January 1, 1601).
- [`os\time\sleep`](../../docs/core_catalog/bindings/os.lm2#L17376) — Sleep for the specified number of micro-seconds.
- [`os\time\time_ansi_put`](../../docs/core_catalog/bindings/os.lm2#L17378) — Convert an ansi time_t to an apr_time_t
- [`os\time\time_exp_get`](../../docs/core_catalog/bindings/os.lm2#L17380) — Convert time value from human readable format to a numeric apr_time_t (elapsed microseconds since the epoch).
- [`os\time\time_exp_lt`](../../docs/core_catalog/bindings/os.lm2#L17383) — Convert a time to its human readable components in the local timezone.
- [`os\time\time_exp_tz`](../../docs/core_catalog/bindings/os.lm2#L17384) — Convert a time to its human readable components using an offset from GMT.

[All operator groups](../operators.en.md)
