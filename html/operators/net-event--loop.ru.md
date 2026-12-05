# Цикл событий и регистрация обработчиков

Цикл событий и регистрация обработчиков — библиотеки Apache APR и Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\event`.

Регистрация связывает источник события, условие готовности и callback. Один цикл может обслуживать много источников; остановка цикла завершает ожидание, а удаление события снимает конкретную регистрацию.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L12006) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L11620) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |

<a id="purpose-loop"></a>
## Цикл событий и регистрация обработчиков

### Ожидание готовности

Регистрация задаёт набор наблюдаемых источников; ожидание возвращает готовые события.

| Аргументы | Назначение и применение |
| --- | --- |
| `aprset`, `numsock`, `nsds` | Poll проверяет numsock элементов aprset; nsds получает число готовых дескрипторов. |
| `pollcb`, `pollset`, `size`, `p`, `flags`, `method`, `descriptor` | Create возвращает pollcb/pollset ёмкостью size элементов, используя pool p. Flags/method выбирает возможности и backend; descriptor задаёт добавляемый или удаляемый дескриптор. |
| `timeout`, `func`, `baton`, `num`, `descriptors` | Timeout — ожидание в микросекундах. Pollcb вызывает func с baton для готовых дескрипторов; pollset_poll возвращает их массив через descriptors и количество через num. |

- [`net\event\poll`](../../docs/core_catalog/bindings/net.lm2#L21362) — Опросить дескрипторы из структуры `poll`.
- [`net\event\poll_method_defname`](../../docs/core_catalog/bindings/net.lm2#L21363)
- [`net\event\pollcb_add`](../../docs/core_catalog/bindings/net.lm2#L21364) — Добавить сокет или файловый дескриптор в `pollcb`.
- [`net\event\pollcb_create`](../../docs/core_catalog/bindings/net.lm2#L21365) — Настроить объект `pollcb`.
- [`net\event\pollcb_create_ex`](../../docs/core_catalog/bindings/net.lm2#L21366) — Настроить объект `pollcb`.
- [`net\event\pollcb_method_name`](../../docs/core_catalog/bindings/net.lm2#L21367)
- [`net\event\pollcb_poll`](../../docs/core_catalog/bindings/net.lm2#L21368) — Ожидать активности дескрипторов в `pollcb`.
- [`net\event\pollcb_remove`](../../docs/core_catalog/bindings/net.lm2#L21369) — Удалить дескриптор из `pollcb`.
- [`net\event\pollcb_wakeup`](../../docs/core_catalog/bindings/net.lm2#L21370) — Прервать заблокированный вызов `apr_pollcb_poll()`.
- [`net\event\pollset_add`](../../docs/core_catalog/bindings/net.lm2#L21371) — Добавить сокет или файловый дескриптор в `pollset`.
- [`net\event\pollset_create`](../../docs/core_catalog/bindings/net.lm2#L21372) — Настроить объект `pollset`.
- [`net\event\pollset_create_ex`](../../docs/core_catalog/bindings/net.lm2#L21373) — Настроить объект `pollset`.
- [`net\event\pollset_destroy`](../../docs/core_catalog/bindings/net.lm2#L21374) — Уничтожить объект `pollset`.
- [`net\event\pollset_method_name`](../../docs/core_catalog/bindings/net.lm2#L21375)
- [`net\event\pollset_poll`](../../docs/core_catalog/bindings/net.lm2#L21376) — Ожидать активности дескрипторов в `pollset`.
- [`net\event\pollset_remove`](../../docs/core_catalog/bindings/net.lm2#L21377) — Удалить дескриптор из `pollset`.
- [`net\event\pollset_wakeup`](../../docs/core_catalog/bindings/net.lm2#L21378) — Прервать заблокированный вызов `apr_pollset_poll()`.

### Регистрация и выполнение событий

Событие связывает источник с обработчиком и базой, в которой оно обслуживается.

| Аргументы | Назначение и применение |
| --- | --- |
| `ev`, `event`, `base`, `fd`, `events`, `callback`, `cb`, `arg` | Ev/event — объект события; base — его цикл, fd — сокет/сигнал, events — условия активации. Callback/cb получает событие с arg; finalize cb вызывается после завершения его обслуживания. |
| `res`, `ncalls`, `timeout`, `tv`, `flags`, `npriorities`, `pri` | Active передаёт callback маску res; ncalls не используется. Add/once/loopexit читает timeout/tv, pending записывает срок в tv. Flags задаёт режим loop/finalize. Npriorities задаёт число приоритетов, pri — приоритет события. |
| `base_out`, `fd_out`, `events_out`, `callback_out`, `arg_out` | Get_assignment возвращает параметры события через эти выходные указатели. |
| `cfg`, `method`, `feature`, `flag`, `cpus`, `max_interval`, `max_callbacks`, `min_priority` | Cfg хранит настройки цикла. Method исключает backend, feature требует возможности, flag включает режим, cpus задаёт подсказку числа CPU. Max_interval/max_callbacks ограничивает пакет обработки для приоритетов начиная с min_priority. |
| `which`, `malloc_fn`, `realloc_fn`, `free_fn` | Which выбирает категории debug logging; callbacks malloc_fn/realloc_fn/free_fn задают управление памятью libevent. |

- [`net\event\active`](../../docs/core_catalog/bindings/net.lm2#L20910)
- [`net\event\add`](../../docs/core_catalog/bindings/net.lm2#L20911) — Добавить событие в набор ожидающих событий.
- [`net\event\assign`](../../docs/core_catalog/bindings/net.lm2#L20912) — Подготовить ранее выделенную структуру события к добавлению.
- [`net\event\config_avoid_method`](../../docs/core_catalog/bindings/net.lm2#L21009) — Добавить в конфигурацию механизм событий, которого следует избегать.
- [`net\event\config_free`](../../docs/core_catalog/bindings/net.lm2#L21010) — Освободить всю память объекта конфигурации событий.
- [`net\event\config_new`](../../docs/core_catalog/bindings/net.lm2#L21011) — Создать объект конфигурации событий.
- [`net\event\config_require_features`](../../docs/core_catalog/bindings/net.lm2#L21012) — Задать требуемую приложением возможность механизма событий.
- [`net\event\config_set_flag`](../../docs/core_catalog/bindings/net.lm2#L21013) — Задать флаги, определяющие инициализируемые части `event_base` и их поведение.
- [`net\event\config_set_max_dispatch_interval`](../../docs/core_catalog/bindings/net.lm2#L21014) — Задать интервал времени или число callback, после которых база событий должна проверять новые события.
- [`net\event\config_set_num_cpus_hint`](../../docs/core_catalog/bindings/net.lm2#L21015) — Задать подсказку о числе CPU в системе.
- [`net\event\debug_unassign`](../../docs/core_catalog/bindings/net.lm2#L21016) — В режиме отладки сообщить Libevent, что событие больше не считается назначенным.
- [`net\event\del`](../../docs/core_catalog/bindings/net.lm2#L21017) — Удалить событие из набора отслеживаемых событий.
- [`net\event\del_block`](../../docs/core_catalog/bindings/net.lm2#L21018) — Удалить событие как `event_del()`, обязательно дождавшись его callback в другом потоке, в том числе при флаге `EV_FINALIZE`.
- [`net\event\del_noblock`](../../docs/core_catalog/bindings/net.lm2#L21019) — Удалить событие как `event_del()`, не ожидая его callback в другом потоке, в том числе без флага `EV_FINALIZE`.
- [`net\event\dispatch`](../../docs/core_catalog/bindings/net.lm2#L21020)
- [`net\event\enable_debug_logging`](../../docs/core_catalog/bindings/net.lm2#L21021) — Включить отладочный журнал с отправкой записей обработчику по умолчанию.
- [`net\event\enable_debug_mode`](../../docs/core_catalog/bindings/net.lm2#L21022) — Включить дополнительные ресурсоёмкие отладочные проверки Libevent.
- [`net\event\finalize`](../../docs/core_catalog/bindings/net.lm2#L21337)
- [`net\event\free`](../../docs/core_catalog/bindings/net.lm2#L21338) — Освободить `struct event *`, возвращённый `event_new()`.
- [`net\event\free_finalize`](../../docs/core_catalog/bindings/net.lm2#L21339)
- [`net\event\get_assignment`](../../docs/core_catalog/bindings/net.lm2#L21340) — Извлечь все аргументы, использованные при создании события.
- [`net\event\get_base`](../../docs/core_catalog/bindings/net.lm2#L21341) — Получить `event_base`, связанную с событием.
- [`net\event\get_callback`](../../docs/core_catalog/bindings/net.lm2#L21342)
- [`net\event\get_callback_arg`](../../docs/core_catalog/bindings/net.lm2#L21343)
- [`net\event\get_events`](../../docs/core_catalog/bindings/net.lm2#L21344)
- [`net\event\get_fd`](../../docs/core_catalog/bindings/net.lm2#L21345) — Получить сокет или сигнал, назначенный событию, либо -1 при отсутствии сокета.
- [`net\event\get_method`](../../docs/core_catalog/bindings/net.lm2#L21346)
- [`net\event\get_priority`](../../docs/core_catalog/bindings/net.lm2#L21347)
- [`net\event\get_struct_event_size`](../../docs/core_catalog/bindings/net.lm2#L21348)
- [`net\event\get_supported_methods`](../../docs/core_catalog/bindings/net.lm2#L21349) — Получить все механизмы уведомлений о событиях, поддерживаемые Libevent.
- [`net\event\get_version`](../../docs/core_catalog/bindings/net.lm2#L21350) — Получить версию Libevent.
- [`net\event\get_version_number`](../../docs/core_catalog/bindings/net.lm2#L21351)
- [`net\event\init`](../../docs/core_catalog/bindings/net.lm2#L21353)
- [`net\event\initialized`](../../docs/core_catalog/bindings/net.lm2#L21354) — Проверить, может ли структура события быть инициализированной.
- [`net\event\loop`](../../docs/core_catalog/bindings/net.lm2#L21356)
- [`net\event\loopbreak`](../../docs/core_catalog/bindings/net.lm2#L21357)
- [`net\event\loopexit`](../../docs/core_catalog/bindings/net.lm2#L21358)
- [`net\event\new`](../../docs/core_catalog/bindings/net.lm2#L21359) — Выделить и настроить новую структуру события, готовую к добавлению.
- [`net\event\once`](../../docs/core_catalog/bindings/net.lm2#L21360)
- [`net\event\pending`](../../docs/core_catalog/bindings/net.lm2#L21361) — Проверить, ожидает ли событие выполнения или запланировано ли оно.
- [`net\event\priority_init`](../../docs/core_catalog/bindings/net.lm2#L21379)
- [`net\event\priority_set`](../../docs/core_catalog/bindings/net.lm2#L21380) — Назначить приоритет событию.
- [`net\event\reinit`](../../docs/core_catalog/bindings/net.lm2#L21381) — Повторно инициализировать базу событий после `fork`.
- [`net\event\self_cbarg`](../../docs/core_catalog/bindings/net.lm2#L21383)
- [`net\event\set`](../../docs/core_catalog/bindings/net.lm2#L21384)
- [`net\event\set_fatal_callback`](../../docs/core_catalog/bindings/net.lm2#L21385) — Переопределить поведение Libevent при неисправимой внутренней ошибке.
- [`net\event\set_log_callback`](../../docs/core_catalog/bindings/net.lm2#L21386) — Перенаправить сообщения журнала Libevent.
- [`net\event\set_mem_functions`](../../docs/core_catalog/bindings/net.lm2#L21387) — Переопределить функции управления памятью Libevent.
- [`net\event\libevent_global_shutdown`](../../docs/core_catalog/bindings/net.lm2#L21355) — Освободить все глобальные ресурсы, выделенные Libevent.

### База и цикл событий

База удерживает регистрации и запускает обработку готовых событий.

| Аргументы | Назначение и применение |
| --- | --- |
| `base`, `event_base`, `eb`, `cfg`, `ev` | Base/event_base/eb — цикл событий; cfg задаёт настройки нового цикла. Set связывает ev с base. |
| `fd`, `events`, `callback`, `arg`, `fn` | Fd/events выбирает событие готовности, callback получает его с arg. Foreach_event вызывает fn для зарегистрированных событий с тем же arg. |
| `flags`, `tv`, `npriorities`, `type`, `clear`, `output` | Flags выбирает режим loop; tv задаёт задержку once/loopexit либо получает cached time. Npriorities задаёт число приоритетов. Type выбирает считаемые события, clear сбрасывает максимум; output — поток отчёта dump_events. |

- [`net\event\base_active_by_fd`](../../docs/core_catalog/bindings/net.lm2#L20913) — Активировать все ожидающие события для заданных `fd` и маски событий.
- [`net\event\base_dispatch`](../../docs/core_catalog/bindings/net.lm2#L20915)
- [`net\event\base_dump_events`](../../docs/core_catalog/bindings/net.lm2#L20916) — Записать понятное человеку описание всех добавленных и активных событий в указанный поток `stdio`.
- [`net\event\base_foreach_event`](../../docs/core_catalog/bindings/net.lm2#L20917) — Обойти все добавленные или активные события цикла и вызвать заданный callback для каждого.
- [`net\event\base_free`](../../docs/core_catalog/bindings/net.lm2#L20918) — Освободить `event_base` и всю связанную с ней память.
- [`net\event\base_free_nofinalize`](../../docs/core_catalog/bindings/net.lm2#L20919) — Освободить базу событий как `event_base_free`, не вызывая финализаторы.
- [`net\event\base_get_features`](../../docs/core_catalog/bindings/net.lm2#L20920)
- [`net\event\base_get_max_events`](../../docs/core_catalog/bindings/net.lm2#L20921) — Получить максимальное число событий в `event_base` согласно флагам.
- [`net\event\base_get_method`](../../docs/core_catalog/bindings/net.lm2#L20922) — Получить используемый Libevent механизм уведомлений ядра о событиях.
- [`net\event\base_get_npriorities`](../../docs/core_catalog/bindings/net.lm2#L20923) — Получить число различных приоритетов событий.
- [`net\event\base_get_num_events`](../../docs/core_catalog/bindings/net.lm2#L20924) — Получить число событий в `event_base` согласно флагам.
- [`net\event\base_get_running_event`](../../docs/core_catalog/bindings/net.lm2#L20925) — При вызове внутри callback события получить это событие.
- [`net\event\base_gettimeofday_cached`](../../docs/core_catalog/bindings/net.lm2#L20926) — Записать текущее время в `tv`: использовать кеш в `base`, если он есть, иначе вызвать `gettimeofday()` или `clock_gettime()`.
- [`net\event\base_got_break`](../../docs/core_catalog/bindings/net.lm2#L20927) — Проверить, запрошено ли немедленное прерывание цикла через `event_base_loopbreak()`.
- [`net\event\base_got_exit`](../../docs/core_catalog/bindings/net.lm2#L20928) — Проверить, запрошен ли выход из цикла через `event_base_loopexit()`.
- [`net\event\base_loop`](../../docs/core_catalog/bindings/net.lm2#L20930) — Дождаться активных событий и выполнить их callback.
- [`net\event\base_loopbreak`](../../docs/core_catalog/bindings/net.lm2#L20931) — Немедленно прервать активный `event_base_loop()`.
- [`net\event\base_loopcontinue`](../../docs/core_catalog/bindings/net.lm2#L20932) — Потребовать от активного `event_base_loop()` немедленно проверить новые события.
- [`net\event\base_loopexit`](../../docs/core_catalog/bindings/net.lm2#L20933) — Выйти из цикла событий через указанное время.
- [`net\event\base_new`](../../docs/core_catalog/bindings/net.lm2#L20934) — Создать `event_base` для работы с Libevent.
- [`net\event\base_new_with_config`](../../docs/core_catalog/bindings/net.lm2#L20935) — Инициализировать API событий.
- [`net\event\base_once`](../../docs/core_catalog/bindings/net.lm2#L20936) — Запланировать однократное событие.
- [`net\event\base_priority_init`](../../docs/core_catalog/bindings/net.lm2#L20937) — Задать число различных приоритетов событий.
- [`net\event\base_set`](../../docs/core_catalog/bindings/net.lm2#L20938) — Связать событие с другой базой событий.
- [`net\event\base_update_cache_time`](../../docs/core_catalog/bindings/net.lm2#L20939) — Обновить `cached_tv` в `base` текущим временем.

### Ошибки и возможности

Код и текст ошибки описывают исход операции; сведения о возможностях помогают выбрать поддерживаемую форму.

| Аргументы | Назначение и применение |
| --- | --- |
| `evbuf`, `buf`, `src`, `dst`, `tag`, `need_tag`, `ptag` | Marshal добавляет запись с tag в evbuf/buf. Unmarshal читает src/evbuf, проверяет need_tag либо возвращает ptag и переносит payload в dst. |
| `data`, `len`, `number`, `integer`, `string`, `pinteger`, `pstring`, `plength` | Marshal читает data/number/integer/string; unmarshal записывает data/pinteger/pstring. Len — число байтов. Plength получает длину записи либо payload для соответствующего запроса. |
| `base`, `cbs`, `id_fn` | Base — цикл, который делают доступным для межпоточных уведомлений. Cbs задаёт callbacks locks/conditions; id_fn возвращает ID текущего потока. |
| `str1`, `str2`, `n`, `s`, `endptr` | Strcasecmp/strncasecmp сравнивает строки без учёта ASCII-регистра, n ограничивает длину. Strtoll читает число из s и возвращает позицию окончания через endptr; base у него задаёт систему счисления. |
| `date`, `datelen`, `tm`, `err`, `buflen`, `format`, `varargs`, `ap` | Date получает RFC1123-текст времени tm в пределах datelen байтов. Snprintf/vsnprintf форматирует текст в buf ёмкостью buflen; format и аргументы задают содержимое. Err — код ошибки resolver. |

- [`net\event\evtag_consume`](../../docs/core_catalog/bindings/net.lm2#L21276)
- [`net\event\evtag_encode_int`](../../docs/core_catalog/bindings/net.lm2#L21277) — Закодировать целое и записать его в `evbuffer`.
- [`net\event\evtag_encode_int64`](../../docs/core_catalog/bindings/net.lm2#L21278)
- [`net\event\evtag_init`](../../docs/core_catalog/bindings/net.lm2#L21279)
- [`net\event\evtag_marshal`](../../docs/core_catalog/bindings/net.lm2#L21280)
- [`net\event\evtag_marshal_int`](../../docs/core_catalog/bindings/net.lm2#L21282)
- [`net\event\evtag_marshal_int64`](../../docs/core_catalog/bindings/net.lm2#L21283)
- [`net\event\evtag_marshal_string`](../../docs/core_catalog/bindings/net.lm2#L21284)
- [`net\event\evtag_payload_length`](../../docs/core_catalog/bindings/net.lm2#L21286)
- [`net\event\evtag_peek`](../../docs/core_catalog/bindings/net.lm2#L21287)
- [`net\event\evtag_peek_length`](../../docs/core_catalog/bindings/net.lm2#L21288)
- [`net\event\evtag_unmarshal`](../../docs/core_catalog/bindings/net.lm2#L21289)
- [`net\event\evtag_unmarshal_fixed`](../../docs/core_catalog/bindings/net.lm2#L21290)
- [`net\event\evtag_unmarshal_header`](../../docs/core_catalog/bindings/net.lm2#L21291) — Декодировать заголовок и вернуть длину полезной нагрузки.
- [`net\event\evtag_unmarshal_int`](../../docs/core_catalog/bindings/net.lm2#L21292)
- [`net\event\evtag_unmarshal_int64`](../../docs/core_catalog/bindings/net.lm2#L21293)
- [`net\event\evtag_unmarshal_string`](../../docs/core_catalog/bindings/net.lm2#L21294)
- [`net\event\evthread_enable_lock_debugging`](../../docs/core_catalog/bindings/net.lm2#L21296) — Включить отладочные оболочки для текущих callback блокировок.
- [`net\event\evthread_enable_lock_debuging`](../../docs/core_catalog/bindings/net.lm2#L21297)
- [`net\event\evthread_make_base_notifiable`](../../docs/core_catalog/bindings/net.lm2#L21298) — Обеспечить безопасное пробуждение базы событий из другого потока или обработчика сигнала.
- [`net\event\evthread_set_condition_callbacks`](../../docs/core_catalog/bindings/net.lm2#L21299) — Задать функции условных переменных для Libevent.
- [`net\event\evthread_set_id_callback`](../../docs/core_catalog/bindings/net.lm2#L21300) — Задать функцию получения идентификатора потока.
- [`net\event\evthread_set_lock_callbacks`](../../docs/core_catalog/bindings/net.lm2#L21301) — Задать функции блокировок для Libevent.
- [`net\event\evthread_use_pthreads`](../../docs/core_catalog/bindings/net.lm2#L21302) — Настроить Libevent на использование блокировок и идентификаторов потоков Pthreads.
- [`net\event\evthread_use_windows_threads`](../../docs/core_catalog/bindings/net.lm2#L21303) — Настроить Libevent на использование встроенных блокировок и идентификаторов потоков Windows.
- [`net\event\evutil_ascii_strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L21304) — Сравнить строки как `strcasecmp`, используя ASCII независимо от локали.
- [`net\event\evutil_ascii_strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L21305) — Сравнить строки как `strncasecmp`, используя ASCII независимо от локали.
- [`net\event\evutil_date_rfc1123`](../../docs/core_catalog/bindings/net.lm2#L21308) — Отформатировать дату по RFC 1123, используемому в HTTP.
- [`net\event\evutil_gai_strerror`](../../docs/core_catalog/bindings/net.lm2#L21310)
- [`net\event\evutil_snprintf`](../../docs/core_catalog/bindings/net.lm2#L21330) — Переносимый эквивалент `snprintf` с возвращаемым значением по C99.
- [`net\event\evutil_strtoll`](../../docs/core_catalog/bindings/net.lm2#L21335) — Разобрать 64-битное значение из строки.
- [`net\event\evutil_vsnprintf`](../../docs/core_catalog/bindings/net.lm2#L21336) — Переносимый эквивалент `vsnprintf` с возвращаемым значением по правилам `snprintf` в C99.

### Таймеры и время

Таймер планирует обработку после заданного интервала; запросы времени помогают определить следующий шаг.

| Аргументы | Назначение и применение |
| --- | --- |
| `timer`, `flags` | Timer — объект монотонных часов; flags выбирает требуемый способ получения времени. |
| `tv`, `tz` | Gettimeofday записывает текущее время в tv; tz передаётся как NULL. |

- [`net\event\evutil_configure_monotonic_time`](../../docs/core_catalog/bindings/net.lm2#L21307) — Настроить `evutil_monotonic_timer`; допустимы флаги `EV_MONOT_PRECISE` и `EV_MONOT_FALLBACK`.
- [`net\event\evutil_gettimeofday`](../../docs/core_catalog/bindings/net.lm2#L21313)

### Соединение и его состояние

Создание, привязка адреса и connect или listen подготавливают соединение к обмену.

| Аргументы | Назначение и применение |
| --- | --- |
| `af`, `src`, `dst`, `len`, `indexp` | Ntop читает двоичный src и пишет текст в dst ёмкостью len байтов. Pton делает обратное; af выбирает IPv4/IPv6. Pton_scope дополнительно возвращает индекс интерфейса через indexp. |
| `str`, `out`, `outlen`, `sa1`, `sa2`, `include_port` | Parse_sockaddr_port читает str и заполняет out; outlen передаёт ёмкость и возвращает размер адреса. Compare сравнивает sa1/sa2, учитывая порт при include_port. |

- [`net\event\evutil_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L21314) — Переносимый эквивалент `inet_ntop`.
- [`net\event\evutil_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L21315) — Переносимый эквивалент `inet_pton`.
- [`net\event\evutil_inet_pton_scope`](../../docs/core_catalog/bindings/net.lm2#L21316) — Преобразовать адрес как в `inet_pton`, включая разбор областей IPv6.
- [`net\event\evutil_parse_sockaddr_port`](../../docs/core_catalog/bindings/net.lm2#L21325) — Разобрать IPv4- или IPv6-адрес с необязательным портом из строки.
- [`net\event\evutil_sockaddr_cmp`](../../docs/core_catalog/bindings/net.lm2#L21331) — Сравнить два `sockaddr`: вернуть 0 при равенстве, отрицательное значение, если `sa1` предшествует `sa2`, и положительное, если следует за ним.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`dat`, `datlen`, `buf`, `n`, `fname` — Add_bytes подмешивает datlen входных байтов dat. Get_bytes заполняет buf n случайными байтами. Fname задаёт файл источника случайности.

- [`net\event\evutil_secure_rng_add_bytes`](../../docs/core_catalog/bindings/net.lm2#L21326) — Добавить случайные байты в начальное состояние генератора.
- [`net\event\evutil_secure_rng_get_bytes`](../../docs/core_catalog/bindings/net.lm2#L21327) — Создать n байтов криптографически стойких псевдослучайных данных и записать в `buf`.
- [`net\event\evutil_secure_rng_init`](../../docs/core_catalog/bindings/net.lm2#L21328) — При необходимости инициализировать стойкий генератор случайных чисел; вернуть 0 при успехе или -1 при ошибке.
- [`net\event\evutil_secure_rng_set_urandom_device_file`](../../docs/core_catalog/bindings/net.lm2#L21329) — Задать файл вместо `/dev/urandom` для инициализации стойкого генератора псевдослучайных чисел.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
