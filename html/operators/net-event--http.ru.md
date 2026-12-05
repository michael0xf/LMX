# HTTP-серверы и запросы

HTTP-серверы и запросы — библиотека Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\event`.

HTTP-сервер связывает адрес прослушивания с обработчиками путей. Клиент создаёт соединение и запрос; заголовки и тело заполняются отдельно. URI-операции разбирают адрес запроса на его составные части.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |

<a id="purpose-http"></a>
## HTTP-серверы и запросы

### Приём запросов сервером

Привяжите сервер к адресу и назначьте обработчики; ответ содержит код, заголовки и тело.

| Аргументы | Назначение и применение |
| --- | --- |
| `http`, `base`, `fd`, `listener`, `bound_socket`, `bound`, `address`, `port` | Http — сервер, base — его цикл. Accept/bind получает готовый fd/listener либо локальные address/port. Bound_socket/bound выбирает зарегистрированный listener. |
| `alias`, `pattern`, `vhost`, `uri`, `path`, `headers` | Alias/pattern выбирает имя host; vhost обслуживает совпавшее имя. Path/uri выбирает маршрут. Parse_query записывает разобранные пары в headers. |
| `req`, `error`, `code`, `reason`, `databuf` | Req — запрос, на который отвечают. Error/code и reason задаёт HTTP status. Databuf передаёт тело/часть ответа; отправка извлекает данные из буфера. |
| `cb`, `arg`, `cb_arg`, `function`, `argument` | Set_cb/gencb устанавливает обработчик запросов; bevcb создаёт bufferevent. Chunk callback сообщает отправку части ответа. Foreach вызывает function с argument для listeners. |
| `methods`, `content_type`, `flags`, `max_body_size`, `timeout_in_secs`, `tv` | Methods — маска разрешённых HTTP-методов, content_type — MIME type по умолчанию. Max_body_size ограничивает байты тела, flags — режим сервера. Timeout задаётся секундами либо timeval. |

- [`net\event\evhttp_accept_socket`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7461) — Настроить HTTP-сервер на приём соединений через указанный сокет.
- [`net\event\evhttp_accept_socket_with_handle`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7474) — Принять сокет как `evhttp_accept_socket()` и вернуть дескриптор для обращения к нему.
- [`net\event\evhttp_add_server_alias`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7501) — Добавить псевдоним сервера в объект HTTP.
- [`net\event\evhttp_add_virtual_host`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7514) — Добавить виртуальный хост HTTP-серверу.
- [`net\event\evhttp_bind_listener`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7528) — Привязать HTTP-сервер к `evconnlistener` и получить `evhttp_bound_socket`.
- [`net\event\evhttp_bind_socket`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7541) — Привязать HTTP-сервер к указанным адресу и порту.
- [`net\event\evhttp_bind_socket_with_handle`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7555) — Привязать сокет как `evhttp_bind_socket()` и вернуть дескриптор для обращения к нему.
- [`net\event\evhttp_bound_socket_get_fd`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7569) — Получить исходный файловый дескриптор из `evhttp_bound_socket`.
- [`net\event\evhttp_bound_socket_get_listener`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7581)
- [`net\event\evhttp_del_accept_socket`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7916) — Остановить приём HTTP-соединений через указанный сокет.
- [`net\event\evhttp_del_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7929) — Удалить callback указанного URI.
- [`net\event\evhttp_foreach_bound_socket`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7967) — Применить функцию из первого аргумента ко всем `evhttp_bound_sockets`, связанным с `http`.
- [`net\event\evhttp_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7981) — Освободить ранее созданный HTTP-сервер.
- [`net\event\evhttp_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8020) — Создать HTTP-сервер.
- [`net\event\evhttp_parse_query`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8032)
- [`net\event\evhttp_parse_query_str`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8045) — Извлечь аргументы из части запроса HTTP URI.
- [`net\event\evhttp_remove_server_alias`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8071) — Удалить псевдоним сервера из объекта HTTP.
- [`net\event\evhttp_remove_virtual_host`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8084) — Удалить виртуальный хост HTTP-сервера.
- [`net\event\evhttp_send_error`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8331) — Отправить клиенту сообщение об ошибке в HTML.
- [`net\event\evhttp_send_reply`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8345) — Отправить клиенту HTML-ответ.
- [`net\event\evhttp_send_reply_chunk`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8360) — Отправить очередную часть продолжающегося ответа с передачей по частям.
- [`net\event\evhttp_send_reply_chunk_with_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8373) — Отправить очередную часть продолжающегося ответа с передачей по частям.
- [`net\event\evhttp_send_reply_end`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8388) — Завершить ответ с передачей по частям и при необходимости освободить запрос.
- [`net\event\evhttp_send_reply_start`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8400) — Начать ответ с `Transfer-Encoding: chunked`.
- [`net\event\evhttp_set_allowed_methods`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8414) — Задать HTTP-методы, запросы с которыми сервер принимает и передаёт пользовательским callback.
- [`net\event\evhttp_set_bevcb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8427) — Задать callback создания `bufferevent` для соединений объекта `evhttp`.
- [`net\event\evhttp_set_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8441) — Задать callback указанного URI.
- [`net\event\evhttp_set_default_content_type`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8456) — Задать значение заголовка `Content-Type`, используемое, если заголовок не указан.
- [`net\event\evhttp_set_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8469) — Задать флаги соединения HTTP-сервера.
- [`net\event\evhttp_set_gencb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8482) — Задать callback запросов, не обработанных специализированными callback.
- [`net\event\evhttp_set_max_body_size`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8496)
- [`net\event\evhttp_set_timeout`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8522) — Задать тайм-аут HTTP-запроса.
- [`net\event\evhttp_set_timeout_tv`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8535) — Задать тайм-аут HTTP-запроса.
- [`net\event\evhttp_start`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8548)

### URL и заголовки

Разбор и кодирование URL отделены от формирования и чтения заголовков запроса.

| Аргументы | Назначение и применение |
| --- | --- |
| `headers`, `key`, `value`, `http`, `evcon`, `req`, `cb`, `max_headers_size`, `new_max_headers_size` | Headers хранит пары key/value; add читает значение, find возвращает его. Http/evcon выбирает объект с лимитом заголовков в байтах. Req выбирает запрос; cb вызывается после разбора заголовков. |
| `uri`, `source_uri`, `str`, `html`, `flags`, `fragment`, `host`, `path`, `port`, `query`, `scheme`, `userinfo` | Parse читает source_uri и создаёт URI object; setters записывают соответствующие части. Encode/decode читает текст uri/str, htmlescape — html. Flags управляет обработкой URI. |
| `buf`, `limit`, `decode_plus`, `size_out`, `size`, `space_to_plus` | Join записывает URI в buf ёмкостью limit байтов. Decode_plus разрешает преобразование «+» в пробел; size_out получает длину результата. Encode читает size байтов и при space_to_plus кодирует пробел как «+». |

- [`net\event\evhttp_add_header`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7487) — Добавить заголовок к существующему списку заголовков.
- [`net\event\evhttp_clear_headers`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7605) — Удалить все заголовки из списка.
- [`net\event\evhttp_connection_set_max_headers_size`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7852)
- [`net\event\evhttp_decode_uri`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7904)
- [`net\event\evhttp_encode_uri`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7942) — Закодировать строку для включения в URI.
- [`net\event\evhttp_find_header`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7954) — Найти значение заголовка.
- [`net\event\evhttp_htmlescape`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7993) — Экранировать специальные символы строки сущностями HTML.
- [`net\event\evhttp_remove_header`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8058) — Удалить заголовок из списка.
- [`net\event\evhttp_request_get_evhttp_uri`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8133)
- [`net\event\evhttp_request_get_input_headers`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8169)
- [`net\event\evhttp_request_get_output_headers`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8193)
- [`net\event\evhttp_request_get_uri`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8229)
- [`net\event\evhttp_request_set_header_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8304) — Зарегистрировать callback дополнительного разбора заголовков запроса.
- [`net\event\evhttp_set_max_headers_size`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8509)
- [`net\event\evhttp_uri_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8561) — Освободить всю память разобранного URI.
- [`net\event\evhttp_uri_get_fragment`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8573)
- [`net\event\evhttp_uri_get_host`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8585)
- [`net\event\evhttp_uri_get_path`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8597)
- [`net\event\evhttp_uri_get_port`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8609)
- [`net\event\evhttp_uri_get_query`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8621)
- [`net\event\evhttp_uri_get_scheme`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8633)
- [`net\event\evhttp_uri_get_userinfo`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8645)
- [`net\event\evhttp_uri_join`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8657) — Соединить разобранные части URI в URI-reference.
- [`net\event\evhttp_uri_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8671)
- [`net\event\evhttp_uri_parse`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8682) — Эквивалент `evhttp_uri_parse_with_flags(source_uri, 0)`.
- [`net\event\evhttp_uri_parse_with_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8694) — Разобрать URI-reference по RFC3986.
- [`net\event\evhttp_uri_set_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8707) — Изменить флаги указанного URI.
- [`net\event\evhttp_uri_set_fragment`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8720) — Задать фрагмент `evhttp_uri` либо очистить его при `fragment == NULL`.
- [`net\event\evhttp_uri_set_host`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8733) — Задать узел `evhttp_uri` либо очистить его при `host == NULL`.
- [`net\event\evhttp_uri_set_path`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8746) — Задать путь `evhttp_uri` либо очистить его при `path == NULL`.
- [`net\event\evhttp_uri_set_port`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8759) — Задать порт `evhttp_uri` либо очистить его при `port == -1`.
- [`net\event\evhttp_uri_set_query`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8772) — Задать часть запроса `evhttp_uri` либо очистить её при `query == NULL`.
- [`net\event\evhttp_uri_set_scheme`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8785) — Задать схему `evhttp_uri` либо очистить её при `scheme == NULL`.
- [`net\event\evhttp_uri_set_userinfo`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8798) — Задать `userinfo` в `evhttp_uri` или очистить его, если `userinfo==NULL`.
- [`net\event\evhttp_uridecode`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8811) — Декодировать строку с URI-экранированием или параметр HTTP.
- [`net\event\evhttp_uriencode`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8825) — Кодировать URI как `evhttp_encode_uri`; при неотрицательном `size` использовать ровно `size` байтов строки.

