# Разрешение имён DNS

Разрешение имён DNS — библиотека c-ares.

[Все группы операторов](../operators.ru.md)

Группа: `net\dns`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| c-ares | [Справка](../../docs/core_catalog/bindings/network_extra_cares.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_cares.lm3) | [Каталог](../../docs/core_catalog/catalog/network_extra_cares.lmx) |

## Содержание

- [Запросы DNS](#purpose-queries)
- [Ответы и записи DNS](#purpose-answers)
- [Адреса и имена](#purpose-addresses)
- [Resolver, события и параметры](#purpose-resolver)

<a id="purpose-queries"></a>
## Запросы DNS

- [`net\dns\ares_create_query`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L120)
- [`net\dns\ares_dns_record_query_add`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L141) — Добавить запрос в DNS-запись.
- [`net\dns\ares_dns_record_query_cnt`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L142) — Получить число запросов в DNS-записи.
- [`net\dns\ares_dns_record_query_get`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L143) — Получить данные запроса по указанному индексу.
- [`net\dns\ares_dns_record_query_set_name`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L144) — Заменить имя DNS-вопроса.
- [`net\dns\ares_dns_record_query_set_type`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L145) — Заменить тип DNS-вопроса.
- [`net\dns\ares_getaddrinfo`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L196)
- [`net\dns\ares_gethostbyaddr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L197)
- [`net\dns\ares_gethostbyname`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L198)
- [`net\dns\ares_gethostbyname_file`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L199)
- [`net\dns\ares_getnameinfo`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L200)
- [`net\dns\ares_mkquery`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L214)
- [`net\dns\ares_query`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L233)
- [`net\dns\ares_query_dnsrec`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L234) — Выполнить DNS-запрос, передав разобранную DNS-запись в callback.
- [`net\dns\ares_search`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L239)
- [`net\dns\ares_search_dnsrec`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L240) — Найти полное DNS-сообщение.
- [`net\dns\ares_send`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L241)
- [`net\dns\ares_send_dnsrec`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L242) — Отправить DNS-запрос как `ares_dns_record_t`, передав разобранный ответ в callback.

<a id="purpose-answers"></a>
## Ответы и записи DNS

- [`net\dns\ares_dns_addr_to_ptr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L123) — Преобразовать IP-адрес в формат PTR для `in-addr.arpa` или `in6.arpa`.
- [`net\dns\ares_dns_class_fromstr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L124) — Преобразовать строковое имя класса DNS в `ares_dns_class_t`.
- [`net\dns\ares_dns_class_tostr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L125) — Получить строковое представление класса DNS.
- [`net\dns\ares_dns_opcode_tostr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L126) — Получить строковое представление `OpCode` DNS.
- [`net\dns\ares_dns_opt_get_datatype`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L127) — Подобрать тип данных для интерпретации дополнительного параметра ресурсной записи DNS.
- [`net\dns\ares_dns_opt_get_name`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L128) — Получить имя дополнительного параметра ресурсной записи DNS, если параметр известен.
- [`net\dns\ares_dns_parse`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L129) — Разобрать полное DNS-сообщение.
- [`net\dns\ares_dns_pton`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L130) — Преобразовать корректный IPv4- или IPv6-адрес в `ares_addr` и вернуть указатель на адрес в сетевом порядке байтов и его длину — 4 или 16.
- [`net\dns\ares_dns_rcode_tostr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L131) — Преобразовать строковый код ответа DNS в `ares_dns_rcode_t`.
- [`net\dns\ares_dns_rec_type_fromstr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L132) — Преобразовать строковый тип DNS-записи в `ares_dns_rec_type_t`.
- [`net\dns\ares_dns_rec_type_tostr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L133) — Получить строковое представление типа DNS-записи.
- [`net\dns\ares_dns_record_create`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L134) — Создать объект DNS-записи.
- [`net\dns\ares_dns_record_destroy`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L135) — Уничтожить объект DNS-записи.
- [`net\dns\ares_dns_record_duplicate`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L136) — Скопировать полное DNS-сообщение.
- [`net\dns\ares_dns_record_get_flags`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L137) — Получить флаги DNS-записи.
- [`net\dns\ares_dns_record_get_id`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L138) — Получить идентификатор DNS-запроса.
- [`net\dns\ares_dns_record_get_opcode`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L139) — Получить OpCode DNS-записи.
- [`net\dns\ares_dns_record_get_rcode`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L140) — Получить RCode DNS-записи.
- [`net\dns\ares_dns_record_rr_add`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L146) — Добавить запись ресурса в DNS-запись.
- [`net\dns\ares_dns_record_rr_cnt`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L147) — Получить число записей ресурсов в указанном разделе.
- [`net\dns\ares_dns_record_rr_del`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L148) — Удалить запись ресурса по разделу и индексу.
- [`net\dns\ares_dns_record_rr_get`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L149) — Получить запись ресурса для изменения по разделу и индексу.
- [`net\dns\ares_dns_record_rr_get_const`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L150) — Получить запись ресурса только для чтения по разделу и индексу.
- [`net\dns\ares_dns_record_set_id`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L151) — Заменить идентификатор DNS-запроса.
- [`net\dns\ares_dns_rr_add_abin`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L152) — Добавить значение двоичного массива `ABINP` для указанной записи ресурса и ключа.
- [`net\dns\ares_dns_rr_del_abin`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L153) — Удалить по индексу значение двоичного массива `ABINP` для указанной записи ресурса и ключа.
- [`net\dns\ares_dns_rr_del_opt_byid`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L154) — Удалить параметр записи ресурса RR по идентификатору.
- [`net\dns\ares_dns_rr_get_abin`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L155) — Получить указатель на данные двоичного массива по индексу.
- [`net\dns\ares_dns_rr_get_abin_cnt`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L156) — Получить число элементов массива сохранённых двоичных значений.
- [`net\dns\ares_dns_rr_get_addr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L157) — Получить указатель на IPv4-адрес.
- [`net\dns\ares_dns_rr_get_addr6`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L158) — Получить указатель на IPv6-адрес.
- [`net\dns\ares_dns_rr_get_bin`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L159) — Получить указатель на двоичные данные.
- [`net\dns\ares_dns_rr_get_class`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L160) — Получить класс записи ресурса.
- [`net\dns\ares_dns_rr_get_keys`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L161) — Получить список ключей записи ресурса, доступных для чтения или установки у данного типа.
- [`net\dns\ares_dns_rr_get_name`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L162) — Получить имя или имя узла записи ресурса.
- [`net\dns\ares_dns_rr_get_opt`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L163) — Получить параметр записи ресурса RR по индексу.
- [`net\dns\ares_dns_rr_get_opt_byid`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L164) — Получить параметр записи ресурса RR по ключу или идентификатору.
- [`net\dns\ares_dns_rr_get_opt_cnt`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L165) — Получить число параметров записи ресурса RR.
- [`net\dns\ares_dns_rr_get_str`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L166) — Получить указатель на строку.
- [`net\dns\ares_dns_rr_get_ttl`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L167) — Получить TTL записи ресурса.
- [`net\dns\ares_dns_rr_get_type`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L168) — Получить тип записи ресурса.
- [`net\dns\ares_dns_rr_get_u16`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L169) — Получить беззнаковое 16-битное целое.
- [`net\dns\ares_dns_rr_get_u32`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L170) — Получить беззнаковое 32-битное целое.
- [`net\dns\ares_dns_rr_get_u8`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L171) — Получить беззнаковое 8-битное целое.
- [`net\dns\ares_dns_rr_key_datatype`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L172) — Получить тип данных, связанный с ключом записи ресурса.
- [`net\dns\ares_dns_rr_key_to_rec_type`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L173) — Получить тип DNS-записи ресурса, связанный с её ключом.
- [`net\dns\ares_dns_rr_key_tostr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L174) — Получить строковое представление параметра ресурсной записи DNS.
- [`net\dns\ares_dns_rr_set_addr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L175) — Задать IPv4-адрес для записи ресурса и ключа.
- [`net\dns\ares_dns_rr_set_addr6`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L176) — Задать IPv6-адрес для записи ресурса и ключа.
- [`net\dns\ares_dns_rr_set_bin`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L177) — Задать двоичные данные `BIN` или `BINP` для записи ресурса и ключа.
- [`net\dns\ares_dns_rr_set_opt`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L178) — Задать параметр записи ресурса RR.
- [`net\dns\ares_dns_rr_set_str`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L179) — Задать строковые данные для записи ресурса и ключа.
- [`net\dns\ares_dns_rr_set_u16`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L180) — Установить беззнаковое 16-битное целое для записи ресурса и ключа.
- [`net\dns\ares_dns_rr_set_u32`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L181) — Установить беззнаковое 32-битное целое для записи ресурса и ключа.
- [`net\dns\ares_dns_rr_set_u8`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L182) — Установить беззнаковое 8-битное целое для записи ресурса и ключа.
- [`net\dns\ares_dns_section_tostr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L183) — Получить строковое представление секции ресурсных записей DNS.
- [`net\dns\ares_dns_write`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L184) — Записать полное сообщение DNS.
- [`net\dns\ares_parse_a_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L216)
- [`net\dns\ares_parse_aaaa_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L217)
- [`net\dns\ares_parse_caa_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L218)
- [`net\dns\ares_parse_mx_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L219)
- [`net\dns\ares_parse_naptr_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L220)
- [`net\dns\ares_parse_ns_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L221)
- [`net\dns\ares_parse_ptr_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L222)
- [`net\dns\ares_parse_soa_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L223)
- [`net\dns\ares_parse_srv_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L224)
- [`net\dns\ares_parse_txt_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L225)
- [`net\dns\ares_parse_txt_reply_ext`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L226)
- [`net\dns\ares_parse_uri_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L227)

<a id="purpose-addresses"></a>
## Адреса и имена

- [`net\dns\ares_expand_name`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L186)
- [`net\dns\ares_expand_string`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L187)
- [`net\dns\ares_free_hostent`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L190)
- [`net\dns\ares_freeaddrinfo`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L192)
- [`net\dns\ares_inet_ntop`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L203)
- [`net\dns\ares_inet_pton`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L204)

<a id="example-capi_fff5ee4c01044ed1"></a>
### Пример: `net\dns\ares_inet_pton`

Преобразование 127.0.0.1 в четыре IPv4-байта сетевого порядка [127,0,0,1].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_network_extra_cares\capi_fff5ee4c01044ed1(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `af` | Значение `AF_INET` целевой платформы, взятое из её заголовка или профиля, а не предположительно переносимый числовой литерал. |
| `src` | ASCII-строка `"127.0.0.1"` с завершающим NUL. |
| `dst` | Доступный для записи буфер размером не менее `sizeof(struct in_addr)` с выравниванием, подходящим для используемого представления IPv4-адреса. |

Условия примера:

- Преобразованию не нужны канал DNS, операции с сокетами или сетевое соединение.

В проверке примера ожидается: `1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/network_extra_cares.help.lmx)

<a id="purpose-resolver"></a>
## Resolver, события и параметры

- [`net\dns\ares_cancel`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L119)
- [`net\dns\ares_destroy`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L121)
- [`net\dns\ares_destroy_options`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L122)
- [`net\dns\ares_dup`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L185)
- [`net\dns\ares_fds`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L188)
- [`net\dns\ares_free_data`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L189)
- [`net\dns\ares_free_string`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L191)
- [`net\dns\ares_get_servers`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L193)
- [`net\dns\ares_get_servers_csv`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L194)
- [`net\dns\ares_get_servers_ports`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L195)
- [`net\dns\ares_getsock`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L201)
- [`net\dns\ares_init`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L205)
- [`net\dns\ares_init_options`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L206)
- [`net\dns\ares_library_android_initialized`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L207)
- [`net\dns\ares_library_cleanup`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L208)
- [`net\dns\ares_library_init`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L209)
- [`net\dns\ares_library_init_android`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L210)
- [`net\dns\ares_library_init_jvm`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L211)
- [`net\dns\ares_library_init_mem`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L212)
- [`net\dns\ares_library_initialized`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L213)
- [`net\dns\ares_process`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L229)
- [`net\dns\ares_process_fd`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L230)
- [`net\dns\ares_process_fds`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L231) — Обработать события нескольких файловых дескрипторов по назначенным им маскам.
- [`net\dns\ares_process_pending_write`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L232)
- [`net\dns\ares_queue_active_queries`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L235) — Получить общее число активных запросов, ожидающих ответа серверов.
- [`net\dns\ares_queue_wait_empty`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L236) — Ожидать уведомления об опустошении очереди запросов либо истечения тайм-аута.
- [`net\dns\ares_reinit`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L237)
- [`net\dns\ares_save_options`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L238)
- [`net\dns\ares_set_local_dev`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L244)
- [`net\dns\ares_set_local_ip4`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L245)
- [`net\dns\ares_set_local_ip6`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L246)
- [`net\dns\ares_set_pending_write_cb`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L247)
- [`net\dns\ares_set_server_state_callback`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L248)
- [`net\dns\ares_set_servers`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L249)
- [`net\dns\ares_set_servers_csv`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L250)
- [`net\dns\ares_set_servers_ports`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L251)
- [`net\dns\ares_set_servers_ports_csv`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L252)
- [`net\dns\ares_set_socket_callback`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L253)
- [`net\dns\ares_set_socket_configure_callback`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L254)
- [`net\dns\ares_set_socket_functions`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L255)
- [`net\dns\ares_set_socket_functions_ex`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L256) — Заменить нативные функции сокетов ОС переданным набором.
- [`net\dns\ares_set_sortlist`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L257)
- [`net\dns\ares_strerror`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L261)
- [`net\dns\ares_threadsafety`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L262) — Проверить, собрана ли c-ares с поддержкой потокобезопасности.
- [`net\dns\ares_timeout`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L263)
- [`net\dns\ares_version`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L264)

[Все группы операторов](../operators.ru.md)
