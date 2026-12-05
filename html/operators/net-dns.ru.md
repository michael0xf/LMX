# Разрешение имён DNS

Разрешение имён DNS — библиотека c-ares.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и применение |
| --- | --- |
| `name`, `dnsclass`, `type`, `id`, `rd` | Name, dnsclass и type задают DNS-вопрос; id — идентификатор запроса, rd — требование рекурсивного разрешения. |
| `buf`, `buflen`, `max_udp_size` | Buf получает выделенный DNS-пакет, buflen — его длину в байтах. Max_udp_size объявляет допустимый размер UDP payload для EDNS; ноль отключает добавление этой опции. |

- [`net\dns\ares_create_query`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1264)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `channel`, `dnsrec`, `name`, `qtype`, `qclass`, `dnsclass`, `type`, `id`, `rd` | Channel обслуживает запрос. Name/type/class задаёт вопрос; query_add добавляет его в dnsrec. Mkquery также принимает id и флаг рекурсии rd. |
| `buf`, `buflen`, `qbuf`, `qlen` | Mkquery возвращает выделенный пакет и его длину через buf/buflen. Send читает qlen байтов готового пакета qbuf. |
| `callback`, `arg`, `qid` | Callback получает ответ и переданный arg после завершения запроса. Qid возвращает назначенный идентификатор запроса. |

- [`net\dns\ares_dns_record_query_add`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1536) — Добавить запрос в DNS-запись.
- [`net\dns\ares_dns_record_query_cnt`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1551) — Получить число запросов в DNS-записи.
- [`net\dns\ares_mkquery`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2474)
- [`net\dns\ares_query`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2722)
- [`net\dns\ares_query_dnsrec`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2739) — Выполнить DNS-запрос, передав разобранную DNS-запись в callback.
- [`net\dns\ares_search`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2808)
- [`net\dns\ares_search_dnsrec`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2825) — Найти полное DNS-сообщение.
- [`net\dns\ares_send`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2840)
- [`net\dns\ares_send_dnsrec`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2856) — Отправить DNS-запрос как `ares_dns_record_t`, передав разобранный ответ в callback.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `dnsrec`, `idx`, `name`, `qtype`, `qclass` | Idx выбирает вопрос в dnsrec. Query_get возвращает его имя, type и class через выходные указатели; set_name читает новое имя. |
| `channel`, `node`, `service`, `addr`, `addrlen`, `family`, `sa`, `salen`, `flags` | Channel выполняет поиск по имени node/name, service или адресу addr/sa. Family выбирает семейство адреса; addrlen/salen — размер адреса в байтах. Flags управляет getnameinfo. |
| `hints`, `callback`, `arg`, `host` | Hints задаёт требования к результатам getaddrinfo. Callback получает асинхронный результат с arg; gethostbyname_file возвращает host непосредственно через указатель. |

