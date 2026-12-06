# Разрешение имён DNS

Разрешение имён DNS — библиотека c-ares.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\dns`.

DNS превращает имя в адрес и возвращает другие записи домена. Создайте resolver с его настройками, отправьте запрос и обслуживайте сокеты и таймеры до callback. Ответ разбирают по типу записи, после чего освобождают полученные данные.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| c-ares | [Справка](../../docs/core_catalog/bindings/network_extra_cares.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L4245) | Асинхронные DNS-запросы и преобразования адресов. |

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

- [`net\dns\ares_create_query`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d3385e7b78e22336)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L965)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d3385e7b78e22336).

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `channel`, `dnsrec`, `name`, `qtype`, `qclass`, `dnsclass`, `type`, `id`, `rd` | Channel обслуживает запрос. Name/type/class задаёт вопрос; query_add добавляет его в dnsrec. Mkquery также принимает id и флаг рекурсии rd. |
| `buf`, `buflen`, `qbuf`, `qlen` | Mkquery возвращает выделенный пакет и его длину через buf/buflen. Send читает qlen байтов готового пакета qbuf. |
| `callback`, `arg`, `qid` | Callback получает ответ и переданный arg после завершения запроса. Qid возвращает назначенный идентификатор запроса. |

- [`net\dns\ares_dns_record_query_add`](../../docs/core_catalog/bindings/net.lm2#L5385)

  Add a query to the DNS Record. Typically a record will have only 1 query. Most DNS servers will reject queries with more than 1 question.

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_query_add(dnsrec := input_dnsrec; name := input_name; qtype := input_qtype; qclass := input_qclass)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L640) · [ares_dns_record.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L649)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8f93739099bd771c).

- [`net\dns\ares_dns_record_query_cnt`](../../docs/core_catalog/bindings/net.lm2#L4432)

  Get the count of queries in the DNS Record

  **Результат:** count of queries

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_query_cnt(dnsrec := input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L680) · [ares_dns_record.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L685)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4218afbeac84ae3a).

- [`net\dns\ares_mkquery`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_34f55336748dadb8)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L969)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_34f55336748dadb8).

- [`net\dns\ares_query`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_53cf74c128c6a1db)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L844)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_53cf74c128c6a1db).

- [`net\dns\ares_query_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L5150)

  Perform a DNS query with a callback containing the parsed DNS record.

  **Результат:** One of the c-ares status codes.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_query_dnsrec(channel := input_channel; name := input_name; dnsclass := input_dnsclass; type := input_type; callback := input_callback; arg := input_arg; qid := input_qid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L848) · [ares.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L860)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_11409c9d5a38c999).

- [`net\dns\ares_search`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1e5f90fa5f6dcce2)

  Search for a DNS name with given class and type. Wrapper around ares_search_int() where the DNS record to search is first constructed.

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares_search.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_search.c#L428) · [ares.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L867)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1e5f90fa5f6dcce2).

- [`net\dns\ares_search_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L5087)

  Search for a complete DNS message.

  **Результат:** One of the c-ares status codes.  In all cases, except
  ARES_EFORMERR due to misuse, this error code will also be sent
  to the provided callback.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_search_dnsrec(channel := input_channel; dnsrec := input_dnsrec; callback := input_callback; arg := input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_search.c:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_search.c#L477) · [ares.h:871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L871)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_02347021975fa015).

- [`net\dns\ares_send`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_46361b7488313b91)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L824)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_46361b7488313b91).

- [`net\dns\ares_send_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L5067)

  Send a DNS query as an ares_dns_record_t with a callback containing the parsed DNS record.

  **Результат:** One of the c-ares status codes.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_send_dnsrec(channel := input_channel; dnsrec := input_dnsrec; callback := input_callback; arg := input_arg; qid := input_qid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L828) · [ares.h:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L839)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fe47db7a87993a61).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `dnsrec`, `idx`, `name`, `qtype`, `qclass` | Idx выбирает вопрос в dnsrec. Query_get возвращает его имя, type и class через выходные указатели; set_name читает новое имя. |
| `channel`, `node`, `service`, `addr`, `addrlen`, `family`, `sa`, `salen`, `flags` | Channel выполняет поиск по имени node/name, service или адресу addr/sa. Family выбирает семейство адреса; addrlen/salen — размер адреса в байтах. Flags управляет getnameinfo. |
| `hints`, `callback`, `arg`, `host` | Hints задаёт требования к результатам getaddrinfo. Callback получает асинхронный результат с arg; gethostbyname_file возвращает host непосредственно через указатель. |

- [`net\dns\ares_dns_record_query_get`](../../docs/core_catalog/bindings/net.lm2#L4644)

  Get the data about the query at the provided index.

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_query_get(dnsrec := input_dnsrec; idx := input_idx; name := input_name; qtype := input_qtype; qclass := input_qclass)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L687) · [ares_dns_record.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L698)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_feb5df27859f4cd1).

- [`net\dns\ares_dns_record_query_set_name`](../../docs/core_catalog/bindings/net.lm2#L5432)

  Replace the question name with a new name. This may be used when performing a search with aliases.

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_query_set_name(dnsrec := input_dnsrec; idx := input_idx; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L654) · [ares_dns_record.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L665)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_7b3036322d12205c).

- [`net\dns\ares_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L5169)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_getaddrinfo(channel := input_channel; node := input_node; service := input_service; hints := input_hints; callback := input_callback; arg := input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L551)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_15f3c8db47e42d04).

- [`net\dns\ares_gethostbyaddr`](../../docs/core_catalog/bindings/net.lm2#L5279)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_gethostbyaddr(channel := input_channel; addr := input_addr; addrlen := input_addrlen; family := input_family; callback := input_callback; arg := input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L895)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_89577fdb87e71175).

- [`net\dns\ares_gethostbyname`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8b4dcaf574db13d7)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L887)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8b4dcaf574db13d7).

- [`net\dns\ares_gethostbyname_file`](../../docs/core_catalog/bindings/net.lm2#L5125)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_gethostbyname_file(channel := input_channel; name := input_name; family := input_family; host := input_host)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L891)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_029ba1da4ebb3bdf).

- [`net\dns\ares_getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L5248)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_getnameinfo(channel := input_channel; sa := input_sa; salen := input_salen; flags := input_flags; callback := input_callback; arg := input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L899)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e9c711fad2fb8f29).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`dnsrec` — DNS record; `idx` выбирает вопрос в его массиве, `qtype` задаёт новый тип этого вопроса.

