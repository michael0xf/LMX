# Время

Время — библиотеки Apache APR, Apache APR-util, gb и SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `os\time`.

Для длительности используют разность показаний часов, а для даты — календарное представление и часовой пояс. Единицы измерения зависят от метода; частота счётчика позволяет перевести его показания в секунды.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L15291) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L15002) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L15233) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L15315) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`os\time\AddTimer`](../../docs/core_catalog/bindings/os.lm2#L15323)
- [`os\time\AddTimerNS`](../../docs/core_catalog/bindings/os.lm2#L15328)
- [`os\time\Delay`](../../docs/core_catalog/bindings/os.lm2#L15411) — Подождать указанное число миллисекунд перед возвратом.
- [`os\time\DelayNS`](../../docs/core_catalog/bindings/os.lm2#L15421) — Подождать указанное число наносекунд перед возвратом.
- [`os\time\DelayPrecise`](../../docs/core_catalog/bindings/os.lm2#L15426) — Подождать указанное число наносекунд перед возвратом.
- [`os\time\GetPerformanceCounter`](../../docs/core_catalog/bindings/os.lm2#L15364) — Получить текущее значение высокоточного счётчика.
- [`os\time\GetPerformanceFrequency`](../../docs/core_catalog/bindings/os.lm2#L15369) — Получить число тиков высокоточного счётчика в секунду.
- [`os\time\GetTicks`](../../docs/core_catalog/bindings/os.lm2#L15374) — Получить число миллисекунд с момента инициализации SDL.
- [`os\time\GetTicksNS`](../../docs/core_catalog/bindings/os.lm2#L15379) — Получить число наносекунд с момента инициализации SDL.
- [`os\time\RemoveTimer`](../../docs/core_catalog/bindings/os.lm2#L15401) — Удалить таймер, созданный через `SDL_AddTimer()`.
- [`os\time\time_clock_hires`](../../docs/core_catalog/bindings/os.lm2#L15102) — Повысить разрешение часов на время жизни указанного пула.
- [`os\time\time_now`](../../docs/core_catalog/bindings/os.lm2#L15080)
- [`os\time\gb\time_now`](../../docs/core_catalog/bindings/os.lm2#L15296)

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

- [`os\time\DateTimeToTime`](../../docs/core_catalog/bindings/os.lm2#L15449) — Преобразовать календарное время в `SDL_Time`: число наносекунд от начала эпохи.
- [`os\time\GetDateTimeLocalePreferences`](../../docs/core_catalog/bindings/os.lm2#L15438) — Получить предпочтительный формат даты и времени для текущей системной локали.
- [`os\time\TimeToDateTime`](../../docs/core_catalog/bindings/os.lm2#L15341) — Преобразовать `SDL_Time` в наносекундах от начала эпохи в календарное время `SDL_DateTime`.
- [`os\time\ctime`](../../docs/core_catalog/bindings/os.lm2#L15009) — Отформатировать дату через `apr_ctime` в формате `ctime()`.
- [`os\time\date_checkmask`](../../docs/core_catalog/bindings/os.lm2#L15240) — Сравнить строку с маской.
- [`os\time\date_parse_http`](../../docs/core_catalog/bindings/os.lm2#L15250)
- [`os\time\date_parse_rfc`](../../docs/core_catalog/bindings/os.lm2#L15255)
- [`os\time\rfc822_date`](../../docs/core_catalog/bindings/os.lm2#L15014) — Отформатировать дату через `apr_rfc822_date` в формате RFC822.
- [`os\time\strftime`](../../docs/core_catalog/bindings/os.lm2#L15058) — Отформатировать календарные компоненты времени по указанному формату.
- [`os\time\time_exp_gmt`](../../docs/core_catalog/bindings/os.lm2#L15025) — Разложить время на календарные компоненты в GMT.
- [`os\time\time_exp_gmt_get`](../../docs/core_catalog/bindings/os.lm2#L15118) — Преобразовать календарные компоненты времени в `apr_time_t`, всегда представляющий GMT.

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

- [`os\time\GetCurrentTime`](../../docs/core_catalog/bindings/os.lm2#L15459) — Получить текущее системное время в наносекундах с 1 января 1970 года по UTC.
- [`os\time\GetDayOfWeek`](../../docs/core_catalog/bindings/os.lm2#L15478) — Получить день недели для календарной даты.
- [`os\time\GetDayOfYear`](../../docs/core_catalog/bindings/os.lm2#L15480) — Получить номер дня года для календарной даты.
- [`os\time\GetDaysInMonth`](../../docs/core_catalog/bindings/os.lm2#L15470) — Получить число дней в месяце указанного года.
- [`os\time\TimeFromWindows`](../../docs/core_catalog/bindings/os.lm2#L15391) — Преобразовать Windows `FILETIME` — число 100-наносекундных интервалов с 1 января 1601 года — во время SDL.
- [`os\time\TimeToWindows`](../../docs/core_catalog/bindings/os.lm2#L15354) — Преобразовать время SDL в Windows `FILETIME`: число 100-наносекундных интервалов с 1 января 1601 года.
- [`os\time\sleep`](../../docs/core_catalog/bindings/os.lm2#L15091) — Приостановить выполнение на указанное число микросекунд.
- [`os\time\time_ansi_put`](../../docs/core_catalog/bindings/os.lm2#L15070) — Преобразовать ANSI `time_t` в `apr_time_t`.
- [`os\time\time_exp_get`](../../docs/core_catalog/bindings/os.lm2#L15113) — Преобразовать календарные компоненты времени в `apr_time_t`: число микросекунд от начала эпохи.
- [`os\time\time_exp_lt`](../../docs/core_catalog/bindings/os.lm2#L15030) — Разложить время на календарные компоненты в местном часовом поясе.
- [`os\time\time_exp_tz`](../../docs/core_catalog/bindings/os.lm2#L15043) — Разложить время на календарные компоненты с заданным смещением от GMT.

[Все группы операторов](../operators.ru.md)
