# Цикл событий и регистрация обработчиков

Цикл событий и регистрация обработчиков — библиотеки Apache APR и Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\event`.

Регистрация связывает источник события, условие готовности и callback. Один цикл может обслуживать много источников; остановка цикла завершает ожидание, а удаление события снимает конкретную регистрацию.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L10863) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L10513) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |

<a id="purpose-loop"></a>
## Цикл событий и регистрация обработчиков

### Ожидание готовности

Регистрация задаёт набор наблюдаемых источников; ожидание возвращает готовые события.

| Аргументы | Назначение и применение |
| --- | --- |
| `aprset`, `numsock`, `nsds` | Poll проверяет numsock элементов aprset; nsds получает число готовых дескрипторов. |
| `pollcb`, `pollset`, `size`, `p`, `flags`, `method`, `descriptor` | Create возвращает pollcb/pollset ёмкостью size элементов, используя pool p. Flags/method выбирает возможности и backend; descriptor задаёт добавляемый или удаляемый дескриптор. |
| `timeout`, `func`, `baton`, `num`, `descriptors` | Timeout — ожидание в микросекундах. Pollcb вызывает func с baton для готовых дескрипторов; pollset_poll возвращает их массив через descriptors и количество через num. |

- [`net\event\poll`](../../docs/core_catalog/bindings/net.lm2#L10536) — Опросить дескрипторы из структуры `poll`.
- [`net\event\poll_method_defname`](../../docs/core_catalog/bindings/net.lm2#L10628)
- [`net\event\pollcb_add`](../../docs/core_catalog/bindings/net.lm2#L10655) — Добавить сокет или файловый дескриптор в `pollcb`.
- [`net\event\pollcb_create`](../../docs/core_catalog/bindings/net.lm2#L10549) — Настроить объект `pollcb`.
- [`net\event\pollcb_create_ex`](../../docs/core_catalog/bindings/net.lm2#L10577) — Настроить объект `pollcb`.
- [`net\event\pollcb_method_name`](../../docs/core_catalog/bindings/net.lm2#L10639)
- [`net\event\pollcb_poll`](../../docs/core_catalog/bindings/net.lm2#L10605) — Ожидать активности дескрипторов в `pollcb`.
- [`net\event\pollcb_remove`](../../docs/core_catalog/bindings/net.lm2#L10660) — Удалить дескриптор из `pollcb`.
- [`net\event\pollcb_wakeup`](../../docs/core_catalog/bindings/net.lm2#L10644) — Прервать заблокированный вызов `apr_pollcb_poll()`.
- [`net\event\pollset_add`](../../docs/core_catalog/bindings/net.lm2#L10691) — Добавить сокет или файловый дескриптор в `pollset`.
- [`net\event\pollset_create`](../../docs/core_catalog/bindings/net.lm2#L10562) — Настроить объект `pollset`.
- [`net\event\pollset_create_ex`](../../docs/core_catalog/bindings/net.lm2#L10591) — Настроить объект `pollset`.
- [`net\event\pollset_destroy`](../../docs/core_catalog/bindings/net.lm2#L10670) — Уничтожить объект `pollset`.
- [`net\event\pollset_method_name`](../../docs/core_catalog/bindings/net.lm2#L10675)
- [`net\event\pollset_poll`](../../docs/core_catalog/bindings/net.lm2#L10522) — Ожидать активности дескрипторов в `pollset`.
- [`net\event\pollset_remove`](../../docs/core_catalog/bindings/net.lm2#L10696) — Удалить дескриптор из `pollset`.
- [`net\event\pollset_wakeup`](../../docs/core_catalog/bindings/net.lm2#L10680) — Прервать заблокированный вызов `apr_pollset_poll()`.

### Регистрация и выполнение событий

Событие связывает источник с обработчиком и базой, в которой оно обслуживается.

| Аргументы | Назначение и применение |
| --- | --- |
| `ev`, `event`, `base`, `fd`, `events`, `callback`, `cb`, `arg` | Ev/event — объект события; base — его цикл, fd — сокет/сигнал, events — условия активации. Callback/cb получает событие с arg; finalize cb вызывается после завершения его обслуживания. |
| `res`, `ncalls`, `timeout`, `tv`, `flags`, `npriorities`, `pri` | Active передаёт callback маску res; ncalls не используется. Add/once/loopexit читает timeout/tv, pending записывает срок в tv. Flags задаёт режим loop/finalize. Npriorities задаёт число приоритетов, pri — приоритет события. |
| `base_out`, `fd_out`, `events_out`, `callback_out`, `arg_out` | Get_assignment возвращает параметры события через эти выходные указатели. |
| `cfg`, `method`, `feature`, `flag`, `cpus`, `max_interval`, `max_callbacks`, `min_priority` | Cfg хранит настройки цикла. Method исключает backend, feature требует возможности, flag включает режим, cpus задаёт подсказку числа CPU. Max_interval/max_callbacks ограничивает пакет обработки для приоритетов начиная с min_priority. |
| `which`, `malloc_fn`, `realloc_fn`, `free_fn` | Which выбирает категории debug logging; callbacks malloc_fn/realloc_fn/free_fn задают управление памятью libevent. |

- [`net\event\active`](../../docs/core_catalog/bindings/net.lm2#L11465)
- [`net\event\add`](../../docs/core_catalog/bindings/net.lm2#L14186) — Добавить событие в набор ожидающих событий.
- [`net\event\assign`](../../docs/core_catalog/bindings/net.lm2#L12616) — Подготовить ранее выделенную структуру события к добавлению.
- [`net\event\config_avoid_method`](../../docs/core_catalog/bindings/net.lm2#L14045) — Добавить в конфигурацию механизм событий, которого следует избегать.
- [`net\event\config_free`](../../docs/core_catalog/bindings/net.lm2#L14029) — Освободить всю память объекта конфигурации событий.
- [`net\event\config_new`](../../docs/core_catalog/bindings/net.lm2#L13224) — Создать объект конфигурации событий.
- [`net\event\config_require_features`](../../docs/core_catalog/bindings/net.lm2#L11136) — Задать требуемую приложением возможность механизма событий.
- [`net\event\config_set_flag`](../../docs/core_catalog/bindings/net.lm2#L11147) — Задать флаги, определяющие инициализируемые части `event_base` и их поведение.
- [`net\event\config_set_max_dispatch_interval`](../../docs/core_catalog/bindings/net.lm2#L12308) — Задать интервал времени или число callback, после которых база событий должна проверять новые события.
- [`net\event\config_set_num_cpus_hint`](../../docs/core_catalog/bindings/net.lm2#L11125) — Задать подсказку о числе CPU в системе.
- [`net\event\debug_unassign`](../../docs/core_catalog/bindings/net.lm2#L13469) — В режиме отладки сообщить Libevent, что событие больше не считается назначенным.
- [`net\event\del`](../../docs/core_catalog/bindings/net.lm2#L13474) — Удалить событие из набора отслеживаемых событий.
- [`net\event\del_block`](../../docs/core_catalog/bindings/net.lm2#L14130) — Удалить событие как `event_del()`, обязательно дождавшись его callback в другом потоке, в том числе при флаге `EV_FINALIZE`.
- [`net\event\del_noblock`](../../docs/core_catalog/bindings/net.lm2#L14135) — Удалить событие как `event_del()`, не ожидая его callback в другом потоке, в том числе без флага `EV_FINALIZE`.
- [`net\event\dispatch`](../../docs/core_catalog/bindings/net.lm2#L15005)
- [`net\event\enable_debug_logging`](../../docs/core_catalog/bindings/net.lm2#L13388) — Включить отладочный журнал с отправкой записей обработчику по умолчанию.
- [`net\event\enable_debug_mode`](../../docs/core_catalog/bindings/net.lm2#L15032) — Включить дополнительные ресурсоёмкие отладочные проверки Libevent.
- [`net\event\finalize`](../../docs/core_catalog/bindings/net.lm2#L13204)
- [`net\event\free`](../../docs/core_catalog/bindings/net.lm2#L13494) — Освободить `struct event *`, возвращённый `event_new()`.
- [`net\event\free_finalize`](../../docs/core_catalog/bindings/net.lm2#L13209)
- [`net\event\get_assignment`](../../docs/core_catalog/bindings/net.lm2#L14323) — Извлечь все аргументы, использованные при создании события.
- [`net\event\get_base`](../../docs/core_catalog/bindings/net.lm2#L14140) — Получить `event_base`, связанную с событием.
- [`net\event\get_callback`](../../docs/core_catalog/bindings/net.lm2#L14145)
- [`net\event\get_callback_arg`](../../docs/core_catalog/bindings/net.lm2#L14150)
- [`net\event\get_events`](../../docs/core_catalog/bindings/net.lm2#L14155)
- [`net\event\get_fd`](../../docs/core_catalog/bindings/net.lm2#L14160) — Получить сокет или сигнал, назначенный событию, либо -1 при отсутствии сокета.
- [`net\event\get_method`](../../docs/core_catalog/bindings/net.lm2#L13249)
- [`net\event\get_priority`](../../docs/core_catalog/bindings/net.lm2#L14165)
- [`net\event\get_struct_event_size`](../../docs/core_catalog/bindings/net.lm2#L15028)
- [`net\event\get_supported_methods`](../../docs/core_catalog/bindings/net.lm2#L13254) — Получить все механизмы уведомлений о событиях, поддерживаемые Libevent.
- [`net\event\get_version`](../../docs/core_catalog/bindings/net.lm2#L13259) — Получить версию Libevent.
- [`net\event\get_version_number`](../../docs/core_catalog/bindings/net.lm2#L13264)
- [`net\event\init`](../../docs/core_catalog/bindings/net.lm2#L13269)
- [`net\event\initialized`](../../docs/core_catalog/bindings/net.lm2#L14170) — Проверить, может ли структура события быть инициализированной.
- [`net\event\loop`](../../docs/core_catalog/bindings/net.lm2#L14987)
- [`net\event\loopbreak`](../../docs/core_catalog/bindings/net.lm2#L15023)
- [`net\event\loopexit`](../../docs/core_catalog/bindings/net.lm2#L13499)
- [`net\event\new`](../../docs/core_catalog/bindings/net.lm2#L12191) — Выделить и настроить новую структуру события, готовую к добавлению.
- [`net\event\once`](../../docs/core_catalog/bindings/net.lm2#L11021)
- [`net\event\pending`](../../docs/core_catalog/bindings/net.lm2#L12976) — Проверить, ожидает ли событие выполнения или запланировано ли оно.
- [`net\event\priority_init`](../../docs/core_catalog/bindings/net.lm2#L14989)
- [`net\event\priority_set`](../../docs/core_catalog/bindings/net.lm2#L11043) — Назначить приоритет событию.
- [`net\event\reinit`](../../docs/core_catalog/bindings/net.lm2#L13600) — Повторно инициализировать базу событий после `fork`.
- [`net\event\self_cbarg`](../../docs/core_catalog/bindings/net.lm2#L13274)
- [`net\event\set`](../../docs/core_catalog/bindings/net.lm2#L12196)
- [`net\event\set_fatal_callback`](../../docs/core_catalog/bindings/net.lm2#L13285) — Переопределить поведение Libevent при неисправимой внутренней ошибке.
- [`net\event\set_log_callback`](../../docs/core_catalog/bindings/net.lm2#L13290) — Перенаправить сообщения журнала Libevent.
- [`net\event\set_mem_functions`](../../docs/core_catalog/bindings/net.lm2#L13332) — Переопределить функции управления памятью Libevent.
- [`net\event\libevent_global_shutdown`](../../docs/core_catalog/bindings/net.lm2#L15042) — Освободить все глобальные ресурсы, выделенные Libevent.

### База и цикл событий

База удерживает регистрации и запускает обработку готовых событий.

| Аргументы | Назначение и применение |
| --- | --- |
| `base`, `event_base`, `eb`, `cfg`, `ev` | Base/event_base/eb — цикл событий; cfg задаёт настройки нового цикла. Set связывает ev с base. |
| `fd`, `events`, `callback`, `arg`, `fn` | Fd/events выбирает событие готовности, callback получает его с arg. Foreach_event вызывает fn для зарегистрированных событий с тем же arg. |
| `flags`, `tv`, `npriorities`, `type`, `clear`, `output` | Flags выбирает режим loop; tv задаёт задержку once/loopexit либо получает cached time. Npriorities задаёт число приоритетов. Type выбирает считаемые события, clear сбрасывает максимум; output — поток отчёта dump_events. |

- [`net\event\base_active_by_fd`](../../docs/core_catalog/bindings/net.lm2#L12160) — Активировать все ожидающие события для заданных `fd` и маски событий.
- [`net\event\base_dispatch`](../../docs/core_catalog/bindings/net.lm2#L13409)
- [`net\event\base_dump_events`](../../docs/core_catalog/bindings/net.lm2#L13510) — Записать понятное человеку описание всех добавленных и активных событий в указанный поток `stdio`.
- [`net\event\base_foreach_event`](../../docs/core_catalog/bindings/net.lm2#L11581) — Обойти все добавленные или активные события цикла и вызвать заданный callback для каждого.
- [`net\event\base_free`](../../docs/core_catalog/bindings/net.lm2#L13414) — Освободить `event_base` и всю связанную с ней память.
- [`net\event\base_free_nofinalize`](../../docs/core_catalog/bindings/net.lm2#L13419) — Освободить базу событий как `event_base_free`, не вызывая финализаторы.
- [`net\event\base_get_features`](../../docs/core_catalog/bindings/net.lm2#L13540)
- [`net\event\base_get_max_events`](../../docs/core_catalog/bindings/net.lm2#L13176) — Получить максимальное число событий в `event_base` согласно флагам.
- [`net\event\base_get_method`](../../docs/core_catalog/bindings/net.lm2#L13424) — Получить используемый Libevent механизм уведомлений ядра о событиях.
- [`net\event\base_get_npriorities`](../../docs/core_catalog/bindings/net.lm2#L14120) — Получить число различных приоритетов событий.
- [`net\event\base_get_num_events`](../../docs/core_catalog/bindings/net.lm2#L13141) — Получить число событий в `event_base` согласно флагам.
- [`net\event\base_get_running_event`](../../docs/core_catalog/bindings/net.lm2#L13545) — При вызове внутри callback события получить это событие.
- [`net\event\base_gettimeofday_cached`](../../docs/core_catalog/bindings/net.lm2#L13722) — Записать текущее время в `tv`: использовать кеш в `base`, если он есть, иначе вызвать `gettimeofday()` или `clock_gettime()`.
- [`net\event\base_got_break`](../../docs/core_catalog/bindings/net.lm2#L13429) — Проверить, запрошено ли немедленное прерывание цикла через `event_base_loopbreak()`.
- [`net\event\base_got_exit`](../../docs/core_catalog/bindings/net.lm2#L13434) — Проверить, запрошен ли выход из цикла через `event_base_loopexit()`.
- [`net\event\base_loop`](../../docs/core_catalog/bindings/net.lm2#L11033) — Дождаться активных событий и выполнить их callback.
- [`net\event\base_loopbreak`](../../docs/core_catalog/bindings/net.lm2#L13439) — Немедленно прервать активный `event_base_loop()`.
- [`net\event\base_loopcontinue`](../../docs/core_catalog/bindings/net.lm2#L13444) — Потребовать от активного `event_base_loop()` немедленно проверить новые события.
- [`net\event\base_loopexit`](../../docs/core_catalog/bindings/net.lm2#L13515) — Выйти из цикла событий через указанное время.
- [`net\event\base_new`](../../docs/core_catalog/bindings/net.lm2#L13219) — Создать `event_base` для работы с Libevent.
- [`net\event\base_new_with_config`](../../docs/core_catalog/bindings/net.lm2#L13449) — Инициализировать API событий.
- [`net\event\base_once`](../../docs/core_catalog/bindings/net.lm2#L12176) — Запланировать однократное событие.
- [`net\event\base_priority_init`](../../docs/core_catalog/bindings/net.lm2#L11038) — Задать число различных приоритетов событий.
- [`net\event\base_set`](../../docs/core_catalog/bindings/net.lm2#L13520) — Связать событие с другой базой событий.
- [`net\event\base_update_cache_time`](../../docs/core_catalog/bindings/net.lm2#L13550) — Обновить `cached_tv` в `base` текущим временем.

### Ошибки и возможности

Код и текст ошибки описывают исход операции; сведения о возможностях помогают выбрать поддерживаемую форму.

| Аргументы | Назначение и применение |
| --- | --- |
| `evbuf`, `buf`, `src`, `dst`, `tag`, `need_tag`, `ptag` | Marshal добавляет запись с tag в evbuf/buf. Unmarshal читает src/evbuf, проверяет need_tag либо возвращает ptag и переносит payload в dst. |
| `data`, `len`, `number`, `integer`, `string`, `pinteger`, `pstring`, `plength` | Marshal читает data/number/integer/string; unmarshal записывает data/pinteger/pstring. Len — число байтов. Plength получает длину записи либо payload для соответствующего запроса. |
| `base`, `cbs`, `id_fn` | Base — цикл, который делают доступным для межпоточных уведомлений. Cbs задаёт callbacks locks/conditions; id_fn возвращает ID текущего потока. |
| `str1`, `str2`, `n`, `s`, `endptr` | Strcasecmp/strncasecmp сравнивает строки без учёта ASCII-регистра, n ограничивает длину. Strtoll читает число из s и возвращает позицию окончания через endptr; base у него задаёт систему счисления. |
| `date`, `datelen`, `tm`, `err`, `buflen`, `format`, `varargs`, `ap` | Date получает RFC1123-текст времени tm в пределах datelen байтов. Snprintf/vsnprintf форматирует текст в buf ёмкостью buflen; format и аргументы задают содержимое. Err — код ошибки resolver. |

- [`net\event\evtag_consume`](../../docs/core_catalog/bindings/net.lm2#L14196)
- [`net\event\evtag_encode_int`](../../docs/core_catalog/bindings/net.lm2#L11828) — Закодировать целое и записать его в `evbuffer`.
- [`net\event\evtag_encode_int64`](../../docs/core_catalog/bindings/net.lm2#L11833)
- [`net\event\evtag_init`](../../docs/core_catalog/bindings/net.lm2#L15036)
- [`net\event\evtag_marshal`](../../docs/core_catalog/bindings/net.lm2#L11981)
- [`net\event\evtag_marshal_int`](../../docs/core_catalog/bindings/net.lm2#L12050)
- [`net\event\evtag_marshal_int64`](../../docs/core_catalog/bindings/net.lm2#L12055)
- [`net\event\evtag_marshal_string`](../../docs/core_catalog/bindings/net.lm2#L12068)
- [`net\event\evtag_payload_length`](../../docs/core_catalog/bindings/net.lm2#L14207)
- [`net\event\evtag_peek`](../../docs/core_catalog/bindings/net.lm2#L14223)
- [`net\event\evtag_peek_length`](../../docs/core_catalog/bindings/net.lm2#L14212)
- [`net\event\evtag_unmarshal`](../../docs/core_catalog/bindings/net.lm2#L14769)
- [`net\event\evtag_unmarshal_fixed`](../../docs/core_catalog/bindings/net.lm2#L11995)
- [`net\event\evtag_unmarshal_header`](../../docs/core_catalog/bindings/net.lm2#L14228) — Декодировать заголовок и вернуть длину полезной нагрузки.
- [`net\event\evtag_unmarshal_int`](../../docs/core_catalog/bindings/net.lm2#L12080)
- [`net\event\evtag_unmarshal_int64`](../../docs/core_catalog/bindings/net.lm2#L12085)
- [`net\event\evtag_unmarshal_string`](../../docs/core_catalog/bindings/net.lm2#L12097)
- [`net\event\evthread_enable_lock_debugging`](../../docs/core_catalog/bindings/net.lm2#L15038) — Включить отладочные оболочки для текущих callback блокировок.
- [`net\event\evthread_enable_lock_debuging`](../../docs/core_catalog/bindings/net.lm2#L15040)
- [`net\event\evthread_make_base_notifiable`](../../docs/core_catalog/bindings/net.lm2#L13595) — Обеспечить безопасное пробуждение базы событий из другого потока или обработчика сигнала.
- [`net\event\evthread_set_condition_callbacks`](../../docs/core_catalog/bindings/net.lm2#L13484) — Задать функции условных переменных для Libevent.
- [`net\event\evthread_set_id_callback`](../../docs/core_catalog/bindings/net.lm2#L13320) — Задать функцию получения идентификатора потока.
- [`net\event\evthread_set_lock_callbacks`](../../docs/core_catalog/bindings/net.lm2#L13489) — Задать функции блокировок для Libevent.
- [`net\event\evthread_use_pthreads`](../../docs/core_catalog/bindings/net.lm2#L15017) — Настроить Libevent на использование блокировок и идентификаторов потоков Pthreads.
- [`net\event\evthread_use_windows_threads`](../../docs/core_catalog/bindings/net.lm2#L15019) — Настроить Libevent на использование встроенных блокировок и идентификаторов потоков Windows.
- [`net\event\evutil_ascii_strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L14790) — Сравнить строки как `strcasecmp`, используя ASCII независимо от локали.
- [`net\event\evutil_ascii_strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L12838) — Сравнить строки как `strncasecmp`, используя ASCII независимо от локали.
- [`net\event\evutil_date_rfc1123`](../../docs/core_catalog/bindings/net.lm2#L13089) — Отформатировать дату по RFC 1123, используемому в HTTP.
- [`net\event\evutil_gai_strerror`](../../docs/core_catalog/bindings/net.lm2#L10874)
- [`net\event\evutil_snprintf`](../../docs/core_catalog/bindings/net.lm2#L13103) — Переносимый эквивалент `snprintf` с возвращаемым значением по C99.
- [`net\event\evutil_strtoll`](../../docs/core_catalog/bindings/net.lm2#L12282) — Разобрать 64-битное значение из строки.
- [`net\event\evutil_vsnprintf`](../../docs/core_catalog/bindings/net.lm2#L13117) — Переносимый эквивалент `vsnprintf` с возвращаемым значением по правилам `snprintf` в C99.

### Таймеры и время

Таймер планирует обработку после заданного интервала; запросы времени помогают определить следующий шаг.

| Аргументы | Назначение и применение |
| --- | --- |
| `timer`, `flags` | Timer — объект монотонных часов; flags выбирает требуемый способ получения времени. |
| `tv`, `tz` | Gettimeofday записывает текущее время в tv; tz передаётся как NULL. |

- [`net\event\evutil_configure_monotonic_time`](../../docs/core_catalog/bindings/net.lm2#L11268) — Настроить `evutil_monotonic_timer`; допустимы флаги `EV_MONOT_PRECISE` и `EV_MONOT_FALLBACK`.
- [`net\event\evutil_gettimeofday`](../../docs/core_catalog/bindings/net.lm2#L14834)

### Соединение и его состояние

Создание, привязка адреса и connect или listen подготавливают соединение к обмену.

| Аргументы | Назначение и применение |
| --- | --- |
| `af`, `src`, `dst`, `len`, `indexp` | Ntop читает двоичный src и пишет текст в dst ёмкостью len байтов. Pton делает обратное; af выбирает IPv4/IPv6. Pton_scope дополнительно возвращает индекс интерфейса через indexp. |
| `str`, `out`, `outlen`, `sa1`, `sa2`, `include_port` | Parse_sockaddr_port читает str и заполняет out; outlen передаёт ёмкость и возвращает размер адреса. Compare сравнивает sa1/sa2, учитывая порт при include_port. |

- [`net\event\evutil_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L10965) — Переносимый эквивалент `inet_ntop`.
- [`net\event\evutil_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L10937) — Переносимый эквивалент `inet_pton`.
- [`net\event\evutil_inet_pton_scope`](../../docs/core_catalog/bindings/net.lm2#L10951) — Преобразовать адрес как в `inet_pton`, включая разбор областей IPv6.
- [`net\event\evutil_parse_sockaddr_port`](../../docs/core_catalog/bindings/net.lm2#L14802) — Разобрать IPv4- или IPv6-адрес с необязательным портом из строки.
- [`net\event\evutil_sockaddr_cmp`](../../docs/core_catalog/bindings/net.lm2#L12294) — Сравнить два `sockaddr`: вернуть 0 при равенстве, отрицательное значение, если `sa1` предшествует `sa2`, и положительное, если следует за ним.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`dat`, `datlen`, `buf`, `n`, `fname` — Add_bytes подмешивает datlen входных байтов dat. Get_bytes заполняет buf n случайными байтами. Fname задаёт файл источника случайности.

- [`net\event\evutil_secure_rng_add_bytes`](../../docs/core_catalog/bindings/net.lm2#L13076) — Добавить случайные байты в начальное состояние генератора.
- [`net\event\evutil_secure_rng_get_bytes`](../../docs/core_catalog/bindings/net.lm2#L13065) — Создать n байтов криптографически стойких псевдослучайных данных и записать в `buf`.
- [`net\event\evutil_secure_rng_init`](../../docs/core_catalog/bindings/net.lm2#L15021) — При необходимости инициализировать стойкий генератор случайных чисел; вернуть 0 при успехе или -1 при ошибке.
- [`net\event\evutil_secure_rng_set_urandom_device_file`](../../docs/core_catalog/bindings/net.lm2#L14333) — Задать файл вместо `/dev/urandom` для инициализации стойкого генератора псевдослучайных чисел.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