- [`net\dns\ares_dns_record_query_set_type`](../../docs/core_catalog/bindings/net.lm2#L5416)

  Replace the question type with a different type. This may be used when needing to query more than one address class (e.g. A and AAAA)

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_query_set_type(dnsrec := input_dnsrec; idx := input_idx; qtype := input_qtype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L669) · [ares_dns_record.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L677)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e1adc67dd016803f).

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

- [`net\dns\ares_dns_addr_to_ptr`](../../docs/core_catalog/bindings/net.lm2#L4489)

  Convert an ip address into the PTR format for in-addr.arpa or in6.arpa

  **Результат:** String representing PTR, use ares_free_string() to free

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_addr_to_ptr(addr := input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L500) · [ares_dns_record.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L505)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_95809b6660a7f8f9).

- [`net\dns\ares_dns_class_fromstr`](../../docs/core_catalog/bindings/net.lm2#L5321)

  Convert DNS class name as string to ares_dns_class_t

  **Результат:** ARES_TRUE on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_class_fromstr(qclass := input_qclass; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L461) · [ares_dns_record.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L467)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_61f2a9a5a248f604).

- [`net\dns\ares_dns_class_tostr`](../../docs/core_catalog/bindings/net.lm2#L4255)

  String representation of DNS Class

  **Результат:** string

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_class_tostr(qclass := input_qclass)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L433) · [ares_dns_record.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_879a54335204b2d6).

- [`net\dns\ares_dns_opcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L4267)

  String representation of DNS OpCode

  **Результат:** string

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_opcode_tostr(opcode := input_opcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L440) · [ares_dns_record.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_98de33338fcca3e0).

- [`net\dns\ares_dns_parse`](../../docs/core_catalog/bindings/net.lm2#L4928)

  Parse a complete DNS message.

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_parse(buf := input_buf; buf_len := input_buf_len; flags := input_flags; dnsrec := input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1079) · [ares_dns_record.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1088)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9b15b418c478e2b5).

- [`net\dns\ares_dns_pton`](../../docs/core_catalog/bindings/net.lm2#L4873)

  Convert any valid ip address (ipv4 or ipv6) into struct ares_addr and return the starting pointer of the network byte order address and the length of the address (4 or 16).

  **Результат:** Pointer to start of binary address or NULL on error.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_pton(ipaddr := input_ipaddr; addr := input_addr; out_len := input_out_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L487) · [ares_dns_record.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L497)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_96d1bd314071e312).

- [`net\dns\ares_dns_rcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L4279)

  Convert DNS response code as string to from ares_dns_rcode_t

  **Результат:** ARES_TRUE on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rcode_tostr(rcode := input_rcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L480) · [ares_dns_record.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1ad890c4da890955).

- [`net\dns\ares_dns_rec_type_fromstr`](../../docs/core_catalog/bindings/net.lm2#L5335)

  Convert DNS record type as string to ares_dns_rec_type_t

  **Результат:** ARES_TRUE on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rec_type_fromstr(qtype := input_qtype; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L470) · [ares_dns_record.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b3d075c874774e31).

- [`net\dns\ares_dns_rec_type_tostr`](../../docs/core_catalog/bindings/net.lm2#L4291)

  String representation of DNS Record Type

  **Результат:** string

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rec_type_tostr(type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L426) · [ares_dns_record.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_49cb5484744d2db5).

- [`net\dns\ares_dns_record_duplicate`](../../docs/core_catalog/bindings/net.lm2#L4421)

  Duplicate a complete DNS message. This does not copy internal members (such as the ttl decrement capability).

  **Результат:** duplicated DNS record object, or NULL on out of memory.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_duplicate(dnsrec := input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1104) · [ares_dns_record.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1111)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e2c34a778b222905).

- [`net\dns\ares_dns_record_rr_add`](../../docs/core_catalog/bindings/net.lm2#L5690)

  Add a Resource Record to the DNS Record.

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_rr_add(rr_out := input_rr_out; dnsrec := input_dnsrec; sect := input_sect; name := input_name; type := input_type; rclass := input_rclass; ttl := input_ttl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L712) · [ares_dns_record.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L725)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_78cd562107992c9e).

- [`net\dns\ares_dns_record_rr_cnt`](../../docs/core_catalog/bindings/net.lm2#L4658)

  Get the count of Resource Records in the provided section

  **Результат:** count of resource records.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_rr_cnt(dnsrec := input_dnsrec; sect := input_sect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L702) · [ares_dns_record.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L708)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_93fa1976bf4969f0).

- [`net\dns\ares_dns_record_rr_del`](../../docs/core_catalog/bindings/net.lm2#L5351)

  Remove the resource record based on the section and index

  **Результат:** ARES_SUCCESS on success, otherwise an error code.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_rr_del(dnsrec := input_dnsrec; sect := input_sect; idx := input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L753) · [ares_dns_record.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L760)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_358a6f7ab279bd96).

- [`net\dns\ares_dns_rr_add_abin`](../../docs/core_catalog/bindings/net.lm2#L5517)

  Add binary array value (ABINP) data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_ABINP. The value will Be added as the last element in the array.

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_add_abin(dns_rr := input_dns_rr; key := input_key; val := input_val; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L879) · [ares_dns_record.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L889)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6da5cbfe3dd8e37a).

- [`net\dns\ares_dns_rr_del_abin`](../../docs/core_catalog/bindings/net.lm2#L5599)

  Delete binary array value (ABINP) data for specified resource record and key by specified index. Can only be used on keys with datatype ARES_DATATYPE_ABINP. The value at the index will be deleted.

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_del_abin(dns_rr := input_dns_rr; key := input_key; idx := input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L894) · [ares_dns_record.h:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L903)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a4e765215250b1c0).

- [`net\dns\ares_dns_rr_del_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L5482)

  Delete the option for the RR by id

  **Результат:** ARES_SUCCESS if removed, ARES_ENOTFOUND if not found

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_del_opt_byid(dns_rr := input_dns_rr; key := input_key; opt := input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L922) · [ares_dns_record.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L929)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_777c43a0f5fc5d04).

- [`net\dns\ares_dns_rr_key_datatype`](../../docs/core_catalog/bindings/net.lm2#L4303)

  Retrieve the datatype associated with a Resource Record key.

  **Результат:** datatype

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_key_datatype(key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L540) · [ares_dns_record.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_f99422192939846c).

- [`net\dns\ares_dns_rr_key_to_rec_type`](../../docs/core_catalog/bindings/net.lm2#L4314)

  Retrieve the DNS Resource Record type associated with a Resource Record key.

  **Результат:** DNS Resource Record Type

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_key_to_rec_type(key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L548) · [ares_dns_record.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e0cb70d9a0b6cc87).

- [`net\dns\ares_dns_rr_key_tostr`](../../docs/core_catalog/bindings/net.lm2#L4325)

  String representation of DNS Resource Record Parameter

  **Результат:** string

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_key_tostr(key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L447) · [ares_dns_record.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c128aed7d890fa57).

- [`net\dns\ares_dns_section_tostr`](../../docs/core_catalog/bindings/net.lm2#L4337)

  String representation of DNS Resource Record section

  **Результат:** string

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_section_tostr(section := input_section)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L454) · [ares_dns_record.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L459)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a83a786e726ddfe5).

- [`net\dns\ares_dns_write`](../../docs/core_catalog/bindings/net.lm2#L4623)

  Write a complete DNS message

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_write(dnsrec := input_dnsrec; buf := input_buf; buf_len := input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1092) · [ares_dns_record.h:1100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1100)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9ee4bebf729fdf66).

- [`net\dns\ares_parse_a_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_444979bf6982a56c)

  * Parse the buffer, starting at *abuf and of length alen bytes, previously * obtained from an ares_search call. Put the results in *host, if nonnull. * Also, if addrttls is nonnull, put up to *naddrttls IPv4 addresses along with * their TTLs in that array, and set *naddrttls to the number of addresses * so written.

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1098) · [ares.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1106)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_444979bf6982a56c).

