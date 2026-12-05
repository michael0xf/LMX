# HTTP-серверы и запросы

HTTP-серверы и запросы — библиотека Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\event`.

HTTP-сервер связывает адрес прослушивания с обработчиками путей. Клиент создаёт соединение и запрос; заголовки и тело заполняются отдельно. URI-операции разбирают адрес запроса на его составные части.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L10863) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |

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

- [`net\event\evhttp_accept_socket`](../../docs/core_catalog/bindings/net.lm2#L11877) — Настроить HTTP-сервер на приём соединений через указанный сокет.
- [`net\event\evhttp_accept_socket_with_handle`](../../docs/core_catalog/bindings/net.lm2#L11882) — Принять сокет как `evhttp_accept_socket()` и вернуть дескриптор для обращения к нему.
- [`net\event\evhttp_add_server_alias`](../../docs/core_catalog/bindings/net.lm2#L14424) — Добавить псевдоним сервера в объект HTTP.
- [`net\event\evhttp_add_virtual_host`](../../docs/core_catalog/bindings/net.lm2#L14474) — Добавить виртуальный хост HTTP-серверу.
- [`net\event\evhttp_bind_listener`](../../docs/core_catalog/bindings/net.lm2#L14462) — Привязать HTTP-сервер к `evconnlistener` и получить `evhttp_bound_socket`.
- [`net\event\evhttp_bind_socket`](../../docs/core_catalog/bindings/net.lm2#L12436) — Привязать HTTP-сервер к указанным адресу и порту.
- [`net\event\evhttp_bind_socket_with_handle`](../../docs/core_catalog/bindings/net.lm2#L12441) — Привязать сокет как `evhttp_bind_socket()` и вернуть дескриптор для обращения к нему.
- [`net\event\evhttp_bound_socket_get_fd`](../../docs/core_catalog/bindings/net.lm2#L13839) — Получить исходный файловый дескриптор из `evhttp_bound_socket`.
- [`net\event\evhttp_bound_socket_get_listener`](../../docs/core_catalog/bindings/net.lm2#L13829)
- [`net\event\evhttp_del_accept_socket`](../../docs/core_catalog/bindings/net.lm2#L14440) — Остановить приём HTTP-соединений через указанный сокет.
- [`net\event\evhttp_del_cb`](../../docs/core_catalog/bindings/net.lm2#L13530) — Удалить callback указанного URI.
- [`net\event\evhttp_foreach_bound_socket`](../../docs/core_catalog/bindings/net.lm2#L11656) — Применить функцию из первого аргумента ко всем `evhttp_bound_sockets`, связанным с `http`.
- [`net\event\evhttp_free`](../../docs/core_catalog/bindings/net.lm2#L14413) — Освободить ранее созданный HTTP-сервер.
- [`net\event\evhttp_new`](../../docs/core_catalog/bindings/net.lm2#L13580) — Создать HTTP-сервер.
- [`net\event\evhttp_parse_query`](../../docs/core_catalog/bindings/net.lm2#L14906)
- [`net\event\evhttp_parse_query_str`](../../docs/core_catalog/bindings/net.lm2#L14911) — Извлечь аргументы из части запроса HTTP URI.
- [`net\event\evhttp_remove_server_alias`](../../docs/core_catalog/bindings/net.lm2#L14429) — Удалить псевдоним сервера из объекта HTTP.
- [`net\event\evhttp_remove_virtual_host`](../../docs/core_catalog/bindings/net.lm2#L14496) — Удалить виртуальный хост HTTP-сервера.
- [`net\event\evhttp_send_error`](../../docs/core_catalog/bindings/net.lm2#L11393) — Отправить клиенту сообщение об ошибке в HTML.
- [`net\event\evhttp_send_reply`](../../docs/core_catalog/bindings/net.lm2#L11452) — Отправить клиенту HTML-ответ.
- [`net\event\evhttp_send_reply_chunk`](../../docs/core_catalog/bindings/net.lm2#L14727) — Отправить очередную часть продолжающегося ответа с передачей по частям.
- [`net\event\evhttp_send_reply_chunk_with_cb`](../../docs/core_catalog/bindings/net.lm2#L12678) — Отправить очередную часть продолжающегося ответа с передачей по частям.
- [`net\event\evhttp_send_reply_end`](../../docs/core_catalog/bindings/net.lm2#L14701) — Завершить ответ с передачей по частям и при необходимости освободить запрос.
- [`net\event\evhttp_send_reply_start`](../../docs/core_catalog/bindings/net.lm2#L11381) — Начать ответ с `Transfer-Encoding: chunked`.
- [`net\event\evhttp_set_allowed_methods`](../../docs/core_catalog/bindings/net.lm2#L11915) — Задать HTTP-методы, запросы с которыми сервер принимает и передаёт пользовательским callback.
- [`net\event\evhttp_set_bevcb`](../../docs/core_catalog/bindings/net.lm2#L11639) — Задать callback создания `bufferevent` для соединений объекта `evhttp`.
- [`net\event\evhttp_set_cb`](../../docs/core_catalog/bindings/net.lm2#L12691) — Задать callback указанного URI.
- [`net\event\evhttp_set_default_content_type`](../../docs/core_catalog/bindings/net.lm2#L14451) — Задать значение заголовка `Content-Type`, используемое, если заголовок не указан.
- [`net\event\evhttp_set_flags`](../../docs/core_catalog/bindings/net.lm2#L11213) — Задать флаги соединения HTTP-сервера.
- [`net\event\evhttp_set_gencb`](../../docs/core_catalog/bindings/net.lm2#L11644) — Задать callback запросов, не обработанных специализированными callback.
- [`net\event\evhttp_set_max_body_size`](../../docs/core_catalog/bindings/net.lm2#L11893)
- [`net\event\evhttp_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L11224) — Задать тайм-аут HTTP-запроса.
- [`net\event\evhttp_set_timeout_tv`](../../docs/core_catalog/bindings/net.lm2#L14485) — Задать тайм-аут HTTP-запроса.
- [`net\event\evhttp_start`](../../docs/core_catalog/bindings/net.lm2#L11736)

### URL и заголовки

Разбор и кодирование URL отделены от формирования и чтения заголовков запроса.

| Аргументы | Назначение и применение |
| --- | --- |
| `headers`, `key`, `value`, `http`, `evcon`, `req`, `cb`, `max_headers_size`, `new_max_headers_size` | Headers хранит пары key/value; add читает значение, find возвращает его. Http/evcon выбирает объект с лимитом заголовков в байтах. Req выбирает запрос; cb вызывается после разбора заголовков. |
| `uri`, `source_uri`, `str`, `html`, `flags`, `fragment`, `host`, `path`, `port`, `query`, `scheme`, `userinfo` | Parse читает source_uri и создаёт URI object; setters записывают соответствующие части. Encode/decode читает текст uri/str, htmlescape — html. Flags управляет обработкой URI. |
| `buf`, `limit`, `decode_plus`, `size_out`, `size`, `space_to_plus` | Join записывает URI в buf ёмкостью limit байтов. Decode_plus разрешает преобразование «+» в пробел; size_out получает длину результата. Encode читает size байтов и при space_to_plus кодирует пробел как «+». |

- [`net\event\evhttp_add_header`](../../docs/core_catalog/bindings/net.lm2#L14393) — Добавить заголовок к существующему списку заголовков.
- [`net\event\evhttp_clear_headers`](../../docs/core_catalog/bindings/net.lm2#L14365) — Удалить все заголовки из списка.
- [`net\event\evhttp_connection_set_max_headers_size`](../../docs/core_catalog/bindings/net.lm2#L11855)
- [`net\event\evhttp_decode_uri`](../../docs/core_catalog/bindings/net.lm2#L14844)
- [`net\event\evhttp_encode_uri`](../../docs/core_catalog/bindings/net.lm2#L14779) — Закодировать строку для включения в URI.
- [`net\event\evhttp_find_header`](../../docs/core_catalog/bindings/net.lm2#L14376) — Найти значение заголовка.
- [`net\event\evhttp_htmlescape`](../../docs/core_catalog/bindings/net.lm2#L14403) — Экранировать специальные символы строки сущностями HTML.
- [`net\event\evhttp_remove_header`](../../docs/core_catalog/bindings/net.lm2#L14381) — Удалить заголовок из списка.
- [`net\event\evhttp_request_get_evhttp_uri`](../../docs/core_catalog/bindings/net.lm2#L14646)
- [`net\event\evhttp_request_get_input_headers`](../../docs/core_catalog/bindings/net.lm2#L14661)
- [`net\event\evhttp_request_get_output_headers`](../../docs/core_catalog/bindings/net.lm2#L14671)
- [`net\event\evhttp_request_get_uri`](../../docs/core_catalog/bindings/net.lm2#L14686)
- [`net\event\evhttp_request_set_header_cb`](../../docs/core_catalog/bindings/net.lm2#L11493) — Зарегистрировать callback дополнительного разбора заголовков запроса.
- [`net\event\evhttp_set_max_headers_size`](../../docs/core_catalog/bindings/net.lm2#L11904)
- [`net\event\evhttp_uri_free`](../../docs/core_catalog/bindings/net.lm2#L14849) — Освободить всю память разобранного URI.
- [`net\event\evhttp_uri_get_fragment`](../../docs/core_catalog/bindings/net.lm2#L14854)
- [`net\event\evhttp_uri_get_host`](../../docs/core_catalog/bindings/net.lm2#L14859)
- [`net\event\evhttp_uri_get_path`](../../docs/core_catalog/bindings/net.lm2#L14864)
- [`net\event\evhttp_uri_get_port`](../../docs/core_catalog/bindings/net.lm2#L14869)
- [`net\event\evhttp_uri_get_query`](../../docs/core_catalog/bindings/net.lm2#L14874)
- [`net\event\evhttp_uri_get_scheme`](../../docs/core_catalog/bindings/net.lm2#L14879)
- [`net\event\evhttp_uri_get_userinfo`](../../docs/core_catalog/bindings/net.lm2#L14884)
- [`net\event\evhttp_uri_join`](../../docs/core_catalog/bindings/net.lm2#L12850) — Соединить разобранные части URI в URI-reference.
- [`net\event\evhttp_uri_new`](../../docs/core_catalog/bindings/net.lm2#L13239)
- [`net\event\evhttp_uri_parse`](../../docs/core_catalog/bindings/net.lm2#L14757) — Эквивалент `evhttp_uri_parse_with_flags(source_uri, 0)`.
- [`net\event\evhttp_uri_parse_with_flags`](../../docs/core_catalog/bindings/net.lm2#L13152) — Разобрать URI-reference по RFC3986.
- [`net\event\evhttp_uri_set_flags`](../../docs/core_catalog/bindings/net.lm2#L13163) — Изменить флаги указанного URI.
- [`net\event\evhttp_uri_set_fragment`](../../docs/core_catalog/bindings/net.lm2#L14895) — Задать фрагмент `evhttp_uri` либо очистить его при `fragment == NULL`.
- [`net\event\evhttp_uri_set_host`](../../docs/core_catalog/bindings/net.lm2#L14922) — Задать узел `evhttp_uri` либо очистить его при `host == NULL`.
- [`net\event\evhttp_uri_set_path`](../../docs/core_catalog/bindings/net.lm2#L14933) — Задать путь `evhttp_uri` либо очистить его при `path == NULL`.
- [`net\event\evhttp_uri_set_port`](../../docs/core_catalog/bindings/net.lm2#L11279) — Задать порт `evhttp_uri` либо очистить его при `port == -1`.
- [`net\event\evhttp_uri_set_query`](../../docs/core_catalog/bindings/net.lm2#L14944) — Задать часть запроса `evhttp_uri` либо очистить её при `query == NULL`.
- [`net\event\evhttp_uri_set_scheme`](../../docs/core_catalog/bindings/net.lm2#L14955) — Задать схему `evhttp_uri` либо очистить её при `scheme == NULL`.
- [`net\event\evhttp_uri_set_userinfo`](../../docs/core_catalog/bindings/net.lm2#L14966) — Задать `userinfo` в `evhttp_uri` или очистить его, если `userinfo==NULL`.
- [`net\event\evhttp_uridecode`](../../docs/core_catalog/bindings/net.lm2#L11405) — Декодировать строку с URI-экранированием или параметр HTTP.
- [`net\event\evhttp_uriencode`](../../docs/core_catalog/bindings/net.lm2#L11952) — Кодировать URI как `evhttp_encode_uri`; при неотрицательном `size` использовать ровно `size` байтов строки.

### Объекты соединения и запроса

Запрос хранит параметры HTTP-сообщения и связан с соединением; callback обрабатывает его исход.

| Аргументы | Назначение и применение |
| --- | --- |
| `evcon`, `base`, `dnsbase`, `bev`, `address`, `port`, `family`, `flags` | Evcon — соединение, base/dnsbase — цикл и resolver, bev — транспорт. Create читает удалённые address/port; set_local_* задаёт локальные, get_peer возвращает удалённые. Family/flags выбирает режим соединения. |
| `req`, `type`, `uri`, `cb`, `arg`, `cbarg`, `cb_arg` | Req — запрос, type/uri задаёт HTTP-метод и путь. Cb с arg/cbarg/cb_arg обрабатывает завершение запроса, chunk, ошибку или закрытие соединения — по setter. |
| `tv`, `timeout_in_secs`, `retry_max`, `new_max_body_size` | Timeout задаётся timeval либо целыми секундами. Initial_retry_tv задаёт исходную задержку повтора, retry_max — предел повторов. New_max_body_size ограничивает тело в байтах. |

- [`net\event\evhttp_cancel_request`](../../docs/core_catalog/bindings/net.lm2#L14621) — Отменить ожидающий HTTP-запрос.
- [`net\event\evhttp_connection_base_bufferevent_new`](../../docs/core_catalog/bindings/net.lm2#L12543) — Создать объект соединения для HTTP-запросов.
- [`net\event\evhttp_connection_base_new`](../../docs/core_catalog/bindings/net.lm2#L12528) — Создать объект соединения для HTTP-запросов.
- [`net\event\evhttp_connection_free`](../../docs/core_catalog/bindings/net.lm2#L14238) — Освободить HTTP-соединение.
- [`net\event\evhttp_connection_free_on_completion`](../../docs/core_catalog/bindings/net.lm2#L14243) — Отказаться от владения указанным объектом соединения.
- [`net\event\evhttp_connection_get_addr`](../../docs/core_catalog/bindings/net.lm2#L14248) — Получить удалённый адрес соединения из `getpeername()` или сервера имён.
- [`net\event\evhttp_connection_get_base`](../../docs/core_catalog/bindings/net.lm2#L14626)
- [`net\event\evhttp_connection_get_bufferevent`](../../docs/core_catalog/bindings/net.lm2#L14253)
- [`net\event\evhttp_connection_get_peer`](../../docs/core_catalog/bindings/net.lm2#L14281) — Получить удалённые адрес и порт соединения.
- [`net\event\evhttp_connection_get_server`](../../docs/core_catalog/bindings/net.lm2#L14258)
- [`net\event\evhttp_connection_new`](../../docs/core_catalog/bindings/net.lm2#L11731)
- [`net\event\evhttp_connection_set_base`](../../docs/core_catalog/bindings/net.lm2#L14292)
- [`net\event\evhttp_connection_set_closecb`](../../docs/core_catalog/bindings/net.lm2#L11627) — Задать callback закрытия соединения.
- [`net\event\evhttp_connection_set_family`](../../docs/core_catalog/bindings/net.lm2#L11158) — Задать предпочитаемое семейство адресов для DNS-запросов.
- [`net\event\evhttp_connection_set_flags`](../../docs/core_catalog/bindings/net.lm2#L11169)
- [`net\event\evhttp_connection_set_initial_retry_tv`](../../docs/core_catalog/bindings/net.lm2#L14303) — Задать задержку перед повторной отправкой запросов через это соединение.
- [`net\event\evhttp_connection_set_local_address`](../../docs/core_catalog/bindings/net.lm2#L14269) — Задать локальный IP-адрес для HTTP-соединений.
- [`net\event\evhttp_connection_set_local_port`](../../docs/core_catalog/bindings/net.lm2#L11866) — Задать локальный порт для HTTP-соединений.
- [`net\event\evhttp_connection_set_max_body_size`](../../docs/core_catalog/bindings/net.lm2#L11844)
- [`net\event\evhttp_connection_set_retries`](../../docs/core_catalog/bindings/net.lm2#L11180) — Задать максимальное число повторов для соединения; `-1` разрешает неограниченные повторы.
- [`net\event\evhttp_connection_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L11191) — Задать тайм-аут событий этого соединения в секундах.
- [`net\event\evhttp_connection_set_timeout_tv`](../../docs/core_catalog/bindings/net.lm2#L14308) — Задать тайм-аут событий этого соединения.
- [`net\event\evhttp_make_request`](../../docs/core_catalog/bindings/net.lm2#L12571) — Выполнить HTTP-запрос по указанному соединению.
- [`net\event\evhttp_request_free`](../../docs/core_catalog/bindings/net.lm2#L14631) — Освободить объект запроса и удалить связанные события.
- [`net\event\evhttp_request_get_command`](../../docs/core_catalog/bindings/net.lm2#L14636)
- [`net\event\evhttp_request_get_connection`](../../docs/core_catalog/bindings/net.lm2#L14641)
- [`net\event\evhttp_request_get_host`](../../docs/core_catalog/bindings/net.lm2#L14651)
- [`net\event\evhttp_request_get_input_buffer`](../../docs/core_catalog/bindings/net.lm2#L14656)
- [`net\event\evhttp_request_get_output_buffer`](../../docs/core_catalog/bindings/net.lm2#L14666)
- [`net\event\evhttp_request_get_response_code`](../../docs/core_catalog/bindings/net.lm2#L14676)
- [`net\event\evhttp_request_get_response_code_line`](../../docs/core_catalog/bindings/net.lm2#L14681)
- [`net\event\evhttp_request_is_owned`](../../docs/core_catalog/bindings/net.lm2#L14691)
- [`net\event\evhttp_request_new`](../../docs/core_catalog/bindings/net.lm2#L10977) — Создать объект запроса для последующего заполнения параметрами.
- [`net\event\evhttp_request_own`](../../docs/core_catalog/bindings/net.lm2#L14696) — Принять владение объектом запроса.
- [`net\event\evhttp_request_set_chunked_cb`](../../docs/core_catalog/bindings/net.lm2#L11488) — Включить доставку частей ответа запрашивающей стороне.
- [`net\event\evhttp_request_set_error_cb`](../../docs/core_catalog/bindings/net.lm2#L11477) — Задать callback ошибок.
- [`net\event\evhttp_request_set_on_complete_cb`](../../docs/core_catalog/bindings/net.lm2#L11680) — Задать callback завершения запроса функции `evhttp_send_*`.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
