# Сетевые события

Сетевые события — библиотеки Apache APR и Libevent.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\event`.

Цикл событий ожидает готовности сокетов, таймеров и сигналов и вызывает назначенные обработчики. База событий удерживает регистрации; приложение добавляет события, запускает цикл и удаляет регистрации перед освобождением их данных.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Цикл событий и регистрация обработчиков](net-event--loop.ru.md) | 134 |
| [Буферы и потоковый ввод-вывод](net-event--buffers.ru.md) | 123 |
| [Разрешение имён](net-event--dns.ru.md) | 61 |
| [HTTP-серверы и запросы](net-event--http.ru.md) | 107 |

## Содержание

- [Приём соединений](#purpose-listeners)
- [Таймеры и время ожидания](#purpose-timers)
- [Сигналы](#purpose-signals)
- [Удалённые вызовы RPC](#purpose-rpc)

<a id="purpose-listeners"></a>
## Приём соединений

Listener следит за входящими подключениями и передаёт принятое соединение обработчику.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`lev` — listener. `cb` и `arg` задают callback нового соединения и его user data; `errorcb` обрабатывает ошибку listener. Enable/disable получает только lev.

- [`net\event\evconnlistener_disable`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5746) — Остановить приём соединений в `evconnlistener`.
- [`net\event\evconnlistener_enable`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5758) — Повторно включить отключённый `evconnlistener`.
- [`net\event\evconnlistener_set_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5841) — Заменить callback слушателя на `cb`, а его `user_data` — на `arg`.
- [`net\event\evconnlistener_set_error_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5855) — Задать callback ошибок `evconnlistener`.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`lev` — освобождаемый listener. `sock` — закрываемый сокет либо сокет, для которого включают закрытие при exec.

- [`net\event\evconnlistener_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5770) — Отключить и освободить `evconnlistener`.
- [`net\event\evutil_closesocket`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9525) — Закрыть сокет, полученный из `socket()` или `accept()`, необходимым платформенным вызовом.
- [`net\event\evutil_make_socket_closeonexec`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9709) — Настроить закрытие сокета после успешного выполнения одной из функций `exec*()` средствами платформы.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`lev` выбирает listener для запроса его event base или сокета; `sock` — сокет, чей код ошибки требуется.

- [`net\event\evconnlistener_get_base`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5782)
- [`net\event\evconnlistener_get_fd`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5794)
- [`net\event\evutil_socket_geterror`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9861)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`base` обслуживает listener; `cb` получает соединения и `ptr` user data. New принимает готовый `fd`, new_bind — `sa` с размером `socklen`. `flags` и `backlog` задают режим и очередь подключения.

- [`net\event\evconnlistener_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5806) — Создать `evconnlistener` для прослушивания входящих TCP-соединений на указанном файловом дескрипторе.
- [`net\event\evconnlistener_new_bind`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5823) — Создать `evconnlistener` для прослушивания входящих TCP-соединений на указанном адресе.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `sock`, `errcode` | Sock — настраиваемый сокет. Errcode преобразуется в текст ошибки. |
| `d`, `type`, `protocol`, `sv` | Socketpair создаёт пару сокетов семейства d, вида type и протокола protocol; sv получает два дескриптора. |

- [`net\event\evutil_make_listen_socket_ipv6only`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9673) — Задать сокету режим привязки только IPv6, чтобы слушатель работал только с IPv6.
- [`net\event\evutil_make_listen_socket_reuseable`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9685) — Разрешить повторное использование прослушивающего сокета средствами платформы.
- [`net\event\evutil_make_listen_socket_reuseable_port`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9697) — Разрешить повторное использование прослушиваемого порта средствами платформы.
- [`net\event\evutil_make_socket_nonblocking`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9721) — Перевести сокет в неблокирующий режим средствами платформы.
- [`net\event\evutil_make_tcp_listen_socket_deferred`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9733) — По возможности настроить TCP-слушатель так, чтобы `accept()` откладывался до появления данных для чтения.
- [`net\event\evutil_socket_error_to_string`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9849) — Преобразовать ошибку сокета в строку.
- [`net\event\evutil_socketpair`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9873) — Создать два соединённых друг с другом сокета.

<a id="purpose-timers"></a>
## Таймеры и время ожидания

Срок ожидания определяет следующий вызов обработчика или завершение ожидающей операции.

| Аргументы | Назначение и применение |
| --- | --- |
| `f`, `s`, `for_read` | APR ожидает готовности файла f либо сокета s; for_read выбирает чтение или запись. |
| `base`, `duration`, `ev`, `timer`, `tp` | Base — цикл событий. Duration задаёт общий timeout в timeval; ev выбирает снимаемый таймер. Gettime записывает монотонное время в tp, используя base либо timer. |
| `evbuf`, `tag`, `tv`, `need_tag`, `ptv` | Marshal добавляет tv в evbuf под tag; unmarshal ожидает need_tag и записывает значение времени в ptv. |

- [`net\event\apr_wait_for_io_or_timeout`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12530) — Дождаться операции ввода-вывода или истечения тайм-аута.
- [`net\event\event_base_init_common_timeout`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6801) — Подготовить `event_base` к большому числу тайм-аутов одинаковой длительности.
- [`net\event\event_gettime_monotonic`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7265) — Получить текущее монотонное время из таймера `event_base`.
- [`net\event\event_remove_timer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7384) — Удалить таймер ожидающего события, сохранив само событие.
- [`net\event\evtag_marshal_timeval`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9299)
- [`net\event\evtag_unmarshal_timeval`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9436)
- [`net\event\evutil_gettime_monotonic`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9603) — Получить текущее монотонное время из `evutil_monotonic_timer`, настроенного через `evutil_configure_monotonic_time()`.
- [`net\event\evutil_monotonic_timer_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9745) — Освободить `evutil_monotonic_timer`, созданный через `evutil_monotonic_timer_new()`.
- [`net\event\evutil_monotonic_timer_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9757) — Создать `evutil_monotonic_timer` для `evutil_configure_monotonic_time()` и `evutil_gettime_monotonic()`.