- [`net\dns\ares_parse_aaaa_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_ff85b05e2a514ba7)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1110)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_ff85b05e2a514ba7).

- [`net\dns\ares_parse_caa_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4e93763143f1ac53)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:1114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1114)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4e93763143f1ac53).

- [`net\dns\ares_parse_mx_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d2e1fe3150272c1)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:1127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1127)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d2e1fe3150272c1).

- [`net\dns\ares_parse_naptr_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_865b1ce5110a50f5)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1136)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_865b1ce5110a50f5).

- [`net\dns\ares_parse_ns_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d8c54d3ac76afb16)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1121)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d8c54d3ac76afb16).

- [`net\dns\ares_parse_ptr_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b7ade3b482baad48)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1117)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b7ade3b482baad48).

- [`net\dns\ares_parse_soa_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fc4340bd09fcf4f5)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1139)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fc4340bd09fcf4f5).

- [`net\dns\ares_parse_srv_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_944c47b59f462df1)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:1124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1124)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_944c47b59f462df1).

- [`net\dns\ares_parse_txt_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_905a01a7abffc3f0)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:1130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1130)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_905a01a7abffc3f0).

- [`net\dns\ares_parse_txt_reply_ext`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5731d24b8dfd6562)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1133)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5731d24b8dfd6562).

- [`net\dns\ares_parse_uri_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c9145241c3e6e291)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1142)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c9145241c3e6e291).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `dnsrec`, `dns_rr`, `rr`, `sect`, `idx`, `key`, `opt`, `type` | Dnsrec хранит сообщение, dns_rr/rr — отдельную запись. Sect/idx выбирает запись, key — поле; opt либо idx выбирает опцию поля. Type задаёт тип записи для запроса списка ключей. |
| `len`, `val`, `val_len`, `cnt` | Len/val_len получает размер двоичного значения в байтах; val возвращает указатель на данные опции. Cnt получает число ключей, возвращённых get_keys. Данные getter принадлежат записи. |

- [`net\dns\ares_dns_opt_get_datatype`](../../docs/core_catalog/bindings/net.lm2#L4564)

  The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the best match for a datatype for interpreting the option record.

  **Результат:** Datatype

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_opt_get_datatype(key := input_key; opt := input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L508) · [ares_dns_record.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L517)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5e31b73e9347383e).

