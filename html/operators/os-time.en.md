# Time

[All operator groups](../operators.en.md)

Group: `os\time`.

## Libraries

- [gb](#library-bundles-extra-gb)
- [APR](#library-platform-extra-apr)
- [APR-util](#library-platform-extra-apr-util)
- [SDL3](#library-platform-extra-sdl3)

<a id="library-bundles-extra-gb"></a>
## gb

C utilities covering memory, strings, containers and platform services. Use the exact platform profile and each returned allocation owner.

[Library help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`os\time\gb_time_now`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2119) | `GB_DEF f64 gb_time_now ( void )` |

<a id="library-platform-extra-apr"></a>
## APR

Apache Portable Runtime provides pools, collections and operating-system abstractions. Hash tables belong to a pool.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`os\time\apr_ctime`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L209) | apr\_ctime formats dates in the ctime() format in an efficient manner. `APR_DECLARE ( apr_status_t ) apr_ctime ( char * date_str , apr_time_t t )` |
| [`os\time\apr_rfc822_date`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L195) | apr\_rfc822\_date formats dates in the RFC822 format in an efficient manner. `APR_DECLARE ( apr_status_t ) apr_rfc822_date ( char * date_str , apr_time_t t )` |
| [`os\time\apr_sleep`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L183) | Sleep for the specified number of micro-seconds. `APR_DECLARE ( void ) apr_sleep ( apr_interval_time_t t )` |
| [`os\time\apr_strftime`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L219) | Formats the exploded time according to the format specified `APR_DECLARE ( apr_status_t ) apr_strftime ( char * s , apr_size_t * retsize , apr_size_t max , const char * format , apr_time_exp_t * tm )` |
| [`os\time\apr_time_ansi_put`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L130) | Convert an ansi time\_t to an apr\_time\_t `APR_DECLARE ( apr_status_t ) apr_time_ansi_put ( apr_time_t * result , time_t input )` |
| [`os\time\apr_time_clock_hires`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L229) | Improve the clock resolution for the lifetime of the given pool. `APR_DECLARE ( void ) apr_time_clock_hires ( apr_pool_t * p )` |
| [`os\time\apr_time_exp_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L166) | Convert time value from human readable format to a numeric apr\_time\_t (elapsed microseconds since the epoch). `APR_DECLARE ( apr_status_t ) apr_time_exp_get ( apr_time_t * result , apr_time_exp_t * input )` |
| [`os\time\apr_time_exp_gmt`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L149) | Convert a time to its human readable components (GMT). `APR_DECLARE ( apr_status_t ) apr_time_exp_gmt ( apr_time_exp_t * result , apr_time_t input )` |
| [`os\time\apr_time_exp_gmt_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L175) | Convert time value from human readable format to a numeric apr\_time\_t that always represents GMT. `APR_DECLARE ( apr_status_t ) apr_time_exp_gmt_get ( apr_time_t * result , apr_time_exp_t * input )` |
| [`os\time\apr_time_exp_lt`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L157) | Convert a time to its human readable components in the local timezone. `APR_DECLARE ( apr_status_t ) apr_time_exp_lt ( apr_time_exp_t * result , apr_time_t input )` |
| [`os\time\apr_time_exp_tz`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L140) | Convert a time to its human readable components using an offset from GMT. `APR_DECLARE ( apr_status_t ) apr_time_exp_tz ( apr_time_exp_t * result , apr_time_t input , apr_int32_t offs )` |
| [`os\time\apr_time_now`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L87) | `APR_DECLARE ( apr_time_t ) apr_time_now ( void )` |

<a id="library-platform-extra-apr-util"></a>
## APR-util

Companion utilities for APR include Base64 encoding with explicit destination sizing.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`os\time\apr_date_checkmask`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L60) | Compare a string to a mask `APU_DECLARE ( int ) apr_date_checkmask ( const char * data , const char * mask )` |
| [`os\time\apr_date_parse_http`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L73) | `APU_DECLARE ( apr_time_t ) apr_date_parse_http ( const char * date )` |
| [`os\time\apr_date_parse_rfc`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L99) | `APU_DECLARE ( apr_time_t ) apr_date_parse_rfc ( const char * date )` |

<a id="library-platform-extra-sdl3"></a>
## SDL3

SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities.

[Library help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `SDL3/SDL_time.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\time\SDL_DateTimeToTime`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L162) | Converts a calendar time to an SDL\_Time in nanoseconds since the epoch. `extern SDL_DECLSPEC bool SDLCALL SDL_DateTimeToTime ( const SDL_DateTime * dt , SDL_Time * ticks )` |
| [`os\time\SDL_GetCurrentTime`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L127) | Gets the current value of the system realtime clock in nanoseconds since Jan 1, 1970 in Universal Coordinated Time (UTC). `extern SDL_DECLSPEC bool SDLCALL SDL_GetCurrentTime ( SDL_Time * ticks )` |
| [`os\time\SDL_GetDateTimeLocalePreferences`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L113) | Gets the current preferred date and time format for the system locale. `extern SDL_DECLSPEC bool SDLCALL SDL_GetDateTimeLocalePreferences ( SDL_DateFormat * dateFormat , SDL_TimeFormat * timeFormat )` |
| [`os\time\SDL_GetDayOfWeek`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L241) | Get the day of week for a calendar date. `extern SDL_DECLSPEC int SDLCALL SDL_GetDayOfWeek ( int year , int month , int day )` |
| [`os\time\SDL_GetDayOfYear`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L226) | Get the day of year for a calendar date. `extern SDL_DECLSPEC int SDLCALL SDL_GetDayOfYear ( int year , int month , int day )` |
| [`os\time\SDL_GetDaysInMonth`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L211) | Get the number of days in a month for a given year. `extern SDL_DECLSPEC int SDLCALL SDL_GetDaysInMonth ( int year , int month )` |
| [`os\time\SDL_TimeFromWindows`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L197) | Converts a Windows FILETIME (100-nanosecond intervals since January 1, 1601) to an SDL time. `extern SDL_DECLSPEC SDL_Time SDLCALL SDL_TimeFromWindows ( Uint32 dwLowDateTime , Uint32 dwHighDateTime )` |
| [`os\time\SDL_TimeToDateTime`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L145) | Converts an SDL\_Time in nanoseconds since the epoch to a calendar time in the SDL\_DateTime format. `extern SDL_DECLSPEC bool SDLCALL SDL_TimeToDateTime ( SDL_Time ticks , SDL_DateTime * dt , bool localTime )` |
| [`os\time\SDL_TimeToWindows`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L180) | Converts an SDL time into a Windows FILETIME (100-nanosecond intervals since January 1, 1601). `extern SDL_DECLSPEC void SDLCALL SDL_TimeToWindows ( SDL_Time ticks , Uint32 * dwLowDateTime , Uint32 * dwHighDateTime )` |

#### `SDL3/SDL_timer.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\time\SDL_AddTimer`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L368) | `extern SDL_DECLSPEC SDL_TimerID SDLCALL SDL_AddTimer ( Uint32 interval , SDL_TimerCallback callback , void * userdata )` |
| [`os\time\SDL_AddTimerNS`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L430) | `extern SDL_DECLSPEC SDL_TimerID SDLCALL SDL_AddTimerNS ( Uint64 interval , SDL_NSTimerCallback callback , void * userdata )` |
| [`os\time\SDL_Delay`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L263) | Wait a specified number of milliseconds before returning. `extern SDL_DECLSPEC void SDLCALL SDL_Delay ( Uint32 ms )` |
| [`os\time\SDL_DelayNS`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L281) | Wait a specified number of nanoseconds before returning. `extern SDL_DECLSPEC void SDLCALL SDL_DelayNS ( Uint64 ns )` |
| [`os\time\SDL_DelayPrecise`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L299) | Wait a specified number of nanoseconds before returning. `extern SDL_DECLSPEC void SDLCALL SDL_DelayPrecise ( Uint64 ns )` |
| [`os\time\SDL_GetPerformanceCounter`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L232) | Get the current value of the high resolution counter. `extern SDL_DECLSPEC Uint64 SDLCALL SDL_GetPerformanceCounter ( void )` |
| [`os\time\SDL_GetPerformanceFrequency`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L245) | Get the count per second of the high resolution counter. `extern SDL_DECLSPEC Uint64 SDLCALL SDL_GetPerformanceFrequency ( void )` |
| [`os\time\SDL_GetTicks`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L201) | Get the number of milliseconds that have elapsed since the SDL library initialization. `extern SDL_DECLSPEC Uint64 SDLCALL SDL_GetTicks ( void )` |
| [`os\time\SDL_GetTicksNS`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L213) | Get the number of nanoseconds since SDL library initialization. `extern SDL_DECLSPEC Uint64 SDLCALL SDL_GetTicksNS ( void )` |
| [`os\time\SDL_RemoveTimer`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L445) | Remove a timer created with SDL\_AddTimer(). `extern SDL_DECLSPEC bool SDLCALL SDL_RemoveTimer ( SDL_TimerID id )` |

[All operator groups](../operators.en.md)
