# Разрешение имён

Разрешение имён — библиотека Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\event`.

Асинхронный resolver связывают с базой событий, задают серверы DNS и отправляют запрос. Результат приходит в callback; отмена запроса и освобождение resolver завершают соответствующие ресурсы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |

<a id="purpose-dns"></a>
## Разрешение имён

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `base`, `event_base`, `bev`, `initialize_nameservers`, `fail_requests` | Base — resolver libevent, event_base обслуживает его события. Initialize_nameservers выбирает загрузку системных серверов; fail_requests — уведомление незавершённых запросов при освобождении. Bev выбирает соединение для запроса DNS-ошибки. |
| `idx`, `sa`, `len`, `address`, `ip_as_string` | Add читает адрес DNS-сервера; get_nameserver_addr записывает адрес сервера idx в sa ёмкостью len байтов. Address — двоичный IPv4, ip_as_string — текстовый адрес. |
| `hosts_fname`, `filename`, `flags`, `domain`, `ndots`, `option`, `val` | Hosts_fname/filename выбирает hosts/resolv.conf. Domain дополняет список поиска; ndots задаёт порог точек для поиска. Option/val задаёт настройку; flags выбирает читаемые разделы конфигурации. |
| `fn`, `port`, `ai`, `err` | Fn задаёт callback журнала, генерации байтов или ID запроса — по setter. Port/ai — освобождаемый DNS server port либо addrinfo; err преобразуется в сообщение. |

- [`net\event\bufferevent_socket_get_dns_error`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4902)
- [`net\event\evdns_base_clear_host_addresses`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5899) — Удалить все записи hosts, загруженные в `event_base` через `evdns_base_load_hosts` или `event_base_resolv_conf_parse`.
- [`net\event\evdns_base_clear_nameservers_and_suspend`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5911) — Удалить все настроенные серверы имён и приостановить ожидающие запросы разрешения.
- [`net\event\evdns_base_config_windows_nameservers`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5923) — Получить сведения о серверах имён через Windows API.
- [`net\event\evdns_base_count_nameservers`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5935) — Получить число настроенных серверов имён.
- [`net\event\evdns_base_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5947) — Остановить асинхронное разрешение DNS-имён и завершить все активные запросы.
- [`net\event\evdns_base_get_nameserver_addr`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5960) — Получить адрес настроенного сервера имён с индексом `idx`.
- [`net\event\evdns_base_load_hosts`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5975) — Загрузить файл формата `/etc/hosts` из `hosts_fname` в `base`.
- [`net\event\evdns_base_nameserver_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5988)
- [`net\event\evdns_base_nameserver_ip_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6001) — Добавить сервер имён по строковому адресу.
- [`net\event\evdns_base_nameserver_sockaddr_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6014) — Добавить сервер имён по `sockaddr`.
- [`net\event\evdns_base_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6029) — Инициализировать библиотеку асинхронного DNS.
- [`net\event\evdns_base_resolv_conf_parse`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6042) — Разобрать файл `resolv.conf`.
- [`net\event\evdns_base_resume`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6120) — Возобновить обычную работу и приостановленные запросы разрешения.
- [`net\event\evdns_base_search_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6132) — Добавить домен в список доменов поиска.
- [`net\event\evdns_base_search_clear`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6145) — Очистить список доменов поиска.
- [`net\event\evdns_base_search_ndots_set`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6157) — Задать параметр поиска `ndots`.
- [`net\event\evdns_base_set_option`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6170) — Задать значение параметра конфигурации.
- [`net\event\evdns_clear_nameservers_and_suspend`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L3975)
- [`net\event\evdns_close_server_port`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6197) — Закрыть порт DNS-сервера и освободить связанные структуры.
- [`net\event\evdns_config_windows_nameservers`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L3981)
- [`net\event\evdns_count_nameservers`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L3987)
- [`net\event\evdns_err_to_string`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6209) — Преобразовать код ошибки DNS в строку.
- [`net\event\evdns_get_global_base`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6221)
- [`net\event\evdns_init`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L3993)
- [`net\event\evdns_nameserver_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6261)
- [`net\event\evdns_nameserver_ip_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6273)
- [`net\event\evdns_resolv_conf_parse`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6285)
- [`net\event\evdns_resume`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L3999)
- [`net\event\evdns_search_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6358)
- [`net\event\evdns_search_clear`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4005)
- [`net\event\evdns_search_ndots_set`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4010)
- [`net\event\evdns_set_log_fn`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6505) — Задать callback обработки сообщений журнала DNS.
- [`net\event\evdns_set_option`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6517)
- [`net\event\evdns_set_random_bytes_fn`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6531)
- [`net\event\evdns_set_transaction_id_fn`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6543)
- [`net\event\evdns_shutdown`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4017)
- [`net\event\evutil_freeaddrinfo`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9564) — Освободить память, выделенную `evutil_getaddrinfo` или `evdns_getaddrinfo`.