- [`net\dns\ares_dns_opt_get_name`](../../docs/core_catalog/bindings/net.lm2#L4578)

  The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the name if the option is known.

  **Результат:** name, or NULL if not known.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_opt_get_name(key := input_key; opt := input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L519) · [ares_dns_record.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_540c65abe4f2515c).

- [`net\dns\ares_dns_record_get_flags`](../../docs/core_catalog/bindings/net.lm2#L4403)

  Get the DNS Record Flags

  **Результат:** One or more \ares_dns_flags_t

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_get_flags(dnsrec := input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L616) · [ares_dns_record.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L622)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d64466ec580d39c).

- [`net\dns\ares_dns_record_get_id`](../../docs/core_catalog/bindings/net.lm2#L4410)

  Get the DNS Query ID

  **Результат:** DNS query id

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_get_id(dnsrec := input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L599) · [ares_dns_record.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L605)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fbe2e96ca80ea351).

- [`net\dns\ares_dns_record_get_opcode`](../../docs/core_catalog/bindings/net.lm2#L4381)

  Get the DNS Record OpCode

  **Результат:** opcode

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_get_opcode(dnsrec := input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L624) · [ares_dns_record.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L630)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_25afe6be428f43fe).

- [`net\dns\ares_dns_record_get_rcode`](../../docs/core_catalog/bindings/net.lm2#L4392)

  Get the DNS Record RCode

  **Результат:** rcode

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_get_rcode(dnsrec := input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L632) · [ares_dns_record.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L638)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_11b9d00c9dbfb9d6).

- [`net\dns\ares_dns_record_rr_get`](../../docs/core_catalog/bindings/net.lm2#L5366)

  Fetch a writable resource record based on the section and index.

  **Результат:** NULL on misuse, otherwise a writable pointer to the resource record

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_rr_get(dnsrec := input_dnsrec; sect := input_sect; idx := input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L730) · [ares_dns_record.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L737)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_7945c9ae1a81faf1).

- [`net\dns\ares_dns_record_rr_get_const`](../../docs/core_catalog/bindings/net.lm2#L4674)

  Fetch a non-writeable resource record based on the section and index.

  **Результат:** NULL on misuse, otherwise a const pointer to the resource record

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_rr_get_const(dnsrec := input_dnsrec; sect := input_sect; idx := input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L741) · [ares_dns_record.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L749)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c2cd2732de18ff7f).

- [`net\dns\ares_dns_rr_get_abin`](../../docs/core_catalog/bindings/net.lm2#L4856)

  Retrieve a pointer to the binary array data from the specified index. Can only be used on keys with datatype ARES_DATATYPE_ABINP. If ABINP, the data is guaranteed to have a NULL terminator which is NOT included in the length. If want all array membersconcatenated, may use ares_dns_rr_get_bin() instead.

  **Результат:** pointer binary data or NULL on error

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_abin(dns_rr := input_dns_rr; key := input_key; idx := input_idx; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1017) · [ares_dns_record.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1030)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8fbd989b9fbc671a).

- [`net\dns\ares_dns_rr_get_abin_cnt`](../../docs/core_catalog/bindings/net.lm2#L4794)

  Retrieve the count of the array of stored binary values. Can only be used on keys with datatype ARES_DATATYPE_ABINP.

  **Результат:** count of values

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_abin_cnt(dns_rr := input_dns_rr; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1007) · [ares_dns_record.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1014)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8a052f9607f2f9ec).

- [`net\dns\ares_dns_rr_get_addr`](../../docs/core_catalog/bindings/net.lm2#L4754)

  Retrieve a pointer to the ipv4 address. Can only be used on keys with datatype ARES_DATATYPE_INADDR.

  **Результат:** pointer to ipv4 address or NULL on error

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_addr(dns_rr := input_dns_rr; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L933) · [ares_dns_record.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L941)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2204be01d024ac10).

- [`net\dns\ares_dns_rr_get_addr6`](../../docs/core_catalog/bindings/net.lm2#L4741)

  Retrieve a pointer to the ipv6 address. Can only be used on keys with datatype ARES_DATATYPE_INADDR6.

  **Результат:** pointer to ipv6 address or NULL on error

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_addr6(dns_rr := input_dns_rr; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L943) · [ares_dns_record.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L951)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d0a7c50d45265781).

- [`net\dns\ares_dns_rr_get_bin`](../../docs/core_catalog/bindings/net.lm2#L4713)

  Retrieve a pointer to the binary data. Can only be used on keys with datatype ARES_DATATYPE_BIN, ARES_DATATYPE_BINP, or ARES_DATATYPE_ABINP. If BINP or ABINP, the data is guaranteed to have a NULL terminator which is NOT included in the length.

  **Результат:** pointer binary data or NULL on error

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_bin(dns_rr := input_dns_rr; key := input_key; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L993) · [ares_dns_record.h:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1004)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c8514c8a7bc40dc7).

- [`net\dns\ares_dns_rr_get_class`](../../docs/core_catalog/bindings/net.lm2#L4444)

  Retrieve the resource record class

  **Результат:** class

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_class(rr := input_rr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L779) · [ares_dns_record.h:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L784)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1a51fa52f61f403b).

- [`net\dns\ares_dns_rr_get_keys`](../../docs/core_catalog/bindings/net.lm2#L4549)

  Retrieve a list of Resource Record keys that can be set or retrieved for the Resource record type.

  **Результат:** array of keys associated with Resource Record

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_keys(type := input_type; cnt := input_cnt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L530) · [ares_dns_record.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_85f538d133a7931c).

- [`net\dns\ares_dns_rr_get_name`](../../docs/core_catalog/bindings/net.lm2#L4466)

  Retrieve the resource record Name/Hostname

  **Результат:** Name

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_name(rr := input_rr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L765) · [ares_dns_record.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L770)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4868370ad7e232c1).

- [`net\dns\ares_dns_rr_get_opt`](../../docs/core_catalog/bindings/net.lm2#L4836)

  Retrieve the option for the RR by index.

  **Результат:** option key/id on success, 65535 on misuse.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_opt(dns_rr := input_dns_rr; key := input_key; idx := input_idx; val := input_val; val_len := input_val_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:1043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1043) · [ares_dns_record.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1057)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_f9aed0058419a873).

- [`net\dns\ares_dns_rr_get_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L4695)

  Retrieve the option for the RR by the option key/id.

  **Результат:** ARES_TRUE on success, ARES_FALSE on misuse.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_opt_byid(dns_rr := input_dns_rr; key := input_key; opt := input_opt; val := input_val; val_len := input_val_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1060) · [ares_dns_record.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1073)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_68caaf0ae8f9f305).

- [`net\dns\ares_dns_rr_get_opt_cnt`](../../docs/core_catalog/bindings/net.lm2#L4802)

  Retrieve the number of options stored for the RR.

  **Результат:** count, or 0 if none.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_opt_cnt(dns_rr := input_dns_rr; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1034) · [ares_dns_record.h:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1040)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_70f991f790b56231).

- [`net\dns\ares_dns_rr_get_str`](../../docs/core_catalog/bindings/net.lm2#L4728)

  Retrieve a pointer to the string. Can only be used on keys with datatype ARES_DATATYPE_STR and ARES_DATATYPE_NAME.

  **Результат:** pointer string or NULL on error

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_str(dns_rr := input_dns_rr; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L953) · [ares_dns_record.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L960)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a4adb4b74aeb9a31).

- [`net\dns\ares_dns_rr_get_ttl`](../../docs/core_catalog/bindings/net.lm2#L4477)

  Retrieve the resource record TTL

  **Результат:** TTL

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_ttl(rr := input_rr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L786) · [ares_dns_record.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L791)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4226932c0c050588).

- [`net\dns\ares_dns_rr_get_type`](../../docs/core_catalog/bindings/net.lm2#L4455)

  Retrieve the resource record type

  **Результат:** type

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_type(rr := input_rr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L772) · [ares_dns_record.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L777)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_f70f85b99395bb80).

- [`net\dns\ares_dns_rr_get_u16`](../../docs/core_catalog/bindings/net.lm2#L4780)

  Retrieve an 16bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U16.

  **Результат:** 16bit unsigned integer

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_u16(dns_rr := input_dns_rr; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L973) · [ares_dns_record.h:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L980)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_68cb4a1d8764fbf1).

- [`net\dns\ares_dns_rr_get_u32`](../../docs/core_catalog/bindings/net.lm2#L4815)

  Retrieve an 32bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U32.

  **Результат:** 32bit unsigned integer

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_u32(dns_rr := input_dns_rr; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L983) · [ares_dns_record.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L990)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_93ce5fc85bf98ea8).

- [`net\dns\ares_dns_rr_get_u8`](../../docs/core_catalog/bindings/net.lm2#L4767)

  Retrieve an 8bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U8.

  **Результат:** 8bit unsigned integer

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_get_u8(dns_rr := input_dns_rr; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L963) · [ares_dns_record.h:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L970)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4fdc58ba6fd48bd9).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`dnsrec`, `id`, `flags`, `opcode`, `rcode` — Dnsrec получает новое DNS-сообщение. Id, flags, opcode и rcode задают его заголовок: идентификатор, флаги, вид операции и код ответа.

- [`net\dns\ares_dns_record_create`](../../docs/core_catalog/bindings/net.lm2#L5665)

  Create a new DNS record object

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_create(dnsrec := input_dnsrec; id := input_id; flags := input_flags; opcode := input_opcode; rcode := input_rcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L575) · [ares_dns_record.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d7c7020a8feffb51).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`dnsrec` — DNS record, который destroy освобождает вместе с принадлежащими ему данными.

- [`net\dns\ares_dns_record_destroy`](../../docs/core_catalog/bindings/net.lm2#L5791)

  Destroy a DNS record object

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_destroy(dnsrec := input_dnsrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L593) · [ares_dns_record.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L597)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a08efdb6d63d01c).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `dnsrec`, `id`, `dns_rr`, `key`, `opt` | Set_id меняет идентификатор сообщения dnsrec. Остальные setters выбирают поле key записи dns_rr; set_opt дополнительно выбирает ID опции opt. |
| `addr`, `val`, `len`, `val_len` | Addr/val — новое значение поля: адрес, строка, число либо двоичные данные. Len/val_len задаёт длину двоичных данных в байтах. |

- [`net\dns\ares_dns_record_set_id`](../../docs/core_catalog/bindings/net.lm2#L5399)

  Overwrite the DNS query id

  **Результат:** ARES_TRUE on success, ARES_FALSE on usage error

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_record_set_id(dnsrec := input_dnsrec; id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L607) · [ares_dns_record.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L613)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_94a9d522015c7d62).

- [`net\dns\ares_dns_rr_set_addr`](../../docs/core_catalog/bindings/net.lm2#L5466)

  Set ipv4 address data type for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_INADDR

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_set_addr(dns_rr := input_dns_rr; key := input_key; addr := input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L793) · [ares_dns_record.h:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L801)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_ea14c86843b97f38).

- [`net\dns\ares_dns_rr_set_addr6`](../../docs/core_catalog/bindings/net.lm2#L5565)

  Set ipv6 address data type for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_INADDR6

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_set_addr6(dns_rr := input_dns_rr; key := input_key; addr := input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L805) · [ares_dns_record.h:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L814)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e8a43ab044c688a9).

- [`net\dns\ares_dns_rr_set_bin`](../../docs/core_catalog/bindings/net.lm2#L5528)

  Set binary (BIN or BINP) data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_BIN or ARES_DATATYPE_BINP.

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_set_bin(dns_rr := input_dns_rr; key := input_key; val := input_val; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L865) · [ares_dns_record.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L874)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6ff1a0624ffafe35).

- [`net\dns\ares_dns_rr_set_opt`](../../docs/core_catalog/bindings/net.lm2#L5548)

  Set the option for the RR

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_set_opt(dns_rr := input_dns_rr; key := input_key; opt := input_opt; val := input_val; val_len := input_val_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L907) · [ares_dns_record.h:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L916)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2f32d2f215d6b02f).

- [`net\dns\ares_dns_rr_set_str`](../../docs/core_catalog/bindings/net.lm2#L5582)

  Set string data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_STR or ARES_DATATYPE_NAME.

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_set_str(dns_rr := input_dns_rr; key := input_key; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L817) · [ares_dns_record.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L825)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8c8b5e2d0478c77e).

- [`net\dns\ares_dns_rr_set_u16`](../../docs/core_catalog/bindings/net.lm2#L5498)

  Set 16bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U16

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_set_u16(dns_rr := input_dns_rr; key := input_key; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L841) · [ares_dns_record.h:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L849)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_f1f3015036ab5d79).

- [`net\dns\ares_dns_rr_set_u32`](../../docs/core_catalog/bindings/net.lm2#L5616)

  Set 32bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U32

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_set_u32(dns_rr := input_dns_rr; key := input_key; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L853) · [ares_dns_record.h:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L861)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1d710394ee00f7a6).

- [`net\dns\ares_dns_rr_set_u8`](../../docs/core_catalog/bindings/net.lm2#L5449)

  Set 8bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U8

  **Результат:** ARES_SUCCESS on success

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dns_rr_set_u8(dns_rr := input_dns_rr; key := input_key; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_dns_record.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L829) · [ares_dns_record.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L837)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_394d3770ab292d20).

<a id="purpose-addresses"></a>
## Адреса и имена

Преобразования отделяют строковое имя, числовой адрес и их структурное представление.

| Аргументы | Назначение и применение |
| --- | --- |
| `encoded`, `abuf`, `alen`, `s`, `enclen` | Encoded указывает имя/строку внутри DNS-пакета abuf длиной alen байтов. Expand возвращает выделенную строку через s; enclen получает число занятых байтов исходного кодирования. |
| `af`, `src`, `dst`, `size` | Ntop читает двоичный src и пишет текст в dst ёмкостью size байтов. Pton читает текст src и пишет двоичный dst; af выбирает IPv4/IPv6. |
| `host`, `ai` | Объект hostent или addrinfo, освобождаемый соответствующей функцией. |

- [`net\dns\ares_expand_name`](../../docs/core_catalog/bindings/net.lm2#L4909)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_expand_name(encoded := input_encoded; abuf := input_abuf; alen := input_alen; s := input_s; enclen := input_enclen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L973)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_cdc4f4f22f9795a8).

- [`net\dns\ares_expand_string`](../../docs/core_catalog/bindings/net.lm2#L4891)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_expand_string(encoded := input_encoded; abuf := input_abuf; alen := input_alen; s := input_s; enclen := input_enclen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L977)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c486dcf8191f6586).

- [`net\dns\ares_free_hostent`](../../docs/core_catalog/bindings/net.lm2#L4516)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_free_hostent(host := input_host)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1147)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_68fdf2dc52c98222).

- [`net\dns\ares_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L4498)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_freeaddrinfo(ai := input_ai)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L556)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5f018e78b7c0d450).

