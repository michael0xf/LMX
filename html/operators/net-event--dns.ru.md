# Разрешение имён

Разрешение имён — библиотека Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\event`.

Асинхронный resolver связывают с базой событий, задают серверы DNS и отправляют запрос. Результат приходит в callback; отмена запроса и освобождение resolver завершают соответствующие ресурсы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L12006) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |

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

- [`net\event\bufferevent_socket_get_dns_error`](../../docs/core_catalog/bindings/net.lm2#L21001)
- [`net\event\evdns_base_clear_host_addresses`](../../docs/core_catalog/bindings/net.lm2#L21088) — Удалить все записи hosts, загруженные в `event_base` через `evdns_base_load_hosts` или `event_base_resolv_conf_parse`.
- [`net\event\evdns_base_clear_nameservers_and_suspend`](../../docs/core_catalog/bindings/net.lm2#L21089) — Удалить все настроенные серверы имён и приостановить ожидающие запросы разрешения.
- [`net\event\evdns_base_config_windows_nameservers`](../../docs/core_catalog/bindings/net.lm2#L21090) — Получить сведения о серверах имён через Windows API.
- [`net\event\evdns_base_count_nameservers`](../../docs/core_catalog/bindings/net.lm2#L21091) — Получить число настроенных серверов имён.
- [`net\event\evdns_base_free`](../../docs/core_catalog/bindings/net.lm2#L21092) — Остановить асинхронное разрешение DNS-имён и завершить все активные запросы.
- [`net\event\evdns_base_get_nameserver_addr`](../../docs/core_catalog/bindings/net.lm2#L21093) — Получить адрес настроенного сервера имён с индексом `idx`.
- [`net\event\evdns_base_load_hosts`](../../docs/core_catalog/bindings/net.lm2#L21094) — Загрузить файл формата `/etc/hosts` из `hosts_fname` в `base`.
- [`net\event\evdns_base_nameserver_add`](../../docs/core_catalog/bindings/net.lm2#L21095)
- [`net\event\evdns_base_nameserver_ip_add`](../../docs/core_catalog/bindings/net.lm2#L21096) — Добавить сервер имён по строковому адресу.
- [`net\event\evdns_base_nameserver_sockaddr_add`](../../docs/core_catalog/bindings/net.lm2#L21097) — Добавить сервер имён по `sockaddr`.
- [`net\event\evdns_base_new`](../../docs/core_catalog/bindings/net.lm2#L21098) — Инициализировать библиотеку асинхронного DNS.
- [`net\event\evdns_base_resolv_conf_parse`](../../docs/core_catalog/bindings/net.lm2#L21099) — Разобрать файл `resolv.conf`.
- [`net\event\evdns_base_resume`](../../docs/core_catalog/bindings/net.lm2#L21104) — Возобновить обычную работу и приостановленные запросы разрешения.
- [`net\event\evdns_base_search_add`](../../docs/core_catalog/bindings/net.lm2#L21105) — Добавить домен в список доменов поиска.
- [`net\event\evdns_base_search_clear`](../../docs/core_catalog/bindings/net.lm2#L21106) — Очистить список доменов поиска.
- [`net\event\evdns_base_search_ndots_set`](../../docs/core_catalog/bindings/net.lm2#L21107) — Задать параметр поиска `ndots`.
- [`net\event\evdns_base_set_option`](../../docs/core_catalog/bindings/net.lm2#L21108) — Задать значение параметра конфигурации.
- [`net\event\evdns_clear_nameservers_and_suspend`](../../docs/core_catalog/bindings/net.lm2#L21110)
- [`net\event\evdns_close_server_port`](../../docs/core_catalog/bindings/net.lm2#L21111) — Закрыть порт DNS-сервера и освободить связанные структуры.
- [`net\event\evdns_config_windows_nameservers`](../../docs/core_catalog/bindings/net.lm2#L21112)
- [`net\event\evdns_count_nameservers`](../../docs/core_catalog/bindings/net.lm2#L21113)
- [`net\event\evdns_err_to_string`](../../docs/core_catalog/bindings/net.lm2#L21114) — Преобразовать код ошибки DNS в строку.
- [`net\event\evdns_get_global_base`](../../docs/core_catalog/bindings/net.lm2#L21115)
- [`net\event\evdns_init`](../../docs/core_catalog/bindings/net.lm2#L21118)
- [`net\event\evdns_nameserver_add`](../../docs/core_catalog/bindings/net.lm2#L21119)
- [`net\event\evdns_nameserver_ip_add`](../../docs/core_catalog/bindings/net.lm2#L21120)
- [`net\event\evdns_resolv_conf_parse`](../../docs/core_catalog/bindings/net.lm2#L21121)
- [`net\event\evdns_resume`](../../docs/core_catalog/bindings/net.lm2#L21126)
- [`net\event\evdns_search_add`](../../docs/core_catalog/bindings/net.lm2#L21127)
- [`net\event\evdns_search_clear`](../../docs/core_catalog/bindings/net.lm2#L21128)
- [`net\event\evdns_search_ndots_set`](../../docs/core_catalog/bindings/net.lm2#L21129)
- [`net\event\evdns_set_log_fn`](../../docs/core_catalog/bindings/net.lm2#L21139) — Задать callback обработки сообщений журнала DNS.
- [`net\event\evdns_set_option`](../../docs/core_catalog/bindings/net.lm2#L21140)
- [`net\event\evdns_set_random_bytes_fn`](../../docs/core_catalog/bindings/net.lm2#L21141)
- [`net\event\evdns_set_transaction_id_fn`](../../docs/core_catalog/bindings/net.lm2#L21142)
- [`net\event\evdns_shutdown`](../../docs/core_catalog/bindings/net.lm2#L21143)
- [`net\event\evutil_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L21309) — Освободить память, выделенную `evutil_getaddrinfo` или `evdns_getaddrinfo`.