### Записи и ответы DNS

Разбор читает поля конкретного типа записи, а серверные операции формируют ответ.

| Аргументы | Назначение и применение |
| --- | --- |
| `base`, `socket`, `flags`, `callback`, `user_data`, `req` | Socket — сокет DNS-сервера; base обслуживает его события, callback получает запрос с user_data. Req — обрабатываемый запрос, flags задаёт режим сервера либо флаги ответа. |
| `name`, `n`, `addrs`, `cname`, `in`, `inaddr_name`, `hostname`, `ttl` | Name задаёт имя записи. A/AAAA читает n адресов addrs; CNAME — cname. PTR связывает in/inaddr_name с hostname. Ttl измеряется в секундах. |
| `section`, `type`, `dns_class`, `datalen`, `is_name`, `data` | Add_reply выбирает секцию, type и class записи; data содержит datalen байтов либо DNS-имя при is_name. |
| `sa`, `addr_len`, `err` | Get_requesting_addr записывает адрес отправителя в sa ёмкостью addr_len байтов. Respond отправляет ответ с DNS-кодом err. |

- [`net\event\evdns_add_server_port`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5868)
- [`net\event\evdns_add_server_port_with_base`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5883) — Создать порт DNS-сервера.
- [`net\event\evdns_server_request_add_a_reply`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6370)
- [`net\event\evdns_server_request_add_aaaa_reply`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6386)
- [`net\event\evdns_server_request_add_cname_reply`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6402)
- [`net\event\evdns_server_request_add_ptr_reply`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6417)
- [`net\event\evdns_server_request_add_reply`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6433)
- [`net\event\evdns_server_request_drop`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6453) — Освободить DNS-запрос без отправки ответа.
- [`net\event\evdns_server_request_get_requesting_addr`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6465) — Получить адрес отправителя DNS-запроса.
- [`net\event\evdns_server_request_respond`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6479) — Отправить ответ на DNS-запрос и освободить структуру запроса.
- [`net\event\evdns_server_request_set_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6492) — Задать флаги формируемого ответа.

### Запросы и отмена

Запрос хранит тип записи и callback; отмена завершает ожидание соответствующего результата.

| Аргументы | Назначение и применение |
| --- | --- |
| `base`, `dns_base`, `name`, `in`, `nodename`, `servname`, `hints_in`, `flags` | Base/dns_base выбирает resolver. Name/nodename и servname задают имя/службу, in — адрес обратного поиска. Hints_in ограничивает семейство и тип адресов; flags задаёт режим разрешения. |
| `callback`, `ptr`, `cb`, `arg`, `res`, `req` | Асинхронный callback/cb получает результат и ptr/arg. Evutil_getaddrinfo возвращает список через res. Req — handle запроса для отмены. |

- [`net\event\evdns_base_resolve_ipv4`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6056) — Найти A-запись для указанного имени.
- [`net\event\evdns_base_resolve_ipv6`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6072) — Найти AAAA-запись для указанного имени.
- [`net\event\evdns_base_resolve_reverse`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6088) — Найти PTR-запись для указанного IP-адреса.
- [`net\event\evdns_base_resolve_reverse_ipv6`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6104) — Найти PTR-запись для указанного IPv6-адреса.
- [`net\event\evdns_cancel_request`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6184) — Отменить ожидающий запрос разрешения DNS.
- [`net\event\evdns_getaddrinfo`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6232) — Выполнить неблокирующий запрос `getaddrinfo` через `dns_base`.
- [`net\event\evdns_getaddrinfo_cancel`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6249)
- [`net\event\evdns_resolve_ipv4`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6298)
- [`net\event\evdns_resolve_ipv6`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6313) — Найти AAAA-запись для указанного имени.
- [`net\event\evdns_resolve_reverse`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6328)
- [`net\event\evdns_resolve_reverse_ipv6`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L6343)
- [`net\event\evutil_getaddrinfo`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9588) — Выполнить `getaddrinfo` на системах, где эта функция отсутствует.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