- [`net\dns\ares_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L4965)

  char * inet_ntop(af, src, dst, size) convert a network format address to presentation format.

  **Результат:** pointer to presentation format address (`dst'), or NULL (see errno).
  author:
  Paul Vixie, 1996.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_inet_ntop(af := input_af; src := input_src; dst := input_dst; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [inet_ntop.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/inet_ntop.c#L56) · [ares.h:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1199)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2a1d5121729b5dcd).

- [`net\dns\ares_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L4947)

  int inet_pton(af, src, dst) convert an address (not a network) from presentation to network format, like POSIX inet_pton(). A "/bits" prefix length denotes a prefix, not an address (RFC 4291 Section 2.3 vs. the address text forms of Section 2.2), and is rejected; dst is always fully written on success (4 bytes for AF_INET, 16 bytes for AF_INET6). For a network with a prefix length, use ares_inet_net_pton().

  **Результат:** 1 on success, 0 if src is not a valid address for af (as POSIX
  inet_pton() does for any unparsable input), or -1 with errno set to
  EAFNOSUPPORT if af is not supported.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_inet_pton(af := input_af; src := input_src; dst := input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [inet_net_pton.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/inet_net_pton.c#L429) · [ares.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1202)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fff5ee4c01044ed1).

<a id="example-capi_fff5ee4c01044ed1"></a>
### Шаблон вызова: `net\dns\ares_inet_pton`

Преобразование 127.0.0.1 в четыре IPv4-байта сетевого порядка [127,0,0,1].

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        int: af
        c.lmx_network_extra_cares_readonly_char_0fe7ee42a3: src
        @: dst
        return: int
        run:
            return: net\dns\ares_inet_pton(af := af; src := src; dst := dst)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `af` | The admitted target-platform value of AF_INET, obtained from its header/profile rather than assumed to be a portable numeric literal. |
| `src` | NUL-terminated ASCII string "127.0.0.1". |
| `dst` | Writable buffer at least sizeof(struct in_addr), with alignment appropriate for the admitted IPv4 address representation. |

Условия этого примера:

- No DNS channel, socket operation or network connection is needed for this conversion.

Проверка ожидает нативный результат: `1`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Observe the first network-order output byte. | `127` |
| Observe the second network-order output byte. | `0` |
| Observe the third network-order output byte. | `0` |
| Observe the fourth network-order output byte. | `1` |

[Пример LMX](../../docs/core_catalog/bindings/network_extra_cares.help.lm2#L62) · [Проверка LMX](../../docs/core_catalog/bindings/network_extra_cares.help.lm2#L101)

Статус исполнения проверок: `NOT_RUN`.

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

- [`net\dns\ares_cancel`](../../docs/core_catalog/bindings/net.lm2#L5771)

  ares_cancel() cancels all ongoing requests/resolves that might be going on on the given channel. It does NOT kill the channel, use ares_destroy() for that.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_cancel(channel := input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_cancel.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_cancel.c#L29) · [ares.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_83856ee6421bfdc5).

- [`net\dns\ares_dup`](../../docs/core_catalog/bindings/net.lm2#L5629)

  ares_dup() duplicates a channel handle with all its options and returns a new channel handle

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_dup(dest := input_dest; src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_init.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L471) · [ares.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L507)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_15b5ce8c9d6d8513).

- [`net\dns\ares_fds`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a0a0c8239d43796e)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L906)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a0a0c8239d43796e).

- [`net\dns\ares_process`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_86dbe5150ff40109)

  Something interesting happened on the wire, or there was a timeout. See what's up and respond accordingly.

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares_process.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_process.c#L406) · [ares.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L918)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_86dbe5150ff40109).

- [`net\dns\ares_process_fd`](../../docs/core_catalog/bindings/net.lm2#L5046)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_process_fd(channel := input_channel; read_fd := input_read_fd; write_fd := input_write_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L961)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a37d80311d6830f).

- [`net\dns\ares_process_fds`](../../docs/core_catalog/bindings/net.lm2#L5109)

  Process events on multiple file descriptors based on the event mask associated with each file descriptor. Recommended over calling ares_process_fd() multiple times since it would trigger additional logic such as timeout processing on each call.

  **Результат:** ARES_ENOMEM on out of memory, ARES_EFORMERR on misuse,
  otherwise ARES_SUCCESS

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_process_fds(channel := input_channel; events := input_events; nevents := input_nevents; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L943) · [ares.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L957)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b34497ee63110d14).

- [`net\dns\ares_process_pending_write`](../../docs/core_catalog/bindings/net.lm2#L5781)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_process_pending_write(channel := input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_43e22a64386cf964).

- [`net\dns\ares_queue_active_queries`](../../docs/core_catalog/bindings/net.lm2#L4369)

  Retrieve the total number of active queries pending answers from servers. Some c-ares requests may spawn multiple queries, such as ares_getaddrinfo() when using AF_UNSPEC, which will be reflected in this number.

  **Результат:** Number of active queries to servers

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_queue_active_queries(channel := input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:1224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1224) · [ares.h:1231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1231)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_699c3c3096d1aba2).

- [`net\dns\ares_queue_wait_empty`](../../docs/core_catalog/bindings/net.lm2#L5294)

  Block until notified that there are no longer any queries in queue, or the specified timeout has expired.

  **Результат:** ARES_ENOTIMP if not built with threading support, ARES_ETIMEOUT
  if requested timeout expires, ARES_SUCCESS when queue is empty.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_queue_wait_empty(channel := input_channel; timeout_ms := input_timeout_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_threads.c:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/util/ares_threads.c#L550) · [ares.h:1211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1211)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_71af72266a23225e).

- [`net\dns\ares_save_options`](../../docs/core_catalog/bindings/net.lm2#L4592)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_save_options(channel := input_channel; options := input_options; optmask := input_optmask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_7ebe9fafc20a6270).

- [`net\dns\ares_strerror`](../../docs/core_catalog/bindings/net.lm2#L4526)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_strerror(code := input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1151)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_62a605ecb60b1bde).

- [`net\dns\ares_threadsafety`](../../docs/core_catalog/bindings/net.lm2#L5701)

  Whether or not the c-ares library was built with threadsafety

  **Результат:** ARES_TRUE if built with threadsafety, ARES_FALSE if not

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_threadsafety()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [ares.h:1204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1204) · [ares.h:1208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1208)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a168d376a044b0de).

- [`net\dns\ares_timeout`](../../docs/core_catalog/bindings/net.lm2#L4606)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_timeout(channel := input_channel; maxtv := input_maxtv; tv := input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L914)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_aba9e7c6d99a1a4c).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`channel`, `options`, `dataptr`, `str` — Destroy освобождает channel, destroy_options — сохранённые options. Free_data/free_string освобождает результат c-ares соответствующего вида через dataptr/str. Library_cleanup аргументов не принимает.

- [`net\dns\ares_destroy`](../../docs/core_catalog/bindings/net.lm2#L5776)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_destroy(channel := input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_792ff55d21c6ae27).

- [`net\dns\ares_destroy_options`](../../docs/core_catalog/bindings/net.lm2#L4507)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_destroy_options(options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L505)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_091731932eef1916).

- [`net\dns\ares_free_data`](../../docs/core_catalog/bindings/net.lm2#L5734)

  * ares_free_data() - c-ares external API function. * * This function must be used by the application to free data memory that * has been internally allocated by some c-ares function and for which a * pointer has already been returned to the calling application. The list * of c-ares functions returning pointers that must be free'ed using this * function is: * * ares_get_servers() * ares_parse_srv_reply() * ares_parse_txt_reply()

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_free_data(dataptr := input_dataptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_data.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_data.c#L32) · [ares.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1149)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b1064b31d55f5f3a).

- [`net\dns\ares_free_string`](../../docs/core_catalog/bindings/net.lm2#L5742)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_free_string(str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1145)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c49114d93684ea26).

- [`net\dns\ares_library_cleanup`](../../docs/core_catalog/bindings/net.lm2#L5721)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_library_cleanup()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [ares.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d80d92fb038d9e2e).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `channel`, `servers` | Channel — resolver, чьи DNS-серверы запрашиваются. Servers получает выделенный список адресов; get_servers_csv возвращает строку результатом. |
| `socks`, `numsocks`, `version` | Getsock заполняет массив socks ёмкостью numsocks элементов и возвращает маску готовности для ожидания. Version получает числовой номер версии; результат version — её строка. |

- [`net\dns\ares_get_servers`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a76d772a579a006)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:1191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1191)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a76d772a579a006).

- [`net\dns\ares_get_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L4357)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_get_servers_csv(channel := input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:1189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1189)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d9e2d1f368565667).

- [`net\dns\ares_get_servers_ports`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_de6cfc047109d74b)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1196)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_de6cfc047109d74b).