- [`net\dns\ares_dns_record_query_get`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1563) — Получить данные запроса по указанному индексу.
- [`net\dns\ares_dns_record_query_set_name`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1579) — Заменить имя DNS-вопроса.
- [`net\dns\ares_getaddrinfo`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2284)
- [`net\dns\ares_gethostbyaddr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2301)
- [`net\dns\ares_gethostbyname`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2318)
- [`net\dns\ares_gethostbyname_file`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2334)
- [`net\dns\ares_getnameinfo`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2349)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`dnsrec` — DNS record; `idx` выбирает вопрос в его массиве, `qtype` задаёт новый тип этого вопроса.

- [`net\dns\ares_dns_record_query_set_type`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1593) — Заменить тип DNS-вопроса.

<a id="purpose-answers"></a>
## Ответы и записи DNS

Разбирайте ответ методом нужного типа записи, затем освобождайте выделенные для него данные.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `buf`, `buf_len`, `abuf`, `alen`, `flags`, `dnsrec` | Parse читает DNS-пакет buf/abuf заданной байтовой длины и возвращает dnsrec; flags управляет разбором. Write читает dnsrec и возвращает выделенный buf с длиной buf_len. |
| `dns_rr`, `rr_out`, `sect`, `idx`, `key`, `opt`, `name`, `type`, `rclass`, `ttl` | Rr_add создаёт запись name/type/rclass в секции sect, задаёт TTL в секундах и возвращает rr_out. Idx выбирает удаляемую запись/элемент, key — поле записи, opt — ID опции. |
| `val`, `len` | Add_abin добавляет к массивному полю key входной участок val длиной len байтов. |
| `ipaddr`, `addr`, `out_len`, `addrlen`, `family` | Pton читает текст ipaddr, заполняет addr и возвращает длину двоичного адреса через out_len. Addr_to_ptr читает адрес. Parse_ptr_reply получает исходный адрес addr с длиной addrlen и family. |
| `host`, `addrttls`, `naddrttls`, `caa_out`, `mx_out`, `naptr_out`, `soa_out`, `srv_out`, `txt_out`, `uri_out` | Parse_*_reply возвращает разобранный ответ через соответствующий выход. Naddrttls передаёт ёмкость массива addrttls в элементах и возвращает число записанных адресов с TTL. |
| `qclass`, `str`, `opcode`, `rcode`, `qtype`, `section` | Fromstr читает строку str и записывает enum qclass/qtype. Tostr преобразует переданный class/type/opcode/rcode/section/key в текст. |

- [`net\dns\ares_dns_addr_to_ptr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1307) — Преобразовать IP-адрес в формат PTR для `in-addr.arpa` или `in6.arpa`.
- [`net\dns\ares_dns_class_fromstr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1319) — Преобразовать строковое имя класса DNS в `ares_dns_class_t`.
- [`net\dns\ares_dns_class_tostr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1332) — Получить строковое представление класса DNS.
- [`net\dns\ares_dns_opcode_tostr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1344) — Получить строковое представление `OpCode` DNS.
- [`net\dns\ares_dns_parse`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1382) — Разобрать полное DNS-сообщение.
- [`net\dns\ares_dns_pton`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1397) — Преобразовать корректный IPv4- или IPv6-адрес в `ares_addr` и вернуть указатель на адрес в сетевом порядке байтов и его длину — 4 или 16.
- [`net\dns\ares_dns_rcode_tostr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1411) — Преобразовать строковый код ответа DNS в `ares_dns_rcode_t`.
- [`net\dns\ares_dns_rec_type_fromstr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1423) — Преобразовать строковый тип DNS-записи в `ares_dns_rec_type_t`.
- [`net\dns\ares_dns_rec_type_tostr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1436) — Получить строковое представление типа DNS-записи.
- [`net\dns\ares_dns_record_duplicate`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1476) — Скопировать полное DNS-сообщение.
- [`net\dns\ares_dns_record_rr_add`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1607) — Добавить запись ресурса в DNS-запись.
- [`net\dns\ares_dns_record_rr_cnt`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1625) — Получить число записей ресурсов в указанном разделе.
- [`net\dns\ares_dns_record_rr_del`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1638) — Удалить запись ресурса по разделу и индексу.
- [`net\dns\ares_dns_rr_add_abin`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1693) — Добавить значение двоичного массива `ABINP` для указанной записи ресурса и ключа.
- [`net\dns\ares_dns_rr_del_abin`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1708) — Удалить по индексу значение двоичного массива `ABINP` для указанной записи ресурса и ключа.
- [`net\dns\ares_dns_rr_del_opt_byid`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1722) — Удалить параметр записи ресурса RR по идентификатору.
- [`net\dns\ares_dns_rr_key_datatype`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1962) — Получить тип данных, связанный с ключом записи ресурса.
- [`net\dns\ares_dns_rr_key_to_rec_type`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1974) — Получить тип DNS-записи ресурса, связанный с её ключом.
- [`net\dns\ares_dns_rr_key_tostr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1986) — Получить строковое представление параметра ресурсной записи DNS.
- [`net\dns\ares_dns_section_tostr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2113) — Получить строковое представление секции ресурсных записей DNS.
- [`net\dns\ares_dns_write`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2125) — Записать полное сообщение DNS.
- [`net\dns\ares_parse_a_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2492)
- [`net\dns\ares_parse_aaaa_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2508)
- [`net\dns\ares_parse_caa_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2524)
- [`net\dns\ares_parse_mx_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2538)
- [`net\dns\ares_parse_naptr_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2552)
- [`net\dns\ares_parse_ns_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2566)
- [`net\dns\ares_parse_ptr_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2580)
- [`net\dns\ares_parse_soa_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2597)
- [`net\dns\ares_parse_srv_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2611)
- [`net\dns\ares_parse_txt_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2625)
- [`net\dns\ares_parse_txt_reply_ext`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2639)
- [`net\dns\ares_parse_uri_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2653)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `dnsrec`, `dns_rr`, `rr`, `sect`, `idx`, `key`, `opt`, `type` | Dnsrec хранит сообщение, dns_rr/rr — отдельную запись. Sect/idx выбирает запись, key — поле; opt либо idx выбирает опцию поля. Type задаёт тип записи для запроса списка ключей. |
| `len`, `val`, `val_len`, `cnt` | Len/val_len получает размер двоичного значения в байтах; val возвращает указатель на данные опции. Cnt получает число ключей, возвращённых get_keys. Данные getter принадлежат записи. |

- [`net\dns\ares_dns_opt_get_datatype`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1356) — Подобрать тип данных для интерпретации дополнительного параметра ресурсной записи DNS.
- [`net\dns\ares_dns_opt_get_name`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1369) — Получить имя дополнительного параметра ресурсной записи DNS, если параметр известен.
- [`net\dns\ares_dns_record_get_flags`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1488) — Получить флаги DNS-записи.
- [`net\dns\ares_dns_record_get_id`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1500) — Получить идентификатор DNS-запроса.
- [`net\dns\ares_dns_record_get_opcode`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1512) — Получить OpCode DNS-записи.
- [`net\dns\ares_dns_record_get_rcode`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1524) — Получить RCode DNS-записи.
- [`net\dns\ares_dns_record_rr_get`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1652) — Получить запись ресурса для изменения по разделу и индексу.
- [`net\dns\ares_dns_record_rr_get_const`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1666) — Получить запись ресурса только для чтения по разделу и индексу.
- [`net\dns\ares_dns_rr_get_abin`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1736) — Получить указатель на данные двоичного массива по индексу.
- [`net\dns\ares_dns_rr_get_abin_cnt`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1751) — Получить число элементов массива сохранённых двоичных значений.
- [`net\dns\ares_dns_rr_get_addr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1764) — Получить указатель на IPv4-адрес.
- [`net\dns\ares_dns_rr_get_addr6`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1777) — Получить указатель на IPv6-адрес.
- [`net\dns\ares_dns_rr_get_bin`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1790) — Получить указатель на двоичные данные.
- [`net\dns\ares_dns_rr_get_class`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1804) — Получить класс записи ресурса.
- [`net\dns\ares_dns_rr_get_keys`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1816) — Получить список ключей записи ресурса, доступных для чтения или установки у данного типа.
- [`net\dns\ares_dns_rr_get_name`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1829) — Получить имя или имя узла записи ресурса.
- [`net\dns\ares_dns_rr_get_opt`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1841) — Получить параметр записи ресурса RR по индексу.
- [`net\dns\ares_dns_rr_get_opt_byid`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1857) — Получить параметр записи ресурса RR по ключу или идентификатору.
- [`net\dns\ares_dns_rr_get_opt_cnt`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1873) — Получить число параметров записи ресурса RR.
- [`net\dns\ares_dns_rr_get_str`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1886) — Получить указатель на строку.
- [`net\dns\ares_dns_rr_get_ttl`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1899) — Получить TTL записи ресурса.
- [`net\dns\ares_dns_rr_get_type`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1911) — Получить тип записи ресурса.
- [`net\dns\ares_dns_rr_get_u16`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1923) — Получить беззнаковое 16-битное целое.
- [`net\dns\ares_dns_rr_get_u32`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1936) — Получить беззнаковое 32-битное целое.
- [`net\dns\ares_dns_rr_get_u8`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1949) — Получить беззнаковое 8-битное целое.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`dnsrec`, `id`, `flags`, `opcode`, `rcode` — Dnsrec получает новое DNS-сообщение. Id, flags, opcode и rcode задают его заголовок: идентификатор, флаги, вид операции и код ответа.