<a id="purpose-signals"></a>
## Сигналы

Регистрация связывает системный сигнал с обработкой внутри цикла событий.

`base` — цикл событий; `sig` — номер сигнала, для которого нужно активировать зарегистрированные события.

- [`net\event\event_base_active_by_signal`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6613) — Активировать все ожидающие сигналы с заданным номером.

<a id="purpose-rpc"></a>
## Удалённые вызовы RPC

Описание запроса связывает данные, сериализацию и обработчики отправки и ответа.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `base`, `vbase`, `pool`, `evcon`, `rpc`, `name`, `rpcname` | Base/vbase обслуживает RPC; pool хранит клиентские HTTP-соединения evcon. Name/rpcname выбирает процедуру, rpc содержит её описание. |
| `ctx`, `req`, `request`, `reply`, `res` | Request/reply — объекты запроса и ответа; ctx/req — управляющий объект вызова. Resume_request продолжает приостановленный вызов с результатом hook res. |
| `hook_type`, `cb`, `callback`, `cb_arg`, `cbarg`, `handle` | Hook_type выбирает этап hook; cb/callback получает событие с cb_arg/cbarg. Remove_hook получает handle, возвращённый add_hook. |
| `key`, `data`, `data_size` | Add_meta сохраняет данные hook под key; find_meta возвращает указатель через data. Data_size задаёт или возвращает их длину в байтах. |
| `req_new`, `req_new_arg`, `req_free`, `req_marshal`, `req_unmarshal`, `rpl_new`, `rpl_new_arg`, `rpl_free`, `rpl_clear`, `rpl_complete`, `rpl_marshal`, `rpl_unmarshal` | Парные req_*/rpl_* callbacks создают, кодируют, разбирают и освобождают объекты запроса/ответа. Req_new_arg/rpl_new_arg передаются их функциям создания; rpl_complete проверяет полноту ответа, rpl_clear очищает его перед разбором. |

- [`net\event\evrpc_add_hook`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8839) — Добавить обработчик в базу или пул RPC.
- [`net\event\evrpc_hook_add_meta`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8890) — Добавить метаданные к запросу.
- [`net\event\evrpc_hook_find_meta`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8905) — Получить ранее прикреплённые метаданные.
- [`net\event\evrpc_make_request`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8944) — Выполнить RPC-запрос на основе переданного контекста.
- [`net\event\evrpc_make_request_ctx`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8956)
- [`net\event\evrpc_pool_add_connection`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8976) — Добавить в пул соединение для отправки RPC.
- [`net\event\evrpc_pool_remove_connection`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9013) — Удалить соединение из пула.
- [`net\event\evrpc_register_generic`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9039)
- [`net\event\evrpc_register_rpc`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9063) — Зарегистрировать RPC на сервере через низкоуровневый интерфейс.
- [`net\event\evrpc_remove_hook`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9078) — Удалить ранее добавленный обработчик.
- [`net\event\evrpc_request_done`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9092) — Завершить ответ сервера на RPC-запрос.
- [`net\event\evrpc_resume_request`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9143) — Возобновить приостановленный запрос.
- [`net\event\evrpc_send_request_generic`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9157)
- [`net\event\evrpc_unregister_rpc`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9177)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`base` — освобождаемый RPC server; `pool` — освобождаемый пул клиентских RPC-соединений.

- [`net\event\evrpc_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8854) — Освободить базу `evrpc`.
- [`net\event\evrpc_pool_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8989) — Освободить пул RPC-соединений.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`req` выбирает RPC-вызов для получения его request/reply. `ctx` выбирает hook для получения HTTP-соединения либо request wrapper для получения pool.

- [`net\event\evrpc_get_reply`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8866)
- [`net\event\evrpc_get_request`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8878) — Получить доступ к запросу и ответу.
- [`net\event\evrpc_hook_get_connection`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8920)
- [`net\event\evrpc_request_get_pool`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9104)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`server` — HTTP server, на котором создают RPC server; `base` — цикл событий нового клиентского RPC pool.

- [`net\event\evrpc_init`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8932) — Создать базу RPC для приёма RPC-запросов.
- [`net\event\evrpc_pool_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9001) — Создать пул RPC-соединений.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `pool`, `timeout_in_secs`, `ctx` | Pool — клиентский пул; timeout_in_secs задаёт timeout запросов в секундах. Set_pool связывает request wrapper ctx с pool. |
| `cb`, `cb_arg` | Cb получает status, request, reply и cb_arg при завершении вызова. |

- [`net\event\evrpc_pool_set_timeout`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9026) — Задать время в секундах, за которое запрос должен завершиться.
- [`net\event\evrpc_request_set_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9116)
- [`net\event\evrpc_request_set_pool`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9130)

[Все группы операторов](../operators.ru.md)
