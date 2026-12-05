# Цикл событий и регистрация обработчиков

Цикл событий и регистрация обработчиков — библиотеки Apache APR и Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\event`.

Регистрация связывает источник события, условие готовности и callback. Один цикл может обслуживать много источников; остановка цикла завершает ожидание, а удаление события снимает конкретную регистрацию.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |

<a id="purpose-loop"></a>
## Цикл событий и регистрация обработчиков

### Ожидание готовности

Регистрация задаёт набор наблюдаемых источников; ожидание возвращает готовые события.

| Аргументы | Назначение и применение |
| --- | --- |
| `aprset`, `numsock`, `nsds` | Poll проверяет numsock элементов aprset; nsds получает число готовых дескрипторов. |
| `pollcb`, `pollset`, `size`, `p`, `flags`, `method`, `descriptor` | Create возвращает pollcb/pollset ёмкостью size элементов, используя pool p. Flags/method выбирает возможности и backend; descriptor задаёт добавляемый или удаляемый дескриптор. |
| `timeout`, `func`, `baton`, `num`, `descriptors` | Timeout — ожидание в микросекундах. Pollcb вызывает func с baton для готовых дескрипторов; pollset_poll возвращает их массив через descriptors и количество через num. |

- [`net\event\apr_poll`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8718) — Опросить дескрипторы из структуры `poll`.
- [`net\event\apr_poll_method_defname`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8733)
- [`net\event\apr_pollcb_add`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8744) — Добавить сокет или файловый дескриптор в `pollcb`.
- [`net\event\apr_pollcb_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8757) — Настроить объект `pollcb`.
- [`net\event\apr_pollcb_create_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8772) — Настроить объект `pollcb`.
- [`net\event\apr_pollcb_method_name`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8788)
- [`net\event\apr_pollcb_poll`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8800) — Ожидать активности дескрипторов в `pollcb`.
- [`net\event\apr_pollcb_remove`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8815) — Удалить дескриптор из `pollcb`.
- [`net\event\apr_pollcb_wakeup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8828) — Прервать заблокированный вызов `apr_pollcb_poll()`.
- [`net\event\apr_pollset_add`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8840) — Добавить сокет или файловый дескриптор в `pollset`.
- [`net\event\apr_pollset_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8853) — Настроить объект `pollset`.
- [`net\event\apr_pollset_create_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8868) — Настроить объект `pollset`.
- [`net\event\apr_pollset_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8884) — Уничтожить объект `pollset`.
- [`net\event\apr_pollset_method_name`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8896)
- [`net\event\apr_pollset_poll`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8908) — Ожидать активности дескрипторов в `pollset`.
- [`net\event\apr_pollset_remove`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8923) — Удалить дескриптор из `pollset`.
- [`net\event\apr_pollset_wakeup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8936) — Прервать заблокированный вызов `apr_pollset_poll()`.

### Регистрация и выполнение событий

Событие связывает источник с обработчиком и базой, в которой оно обслуживается.

| Аргументы | Назначение и применение |
| --- | --- |
| `ev`, `event`, `base`, `fd`, `events`, `callback`, `cb`, `arg` | Ev/event — объект события; base — его цикл, fd — сокет/сигнал, events — условия активации. Callback/cb получает событие с arg; finalize cb вызывается после завершения его обслуживания. |
| `res`, `ncalls`, `timeout`, `tv`, `flags`, `npriorities`, `pri` | Active передаёт callback маску res; ncalls не используется. Add/once/loopexit читает timeout/tv, pending записывает срок в tv. Flags задаёт режим loop/finalize. Npriorities задаёт число приоритетов, pri — приоритет события. |
| `base_out`, `fd_out`, `events_out`, `callback_out`, `arg_out` | Get_assignment возвращает параметры события через эти выходные указатели. |
| `cfg`, `method`, `feature`, `flag`, `cpus`, `max_interval`, `max_callbacks`, `min_priority` | Cfg хранит настройки цикла. Method исключает backend, feature требует возможности, flag включает режим, cpus задаёт подсказку числа CPU. Max_interval/max_callbacks ограничивает пакет обработки для приоритетов начиная с min_priority. |
| `which`, `malloc_fn`, `realloc_fn`, `free_fn` | Which выбирает категории debug logging; callbacks malloc_fn/realloc_fn/free_fn задают управление памятью libevent. |