### Объекты соединения и запроса

Запрос хранит параметры HTTP-сообщения и связан с соединением; callback обрабатывает его исход.

| Аргументы | Назначение и применение |
| --- | --- |
| `evcon`, `base`, `dnsbase`, `bev`, `address`, `port`, `family`, `flags` | Evcon — соединение, base/dnsbase — цикл и resolver, bev — транспорт. Create читает удалённые address/port; set_local_* задаёт локальные, get_peer возвращает удалённые. Family/flags выбирает режим соединения. |
| `req`, `type`, `uri`, `cb`, `arg`, `cbarg`, `cb_arg` | Req — запрос, type/uri задаёт HTTP-метод и путь. Cb с arg/cbarg/cb_arg обрабатывает завершение запроса, chunk, ошибку или закрытие соединения — по setter. |
| `tv`, `timeout_in_secs`, `retry_max`, `new_max_body_size` | Timeout задаётся timeval либо целыми секундами. Initial_retry_tv задаёт исходную задержку повтора, retry_max — предел повторов. New_max_body_size ограничивает тело в байтах. |

- [`net\event\evhttp_cancel_request`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7593) — Отменить ожидающий HTTP-запрос.
- [`net\event\evhttp_connection_base_bufferevent_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7617) — Создать объект соединения для HTTP-запросов.
- [`net\event\evhttp_connection_base_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7633) — Создать объект соединения для HTTP-запросов.
- [`net\event\evhttp_connection_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7648) — Освободить HTTP-соединение.
- [`net\event\evhttp_connection_free_on_completion`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7660) — Отказаться от владения указанным объектом соединения.
- [`net\event\evhttp_connection_get_addr`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7672) — Получить удалённый адрес соединения из `getpeername()` или сервера имён.
- [`net\event\evhttp_connection_get_base`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7684)
- [`net\event\evhttp_connection_get_bufferevent`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7696)
- [`net\event\evhttp_connection_get_peer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7708) — Получить удалённые адрес и порт соединения.
- [`net\event\evhttp_connection_get_server`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7722)
- [`net\event\evhttp_connection_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7734)
- [`net\event\evhttp_connection_set_base`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7747)
- [`net\event\evhttp_connection_set_closecb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7760) — Задать callback закрытия соединения.
- [`net\event\evhttp_connection_set_family`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7774) — Задать предпочитаемое семейство адресов для DNS-запросов.
- [`net\event\evhttp_connection_set_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7787)
- [`net\event\evhttp_connection_set_initial_retry_tv`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7800) — Задать задержку перед повторной отправкой запросов через это соединение.
- [`net\event\evhttp_connection_set_local_address`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7813) — Задать локальный IP-адрес для HTTP-соединений.
- [`net\event\evhttp_connection_set_local_port`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7826) — Задать локальный порт для HTTP-соединений.
- [`net\event\evhttp_connection_set_max_body_size`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7839)
- [`net\event\evhttp_connection_set_retries`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7865) — Задать максимальное число повторов для соединения; `-1` разрешает неограниченные повторы.
- [`net\event\evhttp_connection_set_timeout`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7878) — Задать тайм-аут событий этого соединения в секундах.
- [`net\event\evhttp_connection_set_timeout_tv`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L7891) — Задать тайм-аут событий этого соединения.
- [`net\event\evhttp_make_request`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8005) — Выполнить HTTP-запрос по указанному соединению.
- [`net\event\evhttp_request_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8097) — Освободить объект запроса и удалить связанные события.
- [`net\event\evhttp_request_get_command`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8109)
- [`net\event\evhttp_request_get_connection`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8121)
- [`net\event\evhttp_request_get_host`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8145)
- [`net\event\evhttp_request_get_input_buffer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8157)
- [`net\event\evhttp_request_get_output_buffer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8181)
- [`net\event\evhttp_request_get_response_code`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8205)
- [`net\event\evhttp_request_get_response_code_line`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8217)
- [`net\event\evhttp_request_is_owned`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8241)
- [`net\event\evhttp_request_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8253) — Создать объект запроса для последующего заполнения параметрами.
- [`net\event\evhttp_request_own`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8266) — Принять владение объектом запроса.
- [`net\event\evhttp_request_set_chunked_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8278) — Включить доставку частей ответа запрашивающей стороне.
- [`net\event\evhttp_request_set_error_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8291) — Задать callback ошибок.
- [`net\event\evhttp_request_set_on_complete_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L8317) — Задать callback завершения запроса функции `evhttp_send_*`.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