### Записи и ответы DNS

Разбор читает поля конкретного типа записи, а серверные операции формируют ответ.

| Аргументы | Назначение и применение |
| --- | --- |
| `base`, `socket`, `flags`, `callback`, `user_data`, `req` | Socket — сокет DNS-сервера; base обслуживает его события, callback получает запрос с user_data. Req — обрабатываемый запрос, flags задаёт режим сервера либо флаги ответа. |
| `name`, `n`, `addrs`, `cname`, `in`, `inaddr_name`, `hostname`, `ttl` | Name задаёт имя записи. A/AAAA читает n адресов addrs; CNAME — cname. PTR связывает in/inaddr_name с hostname. Ttl измеряется в секундах. |
| `section`, `type`, `dns_class`, `datalen`, `is_name`, `data` | Add_reply выбирает секцию, type и class записи; data содержит datalen байтов либо DNS-имя при is_name. |
| `sa`, `addr_len`, `err` | Get_requesting_addr записывает адрес отправителя в sa ёмкостью addr_len байтов. Respond отправляет ответ с DNS-кодом err. |

- [`net\event\evdns_add_server_port`](../../docs/core_catalog/bindings/net.lm2#L21086)
- [`net\event\evdns_add_server_port_with_base`](../../docs/core_catalog/bindings/net.lm2#L21087) — Создать порт DNS-сервера.
- [`net\event\evdns_server_request_add_a_reply`](../../docs/core_catalog/bindings/net.lm2#L21130)
- [`net\event\evdns_server_request_add_aaaa_reply`](../../docs/core_catalog/bindings/net.lm2#L21131)
- [`net\event\evdns_server_request_add_cname_reply`](../../docs/core_catalog/bindings/net.lm2#L21132)
- [`net\event\evdns_server_request_add_ptr_reply`](../../docs/core_catalog/bindings/net.lm2#L21133)
- [`net\event\evdns_server_request_add_reply`](../../docs/core_catalog/bindings/net.lm2#L21134)
- [`net\event\evdns_server_request_drop`](../../docs/core_catalog/bindings/net.lm2#L21135) — Освободить DNS-запрос без отправки ответа.
- [`net\event\evdns_server_request_get_requesting_addr`](../../docs/core_catalog/bindings/net.lm2#L21136) — Получить адрес отправителя DNS-запроса.
- [`net\event\evdns_server_request_respond`](../../docs/core_catalog/bindings/net.lm2#L21137) — Отправить ответ на DNS-запрос и освободить структуру запроса.
- [`net\event\evdns_server_request_set_flags`](../../docs/core_catalog/bindings/net.lm2#L21138) — Задать флаги формируемого ответа.

### Запросы и отмена

Запрос хранит тип записи и callback; отмена завершает ожидание соответствующего результата.

| Аргументы | Назначение и применение |
| --- | --- |
| `base`, `dns_base`, `name`, `in`, `nodename`, `servname`, `hints_in`, `flags` | Base/dns_base выбирает resolver. Name/nodename и servname задают имя/службу, in — адрес обратного поиска. Hints_in ограничивает семейство и тип адресов; flags задаёт режим разрешения. |
| `callback`, `ptr`, `cb`, `arg`, `res`, `req` | Асинхронный callback/cb получает результат и ptr/arg. Evutil_getaddrinfo возвращает список через res. Req — handle запроса для отмены. |

- [`net\event\evdns_base_resolve_ipv4`](../../docs/core_catalog/bindings/net.lm2#L21100) — Найти A-запись для указанного имени.
- [`net\event\evdns_base_resolve_ipv6`](../../docs/core_catalog/bindings/net.lm2#L21101) — Найти AAAA-запись для указанного имени.
- [`net\event\evdns_base_resolve_reverse`](../../docs/core_catalog/bindings/net.lm2#L21102) — Найти PTR-запись для указанного IP-адреса.
- [`net\event\evdns_base_resolve_reverse_ipv6`](../../docs/core_catalog/bindings/net.lm2#L21103) — Найти PTR-запись для указанного IPv6-адреса.
- [`net\event\evdns_cancel_request`](../../docs/core_catalog/bindings/net.lm2#L21109) — Отменить ожидающий запрос разрешения DNS.
- [`net\event\evdns_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L21116) — Выполнить неблокирующий запрос `getaddrinfo` через `dns_base`.
- [`net\event\evdns_getaddrinfo_cancel`](../../docs/core_catalog/bindings/net.lm2#L21117)
- [`net\event\evdns_resolve_ipv4`](../../docs/core_catalog/bindings/net.lm2#L21122)
- [`net\event\evdns_resolve_ipv6`](../../docs/core_catalog/bindings/net.lm2#L21123) — Найти AAAA-запись для указанного имени.
- [`net\event\evdns_resolve_reverse`](../../docs/core_catalog/bindings/net.lm2#L21124)
- [`net\event\evdns_resolve_reverse_ipv6`](../../docs/core_catalog/bindings/net.lm2#L21125)
- [`net\event\evutil_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L21311) — Выполнить `getaddrinfo` на системах, где эта функция отсутствует.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