- [`net\dns\ares_dns_record_create`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1448) — Создать объект DNS-записи.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`dnsrec` — DNS record, который destroy освобождает вместе с принадлежащими ему данными.

- [`net\dns\ares_dns_record_destroy`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1464) — Уничтожить объект DNS-записи.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `dnsrec`, `id`, `dns_rr`, `key`, `opt` | Set_id меняет идентификатор сообщения dnsrec. Остальные setters выбирают поле key записи dns_rr; set_opt дополнительно выбирает ID опции opt. |
| `addr`, `val`, `len`, `val_len` | Addr/val — новое значение поля: адрес, строка, число либо двоичные данные. Len/val_len задаёт длину двоичных данных в байтах. |

- [`net\dns\ares_dns_record_set_id`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1680) — Заменить идентификатор DNS-запроса.
- [`net\dns\ares_dns_rr_set_addr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1998) — Задать IPv4-адрес для записи ресурса и ключа.
- [`net\dns\ares_dns_rr_set_addr6`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2012) — Задать IPv6-адрес для записи ресурса и ключа.
- [`net\dns\ares_dns_rr_set_bin`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2026) — Задать двоичные данные `BIN` или `BINP` для записи ресурса и ключа.
- [`net\dns\ares_dns_rr_set_opt`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2041) — Задать параметр записи ресурса RR.
- [`net\dns\ares_dns_rr_set_str`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2057) — Задать строковые данные для записи ресурса и ключа.
- [`net\dns\ares_dns_rr_set_u16`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2071) — Установить беззнаковое 16-битное целое для записи ресурса и ключа.
- [`net\dns\ares_dns_rr_set_u32`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2085) — Установить беззнаковое 32-битное целое для записи ресурса и ключа.
- [`net\dns\ares_dns_rr_set_u8`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2099) — Установить беззнаковое 8-битное целое для записи ресурса и ключа.

<a id="purpose-addresses"></a>
## Адреса и имена

Преобразования отделяют строковое имя, числовой адрес и их структурное представление.

| Аргументы | Назначение и применение |
| --- | --- |
| `encoded`, `abuf`, `alen`, `s`, `enclen` | Encoded указывает имя/строку внутри DNS-пакета abuf длиной alen байтов. Expand возвращает выделенную строку через s; enclen получает число занятых байтов исходного кодирования. |
| `af`, `src`, `dst`, `size` | Ntop читает двоичный src и пишет текст в dst ёмкостью size байтов. Pton читает текст src и пишет двоичный dst; af выбирает IPv4/IPv6. |
| `host`, `ai` | Объект hostent или addrinfo, освобождаемый соответствующей функцией. |

- [`net\dns\ares_expand_name`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2152)
- [`net\dns\ares_expand_string`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2168)
- [`net\dns\ares_free_hostent`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2210)
- [`net\dns\ares_freeaddrinfo`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2234)
- [`net\dns\ares_inet_ntop`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2380)
- [`net\dns\ares_inet_pton`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2395)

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

| Аргументы | Назначение и применение |
| --- | --- |
| `channel`, `dest`, `src` | Channel — обслуживаемый resolver. Dup читает src и возвращает новый channel через dest. |
| `read_fds`, `write_fds`, `read_fd`, `write_fd`, `events`, `nevents`, `flags` | Fds заполняет наборы для ожидания; process читает готовые наборы/дескрипторы. Process_fds получает nevents событий events; flags задаёт режим их обработки. |
| `timeout_ms`, `maxtv`, `tv` | Queue_wait_empty ждёт не дольше timeout_ms миллисекунд. Timeout сравнивает ближайший срок resolver с maxtv и при необходимости записывает выбранное ожидание в tv. |
| `options`, `optmask`, `code` | Save_options записывает настройки в options и их маску в optmask. Code задаёт код для strerror. |

- [`net\dns\ares_cancel`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1252)
- [`net\dns\ares_dup`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2139)
- [`net\dns\ares_fds`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2184)
- [`net\dns\ares_process`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2667)
- [`net\dns\ares_process_fd`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2681)
- [`net\dns\ares_process_fds`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2695) — Обработать события нескольких файловых дескрипторов по назначенным им маскам.
- [`net\dns\ares_process_pending_write`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2710)
- [`net\dns\ares_queue_active_queries`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2757) — Получить общее число активных запросов, ожидающих ответа серверов.
- [`net\dns\ares_queue_wait_empty`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2769) — Ожидать уведомления об опустошении очереди запросов либо истечения тайм-аута.
- [`net\dns\ares_save_options`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2794)
- [`net\dns\ares_strerror`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L3060)
- [`net\dns\ares_threadsafety`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L3072) — Проверить, собрана ли c-ares с поддержкой потокобезопасности.
- [`net\dns\ares_timeout`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L3083)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`channel`, `options`, `dataptr`, `str` — Destroy освобождает channel, destroy_options — сохранённые options. Free_data/free_string освобождает результат c-ares соответствующего вида через dataptr/str. Library_cleanup аргументов не принимает.

- [`net\dns\ares_destroy`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1283)
- [`net\dns\ares_destroy_options`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1295)
- [`net\dns\ares_free_data`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2198)
- [`net\dns\ares_free_string`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2222)
- [`net\dns\ares_library_cleanup`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1231)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `channel`, `servers` | Channel — resolver, чьи DNS-серверы запрашиваются. Servers получает выделенный список адресов; get_servers_csv возвращает строку результатом. |
| `socks`, `numsocks`, `version` | Getsock заполняет массив socks ёмкостью numsocks элементов и возвращает маску готовности для ожидания. Version получает числовой номер версии; результат version — её строка. |

- [`net\dns\ares_get_servers`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2246)
- [`net\dns\ares_get_servers_csv`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2259)
- [`net\dns\ares_get_servers_ports`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2271)
- [`net\dns\ares_getsock`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2366)
- [`net\dns\ares_version`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L3097)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `channelptr`, `options`, `optmask`, `channel`, `flags` | Init возвращает новый resolver через channelptr; options задаёт настройки, выбранные optmask. Reinit обновляет channel. Flags выбирает глобальную инициализацию библиотеки. |
| `connectivity_manager`, `jvm`, `amalloc`, `afree`, `arealloc` | Connectivity_manager и jvm подключают системное разрешение имён Android. Amalloc/afree/arealloc заменяют функции управления памятью. |

- [`net\dns\ares_init`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2409)
- [`net\dns\ares_init_options`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2421)
- [`net\dns\ares_library_android_initialized`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1225)
- [`net\dns\ares_library_init`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1236)
- [`net\dns\ares_library_init_android`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2435)
- [`net\dns\ares_library_init_jvm`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2447)
- [`net\dns\ares_library_init_mem`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2459)
- [`net\dns\ares_library_initialized`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1244)
- [`net\dns\ares_reinit`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2782)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `channel`, `local_dev_name`, `local_ip`, `local_ip6` | Channel — настраиваемый resolver. Local_dev_name выбирает сетевой интерфейс; local_ip/local_ip6 задаёт локальный IPv4/IPv6-адрес для его сокетов. |
| `servers`, `sortstr` | Servers задаёт DNS-серверы списком адресов либо CSV-строкой. Sortstr описывает порядок сортировки полученных адресов по сетям. |
| `callback`, `user_data`, `funcs` | Callback с user_data обрабатывает создание/настройку сокетов, изменение состояния сервера либо ожидание записи — по выбранному setter. Funcs задаёт набор функций сокетов с тем же user_data. |

- [`net\dns\ares_set_local_dev`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2872)
- [`net\dns\ares_set_local_ip4`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2885)
- [`net\dns\ares_set_local_ip6`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2898)
- [`net\dns\ares_set_pending_write_cb`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2911)
- [`net\dns\ares_set_server_state_callback`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2925)
- [`net\dns\ares_set_servers`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2939)
- [`net\dns\ares_set_servers_csv`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2952)
- [`net\dns\ares_set_servers_ports`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2965)
- [`net\dns\ares_set_servers_ports_csv`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2978)
- [`net\dns\ares_set_socket_callback`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2991)
- [`net\dns\ares_set_socket_configure_callback`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L3005)
- [`net\dns\ares_set_socket_functions`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L3019)
- [`net\dns\ares_set_socket_functions_ex`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L3033) — Заменить нативные функции сокетов ОС переданным набором.
- [`net\dns\ares_set_sortlist`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L3047)

[Все группы операторов](../operators.ru.md)