- [`net\dns\ares_getsock`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_288ca4cd988aecea)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L911)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_288ca4cd988aecea).

- [`net\dns\ares_version`](../../docs/core_catalog/bindings/net.lm2#L5801)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_version(version := input_version)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L493)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c3ac82fe01cec1dd).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `channelptr`, `options`, `optmask`, `channel`, `flags` | Init возвращает новый resolver через channelptr; options задаёт настройки, выбранные optmask. Reinit обновляет channel. Flags выбирает глобальную инициализацию библиотеки. |
| `connectivity_manager`, `jvm`, `amalloc`, `afree`, `arealloc` | Connectivity_manager и jvm подключают системное разрешение имён Android. Amalloc/afree/arealloc заменяют функции управления памятью. |

- [`net\dns\ares_init`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_59e2ba490163eff2)

  From the Bionic sources

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares_init.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L51) · [ares.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L495)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_59e2ba490163eff2).

- [`net\dns\ares_init_options`](../../docs/core_catalog/bindings/net.lm2#L5643)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_init_options(channelptr := input_channelptr; options := input_options; optmask := input_optmask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_991c18a082ed5e40).

- [`net\dns\ares_library_android_initialized`](../../docs/core_catalog/bindings/net.lm2#L5709)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_library_android_initialized()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [ares.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L483)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e8addecd50cc7713).

- [`net\dns\ares_library_init`](../../docs/core_catalog/bindings/net.lm2#L4535)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_library_init(flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a55036aae11e3df).

- [`net\dns\ares_library_init_android`](../../docs/core_catalog/bindings/net.lm2#L4347)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_library_init_android(connectivity_manager := input_connectivity_manager)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6baf33201308c6cb).

- [`net\dns\ares_library_init_jvm`](../../docs/core_catalog/bindings/net.lm2#L5751)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_library_init_jvm(jvm := input_jvm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_698a5eec775b2fb5).

- [`net\dns\ares_library_init_mem`](../../docs/core_catalog/bindings/net.lm2#L4981)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_library_init_mem(flags := input_flags; amalloc := input_amalloc; afree := input_afree; arealloc := input_arealloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fc92568cc42f1100).

- [`net\dns\ares_library_initialized`](../../docs/core_catalog/bindings/net.lm2#L5714)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_library_initialized()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [ares.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_cd8b686efdaccac9).

- [`net\dns\ares_reinit`](../../docs/core_catalog/bindings/net.lm2#L5761)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_reinit(channel := input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L509)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_741974da32c24070).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `channel`, `local_dev_name`, `local_ip`, `local_ip6` | Channel — настраиваемый resolver. Local_dev_name выбирает сетевой интерфейс; local_ip/local_ip6 задаёт локальный IPv4/IPv6-адрес для его сокетов. |
| `servers`, `sortstr` | Servers задаёт DNS-серверы списком адресов либо CSV-строкой. Sortstr описывает порядок сортировки полученных адресов по сетям. |
| `callback`, `user_data`, `funcs` | Callback с user_data обрабатывает создание/настройку сокетов, изменение состояния сервера либо ожидание записи — по выбранному setter. Funcs задаёт набор функций сокетов с тем же user_data. |

- [`net\dns\ares_set_local_dev`](../../docs/core_catalog/bindings/net.lm2#L5181)

  local_dev_name should be null terminated.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_set_local_dev(channel := input_channel; local_dev_name := input_local_dev_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_init.c:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L595) · [ares.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_14f8ddbc0fe0c1be).

- [`net\dns\ares_set_local_ip4`](../../docs/core_catalog/bindings/net.lm2#L5307)

  These next 3 configure local binding for the out-going socket connection. Use these to specify source IP and/or network device on multi-homed systems.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_set_local_ip4(channel := input_channel; local_ip := input_local_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L515) · [ares.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L519)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c5996966a624fd1e).

- [`net\dns\ares_set_local_ip6`](../../docs/core_catalog/bindings/net.lm2#L5260)

  local_ip6 should be 16 bytes in length

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_set_local_ip6(channel := input_channel; local_ip6 := input_local_ip6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_init.c:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L584) · [ares.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L522)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5a81d39361521666).

- [`net\dns\ares_set_pending_write_cb`](../../docs/core_catalog/bindings/net.lm2#L4994)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_set_pending_write_cb(channel := input_channel; callback := input_callback; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L542)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_95ed920f8fd47384).

- [`net\dns\ares_set_server_state_callback`](../../docs/core_catalog/bindings/net.lm2#L5007)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_set_server_state_callback(channel := input_channel; callback := input_callback; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b75362b8fd7ff0dd).

- [`net\dns\ares_set_servers`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b1ad1ac624ed6bd5)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:1176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1176)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b1ad1ac624ed6bd5).

- [`net\dns\ares_set_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L5193)

  Incoming string format: host[:port][,host[:port]]...

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_set_servers_csv(channel := input_channel; servers := input_servers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares_update_servers.c:1347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_update_servers.c#L1347) · [ares.h:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1184)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_715108815d0e7412).

- [`net\dns\ares_set_servers_ports`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9e7d233b6a4276af)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1181)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9e7d233b6a4276af).

- [`net\dns\ares_set_servers_ports_csv`](../../docs/core_catalog/bindings/net.lm2#L5199)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_set_servers_ports_csv(channel := input_channel; servers := input_servers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1187)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_25b6328d8178cc30).

- [`net\dns\ares_set_socket_callback`](../../docs/core_catalog/bindings/net.lm2#L5033)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_set_socket_callback(channel := input_channel; callback := input_callback; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L530)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8fdfc5ebc0e98255).

- [`net\dns\ares_set_socket_configure_callback`](../../docs/core_catalog/bindings/net.lm2#L5020)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_set_socket_configure_callback(channel := input_channel; callback := input_callback; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_e8f5e9ed10e6718d).

- [`net\dns\ares_set_socket_functions`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6d43c933f0fe6dc6)

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [ares.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L579)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6d43c933f0fe6dc6).

- [`net\dns\ares_set_socket_functions_ex`](../../docs/core_catalog/bindings/net.lm2#L5229)

  Override the native socket functions for the OS with the provided set. An optional user data thunk may be specified which will be passed to each registered callback. Replaces ares_set_socket_functions().

  **Результат:** ARES_SUCCESS on success, or another error code such as ARES_EFORMERR
  on misuse.

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_set_socket_functions_ex(channel := input_channel; funcs := input_funcs; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L805) · [ares.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L819)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8ed3763acd42b9f5).

- [`net\dns\ares_set_sortlist`](../../docs/core_catalog/bindings/net.lm2#L5210)

  **Форма вызова:**

  ```lm2
  net\dns\cares\ares_set_sortlist(channel := input_channel; sortstr := input_sortstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ares.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L548)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d16246768afc03b).

[Все группы операторов](../operators.ru.md)