- [`net\event\event_active`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6555)
- [`net\event\event_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6569) — Добавить событие в набор ожидающих событий.
- [`net\event\event_assign`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6582) — Подготовить ранее выделенную структуру события к добавлению.
- [`net\event\event_config_avoid_method`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6942) — Добавить в конфигурацию механизм событий, которого следует избегать.
- [`net\event\event_config_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6955) — Освободить всю память объекта конфигурации событий.
- [`net\event\event_config_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6967) — Создать объект конфигурации событий.
- [`net\event\event_config_require_features`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6978) — Задать требуемую приложением возможность механизма событий.
- [`net\event\event_config_set_flag`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6991) — Задать флаги, определяющие инициализируемые части `event_base` и их поведение.
- [`net\event\event_config_set_max_dispatch_interval`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7004) — Задать интервал времени или число callback, после которых база событий должна проверять новые события.
- [`net\event\event_config_set_num_cpus_hint`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7019) — Задать подсказку о числе CPU в системе.
- [`net\event\event_debug_unassign`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7032) — В режиме отладки сообщить Libevent, что событие больше не считается назначенным.
- [`net\event\event_del`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7044) — Удалить событие из набора отслеживаемых событий.
- [`net\event\event_del_block`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7056) — Удалить событие как `event_del()`, обязательно дождавшись его callback в другом потоке, в том числе при флаге `EV_FINALIZE`.
- [`net\event\event_del_noblock`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7068) — Удалить событие как `event_del()`, не ожидая его callback в другом потоке, в том числе без флага `EV_FINALIZE`.
- [`net\event\event_dispatch`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4024)
- [`net\event\event_enable_debug_logging`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7080) — Включить отладочный журнал с отправкой записей обработчику по умолчанию.
- [`net\event\event_enable_debug_mode`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4030) — Включить дополнительные ресурсоёмкие отладочные проверки Libevent.
- [`net\event\event_finalize`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7092)
- [`net\event\event_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7106) — Освободить `struct event *`, возвращённый `event_new()`.
- [`net\event\event_free_finalize`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7118)
- [`net\event\event_get_assignment`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7132) — Извлечь все аргументы, использованные при создании события.
- [`net\event\event_get_base`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7149) — Получить `event_base`, связанную с событием.
- [`net\event\event_get_callback`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7161)
- [`net\event\event_get_callback_arg`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7173)
- [`net\event\event_get_events`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7185)
- [`net\event\event_get_fd`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7197) — Получить сокет или сигнал, назначенный событию, либо -1 при отсутствии сокета.
- [`net\event\event_get_method`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7209)
- [`net\event\event_get_priority`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7220)
- [`net\event\event_get_struct_event_size`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4035)
- [`net\event\event_get_supported_methods`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7232) — Получить все механизмы уведомлений о событиях, поддерживаемые Libevent.
- [`net\event\event_get_version`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7243) — Получить версию Libevent.
- [`net\event\event_get_version_number`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7254)
- [`net\event\event_init`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7278)
- [`net\event\event_initialized`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7289) — Проверить, может ли структура события быть инициализированной.
- [`net\event\event_loop`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4041)
- [`net\event\event_loopbreak`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4049)
- [`net\event\event_loopexit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7301)
- [`net\event\event_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7313) — Выделить и настроить новую структуру события, готовую к добавлению.
- [`net\event\event_once`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7329)
- [`net\event\event_pending`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7345) — Проверить, ожидает ли событие выполнения или запланировано ли оно.
- [`net\event\event_priority_init`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4055)
- [`net\event\event_priority_set`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7359) — Назначить приоритет событию.
- [`net\event\event_reinit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7372) — Повторно инициализировать базу событий после `fork`.
- [`net\event\event_self_cbarg`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7396)
- [`net\event\event_set`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7407)
- [`net\event\event_set_fatal_callback`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7423) — Переопределить поведение Libevent при неисправимой внутренней ошибке.
- [`net\event\event_set_log_callback`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7435) — Перенаправить сообщения журнала Libevent.
- [`net\event\event_set_mem_functions`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7447) — Переопределить функции управления памятью Libevent.
- [`net\event\libevent_global_shutdown`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4096) — Освободить все глобальные ресурсы, выделенные Libevent.

### База и цикл событий

База удерживает регистрации и запускает обработку готовых событий.

| Аргументы | Назначение и применение |
| --- | --- |
| `base`, `event_base`, `eb`, `cfg`, `ev` | Base/event_base/eb — цикл событий; cfg задаёт настройки нового цикла. Set связывает ev с base. |
| `fd`, `events`, `callback`, `arg`, `fn` | Fd/events выбирает событие готовности, callback получает его с arg. Foreach_event вызывает fn для зарегистрированных событий с тем же arg. |
| `flags`, `tv`, `npriorities`, `type`, `clear`, `output` | Flags выбирает режим loop; tv задаёт задержку once/loopexit либо получает cached time. Npriorities задаёт число приоритетов. Type выбирает считаемые события, clear сбрасывает максимум; output — поток отчёта dump_events. |

- [`net\event\event_base_active_by_fd`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6599) — Активировать все ожидающие события для заданных `fd` и маски событий.
- [`net\event\event_base_dispatch`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6626)
- [`net\event\event_base_dump_events`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6638) — Записать понятное человеку описание всех добавленных и активных событий в указанный поток `stdio`.
- [`net\event\event_base_foreach_event`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6651) — Обойти все добавленные или активные события цикла и вызвать заданный callback для каждого.
- [`net\event\event_base_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6665) — Освободить `event_base` и всю связанную с ней память.
- [`net\event\event_base_free_nofinalize`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6677) — Освободить базу событий как `event_base_free`, не вызывая финализаторы.
- [`net\event\event_base_get_features`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6689)
- [`net\event\event_base_get_max_events`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6701) — Получить максимальное число событий в `event_base` согласно флагам.
- [`net\event\event_base_get_method`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6715) — Получить используемый Libevent механизм уведомлений ядра о событиях.
- [`net\event\event_base_get_npriorities`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6727) — Получить число различных приоритетов событий.
- [`net\event\event_base_get_num_events`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6739) — Получить число событий в `event_base` согласно флагам.
- [`net\event\event_base_get_running_event`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6752) — При вызове внутри callback события получить это событие.
- [`net\event\event_base_gettimeofday_cached`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6764) — Записать текущее время в `tv`: использовать кеш в `base`, если он есть, иначе вызвать `gettimeofday()` или `clock_gettime()`.
- [`net\event\event_base_got_break`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6777) — Проверить, запрошено ли немедленное прерывание цикла через `event_base_loopbreak()`.
- [`net\event\event_base_got_exit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6789) — Проверить, запрошен ли выход из цикла через `event_base_loopexit()`.
- [`net\event\event_base_loop`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6814) — Дождаться активных событий и выполнить их callback.
- [`net\event\event_base_loopbreak`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6827) — Немедленно прервать активный `event_base_loop()`.
- [`net\event\event_base_loopcontinue`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6839) — Потребовать от активного `event_base_loop()` немедленно проверить новые события.
- [`net\event\event_base_loopexit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6851) — Выйти из цикла событий через указанное время.
- [`net\event\event_base_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6864) — Создать `event_base` для работы с Libevent.
- [`net\event\event_base_new_with_config`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6875) — Инициализировать API событий.
- [`net\event\event_base_once`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6887) — Запланировать однократное событие.
- [`net\event\event_base_priority_init`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6904) — Задать число различных приоритетов событий.
- [`net\event\event_base_set`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6917) — Связать событие с другой базой событий.
- [`net\event\event_base_update_cache_time`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6930) — Обновить `cached_tv` в `base` текущим временем.

### Ошибки и возможности

Код и текст ошибки описывают исход операции; сведения о возможностях помогают выбрать поддерживаемую форму.

| Аргументы | Назначение и применение |
| --- | --- |
| `evbuf`, `buf`, `src`, `dst`, `tag`, `need_tag`, `ptag` | Marshal добавляет запись с tag в evbuf/buf. Unmarshal читает src/evbuf, проверяет need_tag либо возвращает ptag и переносит payload в dst. |
| `data`, `len`, `number`, `integer`, `string`, `pinteger`, `pstring`, `plength` | Marshal читает data/number/integer/string; unmarshal записывает data/pinteger/pstring. Len — число байтов. Plength получает длину записи либо payload для соответствующего запроса. |
| `base`, `cbs`, `id_fn` | Base — цикл, который делают доступным для межпоточных уведомлений. Cbs задаёт callbacks locks/conditions; id_fn возвращает ID текущего потока. |
| `str1`, `str2`, `n`, `s`, `endptr` | Strcasecmp/strncasecmp сравнивает строки без учёта ASCII-регистра, n ограничивает длину. Strtoll читает число из s и возвращает позицию окончания через endptr; base у него задаёт систему счисления. |
| `date`, `datelen`, `tm`, `err`, `buflen`, `format`, `varargs`, `ap` | Date получает RFC1123-текст времени tm в пределах datelen байтов. Snprintf/vsnprintf форматирует текст в buf ёмкостью buflen; format и аргументы задают содержимое. Err — код ошибки resolver. |

- [`net\event\evtag_consume`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9190)
- [`net\event\evtag_encode_int`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9202) — Закодировать целое и записать его в `evbuffer`.
- [`net\event\evtag_encode_int64`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9215)
- [`net\event\evtag_init`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4063)
- [`net\event\evtag_marshal`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9228)
- [`net\event\evtag_marshal_int`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9257)
- [`net\event\evtag_marshal_int64`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9271)
- [`net\event\evtag_marshal_string`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9285)
- [`net\event\evtag_payload_length`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9313)
- [`net\event\evtag_peek`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9326)
- [`net\event\evtag_peek_length`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9339)
- [`net\event\evtag_unmarshal`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9352)
- [`net\event\evtag_unmarshal_fixed`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9366)
- [`net\event\evtag_unmarshal_header`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9381) — Декодировать заголовок и вернуть длину полезной нагрузки.
- [`net\event\evtag_unmarshal_int`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9394)
- [`net\event\evtag_unmarshal_int64`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9408)
- [`net\event\evtag_unmarshal_string`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9422)
- [`net\event\evthread_enable_lock_debugging`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4068) — Включить отладочные оболочки для текущих callback блокировок.
- [`net\event\evthread_enable_lock_debuging`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4073)
- [`net\event\evthread_make_base_notifiable`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9450) — Обеспечить безопасное пробуждение базы событий из другого потока или обработчика сигнала.
- [`net\event\evthread_set_condition_callbacks`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9462) — Задать функции условных переменных для Libevent.
- [`net\event\evthread_set_id_callback`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9474) — Задать функцию получения идентификатора потока.
- [`net\event\evthread_set_lock_callbacks`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9486) — Задать функции блокировок для Libevent.
- [`net\event\evthread_use_pthreads`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4078) — Настроить Libevent на использование блокировок и идентификаторов потоков Pthreads.
- [`net\event\evthread_use_windows_threads`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4084) — Настроить Libevent на использование встроенных блокировок и идентификаторов потоков Windows.
- [`net\event\evutil_ascii_strcasecmp`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9498) — Сравнить строки как `strcasecmp`, используя ASCII независимо от локали.
- [`net\event\evutil_ascii_strncasecmp`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9511) — Сравнить строки как `strncasecmp`, используя ASCII независимо от локали.
- [`net\event\evutil_date_rfc1123`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9550) — Отформатировать дату по RFC 1123, используемому в HTTP.
- [`net\event\evutil_gai_strerror`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9576)
- [`net\event\evutil_snprintf`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9820) — Переносимый эквивалент `snprintf` с возвращаемым значением по C99.
- [`net\event\evutil_strtoll`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9888) — Разобрать 64-битное значение из строки.
- [`net\event\evutil_vsnprintf`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9902) — Переносимый эквивалент `vsnprintf` с возвращаемым значением по правилам `snprintf` в C99.

### Таймеры и время

Таймер планирует обработку после заданного интервала; запросы времени помогают определить следующий шаг.

| Аргументы | Назначение и применение |
| --- | --- |
| `timer`, `flags` | Timer — объект монотонных часов; flags выбирает требуемый способ получения времени. |
| `tv`, `tz` | Gettimeofday записывает текущее время в tv; tz передаётся как NULL. |

- [`net\event\evutil_configure_monotonic_time`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9537) — Настроить `evutil_monotonic_timer`; допустимы флаги `EV_MONOT_PRECISE` и `EV_MONOT_FALLBACK`.
- [`net\event\evutil_gettimeofday`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9616)

### Соединение и его состояние

Создание, привязка адреса и connect или listen подготавливают соединение к обмену.

| Аргументы | Назначение и применение |
| --- | --- |
| `af`, `src`, `dst`, `len`, `indexp` | Ntop читает двоичный src и пишет текст в dst ёмкостью len байтов. Pton делает обратное; af выбирает IPv4/IPv6. Pton_scope дополнительно возвращает индекс интерфейса через indexp. |
| `str`, `out`, `outlen`, `sa1`, `sa2`, `include_port` | Parse_sockaddr_port читает str и заполняет out; outlen передаёт ёмкость и возвращает размер адреса. Compare сравнивает sa1/sa2, учитывая порт при include_port. |

- [`net\event\evutil_inet_ntop`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9629) — Переносимый эквивалент `inet_ntop`.
- [`net\event\evutil_inet_pton`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9644) — Переносимый эквивалент `inet_pton`.
- [`net\event\evutil_inet_pton_scope`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9658) — Преобразовать адрес как в `inet_pton`, включая разбор областей IPv6.
- [`net\event\evutil_parse_sockaddr_port`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9768) — Разобрать IPv4- или IPv6-адрес с необязательным портом из строки.
- [`net\event\evutil_sockaddr_cmp`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9835) — Сравнить два `sockaddr`: вернуть 0 при равенстве, отрицательное значение, если `sa1` предшествует `sa2`, и положительное, если следует за ним.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`dat`, `datlen`, `buf`, `n`, `fname` — Add_bytes подмешивает datlen входных байтов dat. Get_bytes заполняет buf n случайными байтами. Fname задаёт файл источника случайности.

- [`net\event\evutil_secure_rng_add_bytes`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9782) — Добавить случайные байты в начальное состояние генератора.
- [`net\event\evutil_secure_rng_get_bytes`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9795) — Создать n байтов криптографически стойких псевдослучайных данных и записать в `buf`.
- [`net\event\evutil_secure_rng_init`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4090) — При необходимости инициализировать стойкий генератор случайных чисел; вернуть 0 при успехе или -1 при ошибке.
- [`net\event\evutil_secure_rng_set_urandom_device_file`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9808) — Задать файл вместо `/dev/urandom` для инициализации стойкого генератора псевдослучайных чисел.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
