# Разрешение имён DNS

Разрешение имён DNS — библиотека c-ares.

[Все группы операторов](../operators.ru.md)

Группа: `net\dns`.

DNS превращает имя в адрес и возвращает другие записи домена. Создайте resolver с его настройками, отправьте запрос и обслуживайте сокеты и таймеры до callback. Ответ разбирают по типу записи, после чего освобождают полученные данные.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| c-ares | [Справка](../../docs/core_catalog/bindings/network_extra_cares.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_cares.lm3) | Асинхронные DNS-запросы и преобразования адресов. |

## Содержание

- [Запросы DNS](#purpose-queries)
- [Ответы и записи DNS](#purpose-answers)
- [Адреса и имена](#purpose-addresses)
- [Resolver, события и параметры](#purpose-resolver)

<a id="purpose-queries"></a>
## Запросы DNS

Запрос выбирает имя, класс и тип записи; callback получает исход запроса.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\dns\ares_create_query`

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\dns\ares_dns_record_query_add` — Добавить запрос в DNS-запись.
- `net\dns\ares_dns_record_query_cnt` — Получить число запросов в DNS-записи.
- `net\dns\ares_mkquery`
- `net\dns\ares_query`
- `net\dns\ares_query_dnsrec` — Выполнить DNS-запрос, передав разобранную DNS-запись в callback.
- `net\dns\ares_search`
- `net\dns\ares_search_dnsrec` — Найти полное DNS-сообщение.
- `net\dns\ares_send`
- `net\dns\ares_send_dnsrec` — Отправить DNS-запрос как `ares_dns_record_t`, передав разобранный ответ в callback.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\dns\ares_dns_record_query_get` — Получить данные запроса по указанному индексу.
- `net\dns\ares_dns_record_query_set_name` — Заменить имя DNS-вопроса.
- `net\dns\ares_getaddrinfo`
- `net\dns\ares_gethostbyaddr`
- `net\dns\ares_gethostbyname`
- `net\dns\ares_gethostbyname_file`
- `net\dns\ares_getnameinfo`

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `net\dns\ares_dns_record_query_set_type` — Заменить тип DNS-вопроса.

<a id="purpose-answers"></a>
## Ответы и записи DNS

Разбирайте ответ методом нужного типа записи, затем освобождайте выделенные для него данные.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\dns\ares_dns_addr_to_ptr` — Преобразовать IP-адрес в формат PTR для `in-addr.arpa` или `in6.arpa`.
- `net\dns\ares_dns_class_fromstr` — Преобразовать строковое имя класса DNS в `ares_dns_class_t`.
- `net\dns\ares_dns_class_tostr` — Получить строковое представление класса DNS.
- `net\dns\ares_dns_opcode_tostr` — Получить строковое представление `OpCode` DNS.
- `net\dns\ares_dns_parse` — Разобрать полное DNS-сообщение.
- `net\dns\ares_dns_pton` — Преобразовать корректный IPv4- или IPv6-адрес в `ares_addr` и вернуть указатель на адрес в сетевом порядке байтов и его длину — 4 или 16.
- `net\dns\ares_dns_rcode_tostr` — Преобразовать строковый код ответа DNS в `ares_dns_rcode_t`.
- `net\dns\ares_dns_rec_type_fromstr` — Преобразовать строковый тип DNS-записи в `ares_dns_rec_type_t`.
- `net\dns\ares_dns_rec_type_tostr` — Получить строковое представление типа DNS-записи.
- `net\dns\ares_dns_record_duplicate` — Скопировать полное DNS-сообщение.
- `net\dns\ares_dns_record_rr_add` — Добавить запись ресурса в DNS-запись.
- `net\dns\ares_dns_record_rr_cnt` — Получить число записей ресурсов в указанном разделе.
- `net\dns\ares_dns_record_rr_del` — Удалить запись ресурса по разделу и индексу.
- `net\dns\ares_dns_rr_add_abin` — Добавить значение двоичного массива `ABINP` для указанной записи ресурса и ключа.
- `net\dns\ares_dns_rr_del_abin` — Удалить по индексу значение двоичного массива `ABINP` для указанной записи ресурса и ключа.
- `net\dns\ares_dns_rr_del_opt_byid` — Удалить параметр записи ресурса RR по идентификатору.
- `net\dns\ares_dns_rr_key_datatype` — Получить тип данных, связанный с ключом записи ресурса.
- `net\dns\ares_dns_rr_key_to_rec_type` — Получить тип DNS-записи ресурса, связанный с её ключом.
- `net\dns\ares_dns_rr_key_tostr` — Получить строковое представление параметра ресурсной записи DNS.
- `net\dns\ares_dns_section_tostr` — Получить строковое представление секции ресурсных записей DNS.
- `net\dns\ares_dns_write` — Записать полное сообщение DNS.
- `net\dns\ares_parse_a_reply`
- `net\dns\ares_parse_aaaa_reply`
- `net\dns\ares_parse_caa_reply`
- `net\dns\ares_parse_mx_reply`
- `net\dns\ares_parse_naptr_reply`
- `net\dns\ares_parse_ns_reply`
- `net\dns\ares_parse_ptr_reply`
- `net\dns\ares_parse_soa_reply`
- `net\dns\ares_parse_srv_reply`
- `net\dns\ares_parse_txt_reply`
- `net\dns\ares_parse_txt_reply_ext`
- `net\dns\ares_parse_uri_reply`

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\dns\ares_dns_opt_get_datatype` — Подобрать тип данных для интерпретации дополнительного параметра ресурсной записи DNS.
- `net\dns\ares_dns_opt_get_name` — Получить имя дополнительного параметра ресурсной записи DNS, если параметр известен.
- `net\dns\ares_dns_record_get_flags` — Получить флаги DNS-записи.
- `net\dns\ares_dns_record_get_id` — Получить идентификатор DNS-запроса.
- `net\dns\ares_dns_record_get_opcode` — Получить OpCode DNS-записи.
- `net\dns\ares_dns_record_get_rcode` — Получить RCode DNS-записи.
- `net\dns\ares_dns_record_rr_get` — Получить запись ресурса для изменения по разделу и индексу.
- `net\dns\ares_dns_record_rr_get_const` — Получить запись ресурса только для чтения по разделу и индексу.
- `net\dns\ares_dns_rr_get_abin` — Получить указатель на данные двоичного массива по индексу.
- `net\dns\ares_dns_rr_get_abin_cnt` — Получить число элементов массива сохранённых двоичных значений.
- `net\dns\ares_dns_rr_get_addr` — Получить указатель на IPv4-адрес.
- `net\dns\ares_dns_rr_get_addr6` — Получить указатель на IPv6-адрес.
- `net\dns\ares_dns_rr_get_bin` — Получить указатель на двоичные данные.
- `net\dns\ares_dns_rr_get_class` — Получить класс записи ресурса.
- `net\dns\ares_dns_rr_get_keys` — Получить список ключей записи ресурса, доступных для чтения или установки у данного типа.
- `net\dns\ares_dns_rr_get_name` — Получить имя или имя узла записи ресурса.
- `net\dns\ares_dns_rr_get_opt` — Получить параметр записи ресурса RR по индексу.
- `net\dns\ares_dns_rr_get_opt_byid` — Получить параметр записи ресурса RR по ключу или идентификатору.
- `net\dns\ares_dns_rr_get_opt_cnt` — Получить число параметров записи ресурса RR.
- `net\dns\ares_dns_rr_get_str` — Получить указатель на строку.
- `net\dns\ares_dns_rr_get_ttl` — Получить TTL записи ресурса.
- `net\dns\ares_dns_rr_get_type` — Получить тип записи ресурса.
- `net\dns\ares_dns_rr_get_u16` — Получить беззнаковое 16-битное целое.
- `net\dns\ares_dns_rr_get_u32` — Получить беззнаковое 32-битное целое.
- `net\dns\ares_dns_rr_get_u8` — Получить беззнаковое 8-битное целое.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\dns\ares_dns_record_create` — Создать объект DNS-записи.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `net\dns\ares_dns_record_destroy` — Уничтожить объект DNS-записи.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `net\dns\ares_dns_record_set_id` — Заменить идентификатор DNS-запроса.
- `net\dns\ares_dns_rr_set_addr` — Задать IPv4-адрес для записи ресурса и ключа.
- `net\dns\ares_dns_rr_set_addr6` — Задать IPv6-адрес для записи ресурса и ключа.
- `net\dns\ares_dns_rr_set_bin` — Задать двоичные данные `BIN` или `BINP` для записи ресурса и ключа.
- `net\dns\ares_dns_rr_set_opt` — Задать параметр записи ресурса RR.
- `net\dns\ares_dns_rr_set_str` — Задать строковые данные для записи ресурса и ключа.
- `net\dns\ares_dns_rr_set_u16` — Установить беззнаковое 16-битное целое для записи ресурса и ключа.
- `net\dns\ares_dns_rr_set_u32` — Установить беззнаковое 32-битное целое для записи ресурса и ключа.
- `net\dns\ares_dns_rr_set_u8` — Установить беззнаковое 8-битное целое для записи ресурса и ключа.

<a id="purpose-addresses"></a>
## Адреса и имена

Преобразования отделяют строковое имя, числовой адрес и их структурное представление.

- `net\dns\ares_expand_name`
- `net\dns\ares_expand_string`
- `net\dns\ares_free_hostent`
- `net\dns\ares_freeaddrinfo`
- `net\dns\ares_inet_ntop`
- `net\dns\ares_inet_pton`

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

[Пример на LMX](../../docs/core_catalog/bindings/network_extra_cares.help.lmx#L58) · [Тест на LMX](../../docs/core_catalog/bindings/network_extra_cares.help.lmx#L95)


<a id="purpose-resolver"></a>
## Resolver, события и параметры

Resolver хранит серверы, параметры и активные запросы; его сокеты и таймеры обслуживают до завершения работы.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\dns\ares_cancel`
- `net\dns\ares_dup`
- `net\dns\ares_fds`
- `net\dns\ares_process`
- `net\dns\ares_process_fd`
- `net\dns\ares_process_fds` — Обработать события нескольких файловых дескрипторов по назначенным им маскам.
- `net\dns\ares_process_pending_write`
- `net\dns\ares_queue_active_queries` — Получить общее число активных запросов, ожидающих ответа серверов.
- `net\dns\ares_queue_wait_empty` — Ожидать уведомления об опустошении очереди запросов либо истечения тайм-аута.
- `net\dns\ares_save_options`
- `net\dns\ares_strerror`
- `net\dns\ares_threadsafety` — Проверить, собрана ли c-ares с поддержкой потокобезопасности.
- `net\dns\ares_timeout`

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `net\dns\ares_destroy`
- `net\dns\ares_destroy_options`
- `net\dns\ares_free_data`
- `net\dns\ares_free_string`
- `net\dns\ares_library_cleanup`

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\dns\ares_get_servers`
- `net\dns\ares_get_servers_csv`
- `net\dns\ares_get_servers_ports`
- `net\dns\ares_getsock`
- `net\dns\ares_version`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\dns\ares_init`
- `net\dns\ares_init_options`
- `net\dns\ares_library_android_initialized`
- `net\dns\ares_library_init`
- `net\dns\ares_library_init_android`
- `net\dns\ares_library_init_jvm`
- `net\dns\ares_library_init_mem`
- `net\dns\ares_library_initialized`
- `net\dns\ares_reinit`

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `net\dns\ares_set_local_dev`
- `net\dns\ares_set_local_ip4`
- `net\dns\ares_set_local_ip6`
- `net\dns\ares_set_pending_write_cb`
- `net\dns\ares_set_server_state_callback`
- `net\dns\ares_set_servers`
- `net\dns\ares_set_servers_csv`
- `net\dns\ares_set_servers_ports`
- `net\dns\ares_set_servers_ports_csv`
- `net\dns\ares_set_socket_callback`
- `net\dns\ares_set_socket_configure_callback`
- `net\dns\ares_set_socket_functions`
- `net\dns\ares_set_socket_functions_ex` — Заменить нативные функции сокетов ОС переданным набором.
- `net\dns\ares_set_sortlist`

[Все группы операторов](../operators.ru.md)
