# Время

Время — библиотеки Apache APR, Apache APR-util, gb и SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `os\time`.

Для длительности используют разность показаний часов, а для даты — календарное представление и часовой пояс. Единицы измерения зависят от метода; частота счётчика позволяет перевести его показания в секунды.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L11343) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L11138) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L11301) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L11355) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Содержание

- [Часы и измерение времени](#purpose-clock)
- [Календарь и преобразования](#purpose-calendar)
- [Ожидание и интервалы](#purpose-waiting)

<a id="purpose-clock"></a>
## Часы и измерение времени

Разность показаний и частота счётчика задают прошедший интервал.

| Аргументы | Назначение и применение |
| --- | --- |
| `interval` | Начальная задержка таймера: миллисекунды у SDL_AddTimer, наносекунды у SDL_AddTimerNS. |
| `callback`, `userdata` | Обработчик получает userdata, идентификатор таймера и текущий интервал. Возвращает следующий интервал в тех же единицах; 0 отменяет повторение. SDL вызывает его в отдельном потоке, поэтому данные обработчика должны оставаться доступны и синхронизироваться при совместном доступе. |
| `ms`, `ns` | Продолжительность ожидания: SDL_Delay принимает миллисекунды, SDL_DelayNS и SDL_DelayPrecise — наносекунды. Фактическое ожидание может оказаться дольше. |
| `id` | Идентификатор, возвращённый SDL_AddTimer или SDL_AddTimerNS; SDL_RemoveTimer отменяет выбранный таймер. |
| `p` | Пул APR, с временем жизни которого связывается повышенное разрешение часов в apr_time_clock_hires. Это владелец ресурса, а не значение времени. |

Методы чтения часов вызываются без аргументов. SDL_GetTicks/SDL_GetTicksNS возвращают миллисекунды/наносекунды с инициализации SDL. Разность SDL_GetPerformanceCounter делят на SDL_GetPerformanceFrequency, чтобы получить секунды. apr_time_now возвращает микросекунды от начала эпохи Unix; gb_time_now — показание высокоточных часов в секундах, пригодное для вычисления интервала по разности.

- [`os\time\AddTimer`](../../docs/core_catalog/bindings/os.lm2#L11490)

  Call a callback function at a future time.

  **Результат:** a timer ID or 0 on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  os\time\sdl\AddTimer(interval := input_interval; callback := input_callback; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_timer.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L334) · [SDL_timer.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3bf12b1989356ab).

- [`os\time\AddTimerNS`](../../docs/core_catalog/bindings/os.lm2#L11506)

  Call a callback function at a future time.

  **Результат:** a timer ID or 0 on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  os\time\sdl\AddTimerNS(interval := input_interval; callback := input_callback; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_timer.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L396) · [SDL_timer.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f4d504457f74755).

- [`os\time\Delay`](../../docs/core_catalog/bindings/os.lm2#L11388)

  Wait a specified number of milliseconds before returning.

  **Форма вызова:**

  ```lm2
  os\time\sdl\Delay(ms := input_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_timer.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L247) · [SDL_timer.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2b23fe8bba21011).

- [`os\time\DelayNS`](../../docs/core_catalog/bindings/os.lm2#L11398)

  Wait a specified number of nanoseconds before returning.

  **Форма вызова:**

  ```lm2
  os\time\sdl\DelayNS(ns := input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_timer.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L265) · [SDL_timer.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1c6747d77230be93).

- [`os\time\DelayPrecise`](../../docs/core_catalog/bindings/os.lm2#L11404)

  Wait a specified number of nanoseconds before returning.

  **Форма вызова:**

  ```lm2
  os\time\sdl\DelayPrecise(ns := input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_timer.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L283) · [SDL_timer.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_973e356b3d09498b).

- [`os\time\GetPerformanceCounter`](../../docs/core_catalog/bindings/os.lm2#L11545)

  Get the current value of the high resolution counter.

  **Результат:** the current counter value.

  **Форма вызова:**

  ```lm2
  os\time\sdl\GetPerformanceCounter()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_timer.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L215) · [SDL_timer.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bb413ce873e9c02).

- [`os\time\GetPerformanceFrequency`](../../docs/core_catalog/bindings/os.lm2#L11552)

  Get the count per second of the high resolution counter.

  **Результат:** a platform-specific count per second.

  **Форма вызова:**

  ```lm2
  os\time\sdl\GetPerformanceFrequency()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_timer.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L234) · [SDL_timer.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2819ceea3baf7ee2).

- [`os\time\GetTicks`](../../docs/core_catalog/bindings/os.lm2#L11560)

  Get the number of milliseconds that have elapsed since the SDL library initialization.

  **Результат:** an unsigned 64‑bit integer that represents the number of
  milliseconds that have elapsed since the SDL library was
  initialized (typically via a call to SDL_Init).

  **Форма вызова:**

  ```lm2
  os\time\sdl\GetTicks()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_timer.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L187) · [SDL_timer.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b2f3e40e04eb624).

- [`os\time\GetTicksNS`](../../docs/core_catalog/bindings/os.lm2#L11567)

  Get the number of nanoseconds since SDL library initialization.

  **Результат:** an unsigned 64-bit value representing the number of nanoseconds
  since the SDL library initialized.

  **Форма вызова:**

  ```lm2
  os\time\sdl\GetTicksNS()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_timer.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L203) · [SDL_timer.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3fde2fa3172db35).

- [`os\time\RemoveTimer`](../../docs/core_catalog/bindings/os.lm2#L11365)

  Remove a timer created with SDL_AddTimer().

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  os\time\sdl\RemoveTimer(id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_timer.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L432) · [SDL_timer.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_timer.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d29de24a6119a60).

- [`os\time\time_clock_hires`](../../docs/core_catalog/bindings/os.lm2#L11277)

  Improve the clock resolution for the lifetime of the given pool. Generally this is only desirable on benchmarking and other very time-sensitive applications, and has no impact on most platforms.

  **Форма вызова:**

  ```lm2
  os\time\apr\time_clock_hires(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_time.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L223) · [apr_time.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ed2162fe7a0e0f9e).

- [`os\time\time_now`](../../docs/core_catalog/bindings/os.lm2#L11266)

  **Результат:** the current time

  **Форма вызова:**

  ```lm2
  os\time\apr\time_now()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [apr_time.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L84) · [apr_time.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ec5bf39100b0e76b).

- [`os\time\gb\time_now`](../../docs/core_catalog/bindings/os.lm2#L11350)

  **Форма вызова:**

  ```lm2
  os\time\gb\time_now()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [gb.h:2119](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2119)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fe7bf01dad07fbb7).

<a id="purpose-calendar"></a>
## Календарь и преобразования

Календарная запись раскладывает время на дату и время суток с выбранными правилами часового пояса.

| Аргументы | Назначение и применение |
| --- | --- |
| `dt`, `ticks`, `localTime` | SDL_DateTimeToTime читает календарные поля dt и записывает ticks; SDL_TimeToDateTime читает ticks и заполняет dt. SDL_Time измеряется в наносекундах от эпохи Unix. localTime выбирает местное время при разборе ticks, false — UTC. |
| `dateFormat`, `timeFormat` | Выходные указатели для предпочтительных форматов даты и времени системной локали. Любой из них можно передать как NULL, если соответствующий результат не нужен. |
| `t`, `date_str` | t — исходное время APR в микросекундах от эпохи Unix; date_str — выходная строка. Для apr_ctime требуется APR_CTIME_LEN (25) байтов, для apr_rfc822_date — APR_RFC822_DATE_LEN (30), включая завершающий NUL. |
| `s`, `max`, `retsize` | В apr_strftime s — выходной буфер, max — его ёмкость в байтах с местом для NUL, retsize принимает длину записанной строки без NUL. |
| `format`, `tm` | format — строка формата strftime, tm — входные календарные поля apr_time_exp_t; обе используются при записи s. |
| `input`, `result` | apr_time_exp_gmt читает числовое время input и записывает календарные поля result. apr_time_exp_gmt_get делает обратное: читает поля input и записывает числовое время result с учётом смещения часового пояса. Числовой тип apr_time_t измеряется в микросекундах от эпохи Unix. |
| `date` | Входная строка для apr_date_parse_http или apr_date_parse_rfc. Результат — время APR в микросекундах; 0 означает недопустимую дату или выход за диапазон. |
| `data`, `mask` | Проверяемая строка и маска apr_date_checkmask: @ — заглавная буква, $ — строчная, & — шестнадцатеричная цифра, # — цифра, ~ — цифра или пробел, * — остаток строки. Остальные символы сравниваются буквально; результат равен 1 при совпадении и 0 иначе. |

- [`os\time\DateTimeToTime`](../../docs/core_catalog/bindings/os.lm2#L11520)

  Converts a calendar time to an SDL_Time in nanoseconds since the epoch.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  os\time\sdl\DateTimeToTime(dt := input_dt; ticks := input_ticks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_time.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L147) · [SDL_time.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f331d2e63dcccbe8).

- [`os\time\GetDateTimeLocalePreferences`](../../docs/core_catalog/bindings/os.lm2#L11534)

  Gets the current preferred date and time format for the system locale.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  os\time\sdl\GetDateTimeLocalePreferences(dateFormat := input_dateFormat; timeFormat := input_timeFormat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_time.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L94) · [SDL_time.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_babd77ff8381c511).

- [`os\time\TimeToDateTime`](../../docs/core_catalog/bindings/os.lm2#L11460)

  Converts an SDL_Time in nanoseconds since the epoch to a calendar time in the SDL_DateTime format.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  os\time\sdl\TimeToDateTime(ticks := input_ticks; dt := input_dt; localTime := input_localTime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_time.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L129) · [SDL_time.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c549fd1ba9cd3131).

- [`os\time\ctime`](../../docs/core_catalog/bindings/os.lm2#L11229)

  apr_ctime formats dates in the ctime() format in an efficient manner. It is a fixed length format and requires APR_CTIME_LEN bytes of storage including the trailing NUL terminator. Unlike ANSI/ISO C ctime(), apr_ctime() does not include a \\n at the end of the string.

  **Форма вызова:**

  ```lm2
  os\time\apr\ctime(date_str := input_date_str; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_time.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L199) · [apr_time.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_cb65e57320ae16da).

- [`os\time\date_checkmask`](../../docs/core_catalog/bindings/os.lm2#L11314)

  Compare a string to a mask The mask tests for an exact match for any other character

  **Результат:** 1 if the string matches, 0 otherwise

  **Форма вызова:**

  ```lm2
  os\time\apr_util\date_checkmask(data := input_data; mask := input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_date.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L45) · [apr_date.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c811f3898dfb9c57).

- [`os\time\date_parse_http`](../../docs/core_catalog/bindings/os.lm2#L11326)

  Parses an HTTP date in one of three standard forms:

  **Результат:** the apr_time_t number of microseconds since 1 Jan 1970 GMT, or
  0 if this would be out of range or if the date is invalid.

  **Форма вызова:**

  ```lm2
  os\time\apr_util\date_parse_http(date := input_date)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_date.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L62) · [apr_date.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6b368021b454eb48).

- [`os\time\date_parse_rfc`](../../docs/core_catalog/bindings/os.lm2#L11335)

  Parses a string resembling an RFC 822 date. This is meant to be leinent in its parsing of dates. Hence, this will parse a wider range of dates than apr_date_parse_http.

  **Результат:** the apr_time_t number of microseconds since 1 Jan 1970 GMT, or
  0 if this would be out of range or if the date is invalid.

  **Форма вызова:**

  ```lm2
  os\time\apr_util\date_parse_rfc(date := input_date)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_date.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L75) · [apr_date.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6bc8f1e28e0ba5d1).

- [`os\time\rfc822_date`](../../docs/core_catalog/bindings/os.lm2#L11237)

  apr_rfc822_date formats dates in the RFC822 format in an efficient manner. It is a fixed length format which requires APR_RFC822_DATA_LEN bytes of storage, including the trailing NUL terminator.

  **Форма вызова:**

  ```lm2
  os\time\apr\rfc822_date(date_str := input_date_str; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_time.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L187) · [apr_time.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3376efedcb637eec).

- [`os\time\strftime`](../../docs/core_catalog/bindings/os.lm2#L11256)

  Formats the exploded time according to the format specified

  **Форма вызова:**

  ```lm2
  os\time\apr\strftime(s := input_s; retsize := input_retsize; max := input_max; format := input_format; tm := input_tm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_time.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L211) · [apr_time.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6e56d70812d582f8).

- [`os\time\time_exp_gmt`](../../docs/core_catalog/bindings/os.lm2#L11159)

  Convert a time to its human readable components (GMT).

  **Форма вызова:**

  ```lm2
  os\time\apr\time_exp_gmt(result := input_result; input := input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_time.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L144) · [apr_time.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_adc89d8f25415d8c).

- [`os\time\time_exp_gmt_get`](../../docs/core_catalog/bindings/os.lm2#L11214)

  Convert time value from human readable format to a numeric apr_time_t that always represents GMT.

  **Форма вызова:**

  ```lm2
  os\time\apr\time_exp_gmt_get(result := input_result; input := input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_time.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L169) · [apr_time.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0f84c73a934ea3e9).

<a id="purpose-waiting"></a>
## Ожидание и интервалы

Ожидание приостанавливает работу на заданный интервал или до указанного условия.

| Аргументы | Назначение и применение |
| --- | --- |
| `ticks` | В SDL_GetCurrentTime — выходной указатель для текущего времени; в SDL_TimeToWindows — входное значение. SDL_Time содержит наносекунды от эпохи Unix. |
| `year`, `month`, `day` | Календарная дата: год, месяц 1–12 и день месяца. SDL_GetDayOfWeek возвращает 0–6, начиная с воскресенья; SDL_GetDayOfYear — 0–365. Недопустимая дата даёт -1. SDL_GetDaysInMonth использует только год и месяц. |
| `dwLowDateTime`, `dwHighDateTime` | Младшее и старшее 32-битные слова Windows FILETIME. SDL_TimeFromWindows читает их и возвращает SDL_Time; SDL_TimeToWindows записывает их по переданным указателям. |
| `t` | Интервал apr_sleep в микросекундах. Это длительность ожидания, а не абсолютная дата; фактическое ожидание может быть дольше. |
| `input`, `result` | apr_time_ansi_put читает time_t и записывает время APR. apr_time_exp_get читает календарную структуру и записывает числовое время; apr_time_exp_lt и apr_time_exp_tz читают числовое время и заполняют календарную структуру. result всегда обозначает выходное место; числовое время APR измеряется в микросекундах от эпохи Unix. |
| `offs` | Смещение от GMT в секундах для apr_time_exp_tz; положительное значение задаёт часовой пояс восточнее UTC. apr_time_exp_lt выбирает местный часовой пояс без этого аргумента. |

- [`os\time\GetCurrentTime`](../../docs/core_catalog/bindings/os.lm2#L11580)

  Gets the current value of the system realtime clock in nanoseconds since Jan 1, 1970 in Universal Coordinated Time (UTC).

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  os\time\sdl\GetCurrentTime(ticks := input_ticks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_time.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L115) · [SDL_time.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58c79cf81c6945f7).

- [`os\time\GetDayOfWeek`](../../docs/core_catalog/bindings/os.lm2#L11434)

  Get the day of week for a calendar date.

  **Результат:** a value between 0 and 6 (0 being Sunday) if the date is valid or
  -1 on failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  os\time\sdl\GetDayOfWeek(year := input_year; month := input_month; day := input_day)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_time.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L228) · [SDL_time.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23a8169279f48bde).

- [`os\time\GetDayOfYear`](../../docs/core_catalog/bindings/os.lm2#L11443)

  Get the day of year for a calendar date.

  **Результат:** the day of year [0-365] if the date is valid or -1 on failure;
  call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  os\time\sdl\GetDayOfYear(year := input_year; month := input_month; day := input_day)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_time.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L213) · [SDL_time.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12f235b24ecd6e20).

- [`os\time\GetDaysInMonth`](../../docs/core_catalog/bindings/os.lm2#L11418)

  Get the number of days in a month for a given year.

  **Результат:** the number of days in the requested month or -1 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  os\time\sdl\GetDaysInMonth(year := input_year; month := input_month)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_time.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L199) · [SDL_time.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b6b34a096f4c7c7).

- [`os\time\TimeFromWindows`](../../docs/core_catalog/bindings/os.lm2#L11379)

  Converts a Windows FILETIME (100-nanosecond intervals since January 1, 1601) to an SDL time.

  **Результат:** the converted SDL time.

  **Форма вызова:**

  ```lm2
  os\time\sdl\TimeFromWindows(dwLowDateTime := input_dwLowDateTime; dwHighDateTime := input_dwHighDateTime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_time.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L182) · [SDL_time.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce8458c3fc93a838).

- [`os\time\TimeToWindows`](../../docs/core_catalog/bindings/os.lm2#L11474)

  Converts an SDL time into a Windows FILETIME (100-nanosecond intervals since January 1, 1601).

  **Форма вызова:**

  ```lm2
  os\time\sdl\TimeToWindows(ticks := input_ticks; dwLowDateTime := input_dwLowDateTime; dwHighDateTime := input_dwHighDateTime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_time.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L164) · [SDL_time.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_time.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a60710deae84b656).

- [`os\time\sleep`](../../docs/core_catalog/bindings/os.lm2#L11146)

  Sleep for the specified number of micro-seconds.

  **Форма вызова:**

  ```lm2
  os\time\apr\sleep(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_time.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L178) · [apr_time.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_157454e1a40ae3f8).

- [`os\time\time_ansi_put`](../../docs/core_catalog/bindings/os.lm2#L11194)

  Convert an ansi time_t to an apr_time_t

  **Форма вызова:**

  ```lm2
  os\time\apr\time_ansi_put(result := input_result; input := input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_time.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L125) · [apr_time.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4e36f93219853dcb).

- [`os\time\time_exp_get`](../../docs/core_catalog/bindings/os.lm2#L11207)

  Convert time value from human readable format to a numeric apr_time_t (elapsed microseconds since the epoch).

  **Форма вызова:**

  ```lm2
  os\time\apr\time_exp_get(result := input_result; input := input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_time.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L160) · [apr_time.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fc31fd26b23c19cf).

- [`os\time\time_exp_lt`](../../docs/core_catalog/bindings/os.lm2#L11166)

  Convert a time to its human readable components in the local timezone.

  **Форма вызова:**

  ```lm2
  os\time\apr\time_exp_lt(result := input_result; input := input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_time.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L152) · [apr_time.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f0d846bd4809ec2f).

- [`os\time\time_exp_tz`](../../docs/core_catalog/bindings/os.lm2#L11181)

  Convert a time to its human readable components using an offset from GMT.

  **Форма вызова:**

  ```lm2
  os\time\apr\time_exp_tz(result := input_result; input := input_input; offs := input_offs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_time.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L133) · [apr_time.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_84a38d165422abb1).

[Все группы операторов](../operators.ru.md)
