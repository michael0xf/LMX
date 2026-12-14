# Разрешение имён DNS

Разрешение имён DNS — библиотека c-ares.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\dns`.

DNS превращает имя в адрес и возвращает другие записи домена. Создайте resolver с его настройками, отправьте запрос и обслуживайте сокеты и таймеры до callback. Ответ разбирают по типу записи, после чего освобождают полученные данные.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| c-ares | [Справка](../../docs/core_catalog/bindings/network_extra_cares.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L5398) | Асинхронные DNS-запросы и преобразования адресов. |

## Содержание

- [Запросы DNS](#purpose-queries)
- [Ответы и записи DNS](#purpose-answers)
- [Адреса и имена](#purpose-addresses)
- [Resolver, события и параметры](#purpose-resolver)

<a id="purpose-queries"></a>
## Запросы DNS

Запрос выбирает имя, класс и тип записи; callback получает исход запроса.

### Как составить запрос DNS

Укажите доменное имя в `name`, класс в `dnsclass` и тип записи в `recordType`. Например, чтобы узнать адрес IPv4, запросите запись A. Номер `id` поможет связать ответ с запросом. Если сервер должен сам опросить другие серверы, установите `rd` в 1.

Метод формирует пакет в памяти. Адрес пакета и его длину библиотека записывает через `buf` и `buflen`. Параметр `max_udp_size` сообщает серверу, какой размер ответа можно принять по UDP. Готовый пакет можно отправить отдельно.

- [`net\dns\cares\ares_create_query`](../../docs/core_catalog/bindings/typed/net.lm2#L18)

  Формирует двоичный запрос DNS для указанного имени и типа записи. Возвращает адрес буфера и его размер в байтах.

  **Форма вызова [`ares_create_query`](../../docs/core_catalog/bindings/typed/net.lm2#L18):**

  ```lm2
  net\dns\cares\ares_create_query(input_name input_dnsclass input_recordType input_id input_rd input_buf input_buflen input_max_udp_size)
  ```

  <a id="worked-capi_d3385e7b78e22336"></a>
  **Пример на LMX · `ares_create_query`**

  Подготовим запрос адреса IPv4 для имени example.com. Передадим это имя в строке C name. Число 1 обозначает класс Internet и тип записи A, а номер 42 позволит узнать ответ.

  ```lm2
  int: dnsClass := 1, recordType := 1
  queryId :ushort 42
  packet :@uchar
  int:
      length := 0
      status := net\dns\cares\ares_create_query(name dnsClass recordType queryId 1, @packet, @length, 0)
  ```

  При коде 0 получим пакет длиной 29 байтов. Последний нуль отключает дополнительные поля. После работы освободите пакет через ares_free_string.

  **Реализация C** [ares_create_query.c:66 (ares_create_query)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_create_query.c&lang=ru#line-66)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_d3385e7b78e22336).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `channel`, `dnsrec`, `name`, `qtype`, `qclass`, `dnsclass`, `type`, `id`, `rd` | Channel обслуживает запрос. Name/type/class задаёт вопрос; query_add добавляет его в dnsrec. Mkquery также принимает id и флаг рекурсии rd. |
| `buf`, `buflen`, `qbuf`, `qlen` | Mkquery возвращает выделенный пакет и его длину через buf/buflen. Send читает qlen байтов готового пакета qbuf. |
| `callback`, `arg`, `qid` | Callback получает ответ и переданный arg после завершения запроса. Qid возвращает назначенный идентификатор запроса. |

- [`net\dns\ares_dns_record_query_add`](../../docs/core_catalog/bindings/net.lm2#L6387)

  Добавьте запрос к record DNS. Обычно record содержит только запрос 1. Большинство серверов DNS отклоняют запросы, содержащие более 1 вопросов.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_record_query_add`](../../docs/core_catalog/bindings/net.lm2#L6387):**

  ```lm2
  net\dns\cares\ares_dns_record_query_add(input_dnsrec input_name input_qtype input_qclass)
  ```

  **Реализация C:** [ares_dns_record.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-252)

  Источник: [ares_dns_record.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-640) · [Адаптер LMX: net.lm2:6373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6373) · [ares_dns_record.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-649) · [Адаптер LMX: net.lm2:6373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6373)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_8f93739099bd771c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_query_cnt`](../../docs/core_catalog/bindings/net.lm2#L7138)

  Получите количество запросов в record DNS.

  **Результат:** количество запросов

  **Форма вызова [`ares_dns_record_query_cnt`](../../docs/core_catalog/bindings/net.lm2#L7138):**

  ```lm2
  net\dns\cares\ares_dns_record_query_cnt(input_dnsrec)
  ```

  <a id="worked-capi_4218afbeac84ae3a"></a>
  **Пример на LMX · `ares_dns_record_query_cnt`**

  Сверим ответ `ares_dns_record_query_cnt` с контрольным значением `expected` того же типа.

  ```lm2
  observed :size_t net\dns\cares\ares_dns_record_query_cnt(dnsrec)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [ares_dns_record.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-244)

  Источник: [ares_dns_record.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-680) · [Адаптер LMX: net.lm2:7131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7131) · [ares_dns_record.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-685) · [Адаптер LMX: net.lm2:7131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7131)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_4218afbeac84ae3a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_mkquery`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_34f55336748dadb8)

  **Форма вызова `ares_mkquery`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_create_query.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_create_query.c&lang=ru#line-74)

  Источник: [ares.h:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-969) · [Описание LMX: network_extra_cares.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-214)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_34f55336748dadb8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_query`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_53cf74c128c6a1db)

  **Форма вызова `ares_query`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_query.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_query.c&lang=ru#line-138)

  Источник: [ares.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-844) · [Описание LMX: network_extra_cares.lmx:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-233)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_53cf74c128c6a1db).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_query_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6112)

  Выполните запрос DNS с callback, содержащим проанализированную record DNS.

  **Результат:** Один из status code c-ares.

  **Форма вызова [`ares_query_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6112):**

  ```lm2
  net\dns\cares\ares_query_dnsrec(input_channel input_name input_dnsclass input_type input_callback input_arg input_qid)
  ```

  **Реализация C:** [ares_query.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_query.c&lang=ru#line-115)

  Источник: [ares.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-848) · [Адаптер LMX: net.lm2:6092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6092) · [ares.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-860) · [Адаптер LMX: net.lm2:6092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6092)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_11409c9d5a38c999).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_search`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_1e5f90fa5f6dcce2)

  Найдите имя DNS по заданному class и type. Обертка вокруг ares_search_int(), в которой сначала создается record DNS для поиска.

  **Форма вызова `ares_search`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_search.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=ru#line-431)

  Источник: [ares_search.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=ru#line-428) · [ares.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-867) · [Описание LMX: network_extra_cares.lmx:239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-239)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_1e5f90fa5f6dcce2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_search_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6235)

  Найдите полное сообщение DNS.

  **Результат:** Один из status code c-ares.  Во всех случаях, за исключением ARES_EFORMERR из-за неправильного использования, этот error code также будет отправлен в предоставленный callback.

  **Форма вызова [`ares_search_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6235):**

  ```lm2
  net\dns\cares\ares_search_dnsrec(input_channel input_dnsrec input_callback input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите record DNS. Обертка ares_search_int().

  </details>

  **Реализация C:** [ares_search.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=ru#line-478)

  Источник: [ares_search.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=ru#line-477) · [ares.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-871) · [Адаптер LMX: net.lm2:6220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6220)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_02347021975fa015).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_send`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_46361b7488313b91)

  **Форма вызова `ares_send`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_send.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=ru#line-318)

  Источник: [ares.h:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-824) · [Описание LMX: network_extra_cares.lmx:241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-241)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_46361b7488313b91).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_send_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6215)

  Отправьте запрос DNS как ares_dns_record_t с callback, содержащим проанализированную record DNS.

  **Результат:** Один из status code c-ares.

  **Форма вызова [`ares_send_dnsrec`](../../docs/core_catalog/bindings/net.lm2#L6215):**

  ```lm2
  net\dns\cares\ares_send_dnsrec(input_channel input_dnsrec input_callback input_arg input_qid)
  ```

  **Реализация C:** [ares_send.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=ru#line-293)

  Источник: [ares.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-828) · [Адаптер LMX: net.lm2:6199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6199) · [ares.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-839) · [Адаптер LMX: net.lm2:6199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6199)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_fe47db7a87993a61).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `dnsrec`, `idx`, `name`, `qtype`, `qclass` | Idx выбирает вопрос в dnsrec. Query_get возвращает его имя, type и class через выходные указатели; set_name читает новое имя. |
| `channel`, `node`, `service`, `addr`, `addrlen`, `family`, `sa`, `salen`, `flags` | Channel выполняет поиск по имени node/name, service или адресу addr/sa. Family выбирает семейство адреса; addrlen/salen — размер адреса в байтах. Flags управляет getnameinfo. |
| `hints`, `callback`, `arg`, `host` | Hints задаёт требования к результатам getaddrinfo. Callback получает асинхронный результат с arg; gethostbyname_file возвращает host непосредственно через указатель. |

- [`net\dns\ares_dns_record_query_get`](../../docs/core_catalog/bindings/net.lm2#L6714)

  Получите данные о запросе по предоставленному index.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_record_query_get`](../../docs/core_catalog/bindings/net.lm2#L6714):**

  ```lm2
  net\dns\cares\ares_dns_record_query_get(input_dnsrec input_idx input_name input_qtype input_qclass)
  ```

  **Реализация C:** [ares_dns_record.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-323)

  Источник: [ares_dns_record.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-687) · [Адаптер LMX: net.lm2:6698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6698) · [ares_dns_record.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-698) · [Адаптер LMX: net.lm2:6698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6698)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_feb5df27859f4cd1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_query_set_name`](../../docs/core_catalog/bindings/net.lm2#L6420)

  Замените название вопроса на новое. Это можно использовать при выполнении поиска с псевдонимами.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_record_query_set_name`](../../docs/core_catalog/bindings/net.lm2#L6420):**

  ```lm2
  net\dns\cares\ares_dns_record_query_set_name(input_dnsrec input_idx input_name)
  ```

  <a id="worked-capi_7b3036322d12205c"></a>
  **Пример на LMX · `ares_dns_record_query_set_name`**

  Вызовем `ares_dns_record_query_set_name` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :net\dns\cares\ares_status_t net\dns\cares\ares_dns_record_query_set_name(dnsrec idx name)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что это сделает недействительным pointer имени, возвращаемый функцией ares_dns_record_query_get().

  </details>

  **Реализация C:** [ares_dns_record.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-283)

  Источник: [ares_dns_record.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-654) · [Адаптер LMX: net.lm2:6409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6409) · [ares_dns_record.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-665) · [Адаптер LMX: net.lm2:6409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6409)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_7b3036322d12205c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L6132)

  **Форма вызова [`ares_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L6132):**

  ```lm2
  net\dns\cares\ares_getaddrinfo(input_channel input_node input_service input_hints input_callback input_arg)
  ```

  **Реализация C:** [ares_getaddrinfo.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_getaddrinfo.c&lang=ru#line-756)

  Источник: [ares.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-551) · [Адаптер LMX: net.lm2:6117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6117)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_15f3c8db47e42d04).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_gethostbyaddr`](../../docs/core_catalog/bindings/net.lm2#L6179)

  **Форма вызова [`ares_gethostbyaddr`](../../docs/core_catalog/bindings/net.lm2#L6179):**

  ```lm2
  net\dns\cares\ares_gethostbyaddr(input_channel input_addr input_addrlen input_family input_callback input_arg)
  ```

  **Реализация C:** [ares_gethostbyaddr.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyaddr.c&lang=ru#line-108)

  Источник: [ares.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-895) · [Адаптер LMX: net.lm2:6165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6165)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_89577fdb87e71175).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_gethostbyname`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_8b4dcaf574db13d7)

  **Форма вызова `ares_gethostbyname`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_gethostbyname.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyname.c&lang=ru#line-99)

  Источник: [ares.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-887) · [Описание LMX: network_extra_cares.lmx:198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-198)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_8b4dcaf574db13d7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_gethostbyname_file`](../../docs/core_catalog/bindings/net.lm2#L6148)

  **Форма вызова [`ares_gethostbyname_file`](../../docs/core_catalog/bindings/net.lm2#L6148):**

  ```lm2
  net\dns\cares\ares_gethostbyname_file(input_channel input_name input_family input_host)
  ```

  **Реализация C:** [ares_gethostbyname.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyname.c&lang=ru#line-329)

  Источник: [ares.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-891) · [Адаптер LMX: net.lm2:6137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6137)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_029ba1da4ebb3bdf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L6296)

  **Форма вызова [`ares_getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L6296):**

  ```lm2
  net\dns\cares\ares_getnameinfo(input_channel input_sa input_salen input_flags input_callback input_arg)
  ```

  **Реализация C:** [ares_getnameinfo.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_getnameinfo.c&lang=ru#line-188)

  Источник: [ares.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-899) · [Адаптер LMX: net.lm2:6281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6281)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_e9c711fad2fb8f29).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`dnsrec` — DNS record; `idx` выбирает вопрос в его массиве, `qtype` задаёт новый тип этого вопроса.

- [`net\dns\ares_dns_record_query_set_type`](../../docs/core_catalog/bindings/net.lm2#L6404)

  Замените type вопроса другим type. Это можно использовать, когда необходимо запросить более одного class адресов (например, A и AAAA).

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_record_query_set_type`](../../docs/core_catalog/bindings/net.lm2#L6404):**

  ```lm2
  net\dns\cares\ares_dns_record_query_set_type(input_dnsrec input_idx input_qtype)
  ```

  <a id="worked-capi_e1adc67dd016803f"></a>
  **Пример на LMX · `ares_dns_record_query_set_type`**

  Вызовем `ares_dns_record_query_set_type` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :net\dns\cares\ares_status_t net\dns\cares\ares_dns_record_query_set_type(dnsrec idx qtype)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [ares_dns_record.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-306)

  Источник: [ares_dns_record.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-669) · [Адаптер LMX: net.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6392) · [ares_dns_record.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-677) · [Адаптер LMX: net.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6392)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_e1adc67dd016803f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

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

- [`net\dns\ares_dns_addr_to_ptr`](../../docs/core_catalog/bindings/net.lm2#L7213)

  Преобразуйте IP-адрес в format PTR для in-addr.arpa или in6.arpa.

  **Результат:** string, представляющая PTR, используйте ares_free_string(), чтобы освободить

  **Форма вызова [`ares_dns_addr_to_ptr`](../../docs/core_catalog/bindings/net.lm2#L7213):**

  ```lm2
  net\dns\cares\ares_dns_addr_to_ptr(input_addr)
  ```

  **Реализация C:** [ares_dns_record.c:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1496)

  Источник: [ares_dns_record.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-500) · [Адаптер LMX: net.lm2:7206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7206) · [ares_dns_record.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-505) · [Адаптер LMX: net.lm2:7206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7206)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_95809b6660a7f8f9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_class_fromstr`](../../docs/core_catalog/bindings/net.lm2#L6323)

  Преобразовать имя class DNS в виде string в ares_dns_class_t.

  **Результат:** ARES_TRUE об успехе

  **Форма вызова [`ares_dns_class_fromstr`](../../docs/core_catalog/bindings/net.lm2#L6323):**

  ```lm2
  net\dns\cares\ares_dns_class_fromstr(input_qclass input_str)
  ```

  **Реализация C:** [ares_dns_mapping.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-678)

  Источник: [ares_dns_record.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-461) · [Адаптер LMX: net.lm2:6314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6314) · [ares_dns_record.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-467) · [Адаптер LMX: net.lm2:6314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6314)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_61f2a9a5a248f604).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_class_tostr`](../../docs/core_catalog/bindings/net.lm2#L5699)

  Строковое представление class DNS

  **Результат:** string

  **Форма вызова [`ares_dns_class_tostr`](../../docs/core_catalog/bindings/net.lm2#L5699):**

  ```lm2
  net\dns\cares\ares_dns_class_tostr(input_qclass)
  ```

  <a id="worked-capi_879a54335204b2d6"></a>
  **Пример на LMX · `ares_dns_class_tostr`**

  Сохраним адрес, возвращённый `ares_dns_class_tostr`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char net\dns\cares\ares_dns_class_tostr(qclass)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [ares_dns_mapping.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-251)

  Источник: [ares_dns_record.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-433) · [Адаптер LMX: net.lm2:5692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5692) · [ares_dns_record.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-438) · [Адаптер LMX: net.lm2:5692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5692)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_879a54335204b2d6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_opcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L5711)

  Строковое представление DNS OpCode

  **Результат:** string

  **Форма вызова [`ares_dns_opcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L5711):**

  ```lm2
  net\dns\cares\ares_dns_opcode_tostr(input_opcode)
  ```

  **Реализация C:** [ares_dns_mapping.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-268)

  Источник: [ares_dns_record.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-440) · [Адаптер LMX: net.lm2:5704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5704) · [ares_dns_record.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-445) · [Адаптер LMX: net.lm2:5704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5704)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_98de33338fcca3e0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_parse`](../../docs/core_catalog/bindings/net.lm2#L5925)

  Разберите полное сообщение DNS.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_parse`](../../docs/core_catalog/bindings/net.lm2#L5925):**

  ```lm2
  net\dns\cares\ares_dns_parse(input_buf input_buf_len input_flags input_dnsrec)
  ```

  **Реализация C:** [ares_dns_parse.c:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_parse.c&lang=ru#line-1338)

  Источник: [ares_dns_record.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1079) · [Адаптер LMX: net.lm2:5911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5911) · [ares_dns_record.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1088) · [Адаптер LMX: net.lm2:5911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5911)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_9b15b418c478e2b5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_pton`](../../docs/core_catalog/bindings/net.lm2#L5870)

  Преобразуйте любой действительный IP-адрес (ipv4 или ipv6) в структуру ares_addr и верните начальный pointer адреса сетевого byte order и длину адреса (4 или 16).

  **Результат:** pointer на начало двоичного адреса или NULL в случае ошибки.

  **Форма вызова [`ares_dns_pton`](../../docs/core_catalog/bindings/net.lm2#L5870):**

  ```lm2
  net\dns\cares\ares_dns_pton(input_ipaddr input_addr input_out_len)
  ```

  **Реализация C:** [ares_hosts_file.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_hosts_file.c&lang=ru#line-103)

  Источник: [ares_dns_record.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-487) · [Адаптер LMX: net.lm2:5858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5858) · [ares_dns_record.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-497) · [Адаптер LMX: net.lm2:5858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5858)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_96d1bd314071e312).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L5723)

  Преобразование кода ответа DNS в виде string в ares_dns_rcode_t.

  **Результат:** ARES_TRUE об успехе

  **Форма вызова [`ares_dns_rcode_tostr`](../../docs/core_catalog/bindings/net.lm2#L5723):**

  ```lm2
  net\dns\cares\ares_dns_rcode_tostr(input_rcode)
  ```

  **Реализация C:** [ares_dns_mapping.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-917)

  Источник: [ares_dns_record.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-480) · [Адаптер LMX: net.lm2:5716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5716) · [ares_dns_record.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-485) · [Адаптер LMX: net.lm2:5716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5716)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_1ad890c4da890955).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rec_type_fromstr`](../../docs/core_catalog/bindings/net.lm2#L6337)

  Преобразование type record DNS в виде string в ares_dns_rec_type_t.

  **Результат:** ARES_TRUE об успехе

  **Форма вызова [`ares_dns_rec_type_fromstr`](../../docs/core_catalog/bindings/net.lm2#L6337):**

  ```lm2
  net\dns\cares\ares_dns_rec_type_fromstr(input_qtype input_str)
  ```

  **Реализация C:** [ares_dns_mapping.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-707)

  Источник: [ares_dns_record.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-470) · [Адаптер LMX: net.lm2:6328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6328) · [ares_dns_record.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-476) · [Адаптер LMX: net.lm2:6328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6328)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_b3d075c874774e31).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rec_type_tostr`](../../docs/core_catalog/bindings/net.lm2#L5735)

  Строковое представление type record DNS

  **Результат:** string

  **Форма вызова [`ares_dns_rec_type_tostr`](../../docs/core_catalog/bindings/net.lm2#L5735):**

  ```lm2
  net\dns\cares\ares_dns_rec_type_tostr(input_type)
  ```

  **Реализация C:** [ares_dns_mapping.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-204)

  Источник: [ares_dns_record.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-426) · [Адаптер LMX: net.lm2:5728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5728) · [ares_dns_record.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-431) · [Адаптер LMX: net.lm2:5728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5728)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_49cb5484744d2db5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_duplicate`](../../docs/core_catalog/bindings/net.lm2#L7127)

  Дублируйте полное сообщение DNS. При этом не копируются внутренние элементы (например, возможность уменьшения ttl).

  **Результат:** дублированный object record DNS или NULL из-за нехватки memory.

  **Форма вызова [`ares_dns_record_duplicate`](../../docs/core_catalog/bindings/net.lm2#L7127):**

  ```lm2
  net\dns\cares\ares_dns_record_duplicate(input_dnsrec)
  ```

  **Реализация C:** [ares_dns_record.c:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1695)

  Источник: [ares_dns_record.h:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1104) · [Адаптер LMX: net.lm2:7120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7120) · [ares_dns_record.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1111) · [Адаптер LMX: net.lm2:7120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7120)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_e2c34a778b222905).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_rr_add`](../../docs/core_catalog/bindings/net.lm2#L6970)

  Добавьте record ресурса в record DNS.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_record_rr_add`](../../docs/core_catalog/bindings/net.lm2#L6970):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_add(input_rr_out input_dnsrec input_sect input_name input_type input_rclass input_ttl)
  ```

  **Реализация C:** [ares_dns_record.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-396)

  Источник: [ares_dns_record.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-712) · [Адаптер LMX: net.lm2:6950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6950) · [ares_dns_record.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-725) · [Адаптер LMX: net.lm2:6950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6950)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_78cd562107992c9e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_rr_cnt`](../../docs/core_catalog/bindings/net.lm2#L6660)

  Получите количество record ресурсов в соответствующем разделе.

  **Результат:** количество record ресурсов.

  **Форма вызова [`ares_dns_record_rr_cnt`](../../docs/core_catalog/bindings/net.lm2#L6660):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_cnt(input_dnsrec input_sect)
  ```

  **Реализация C:** [ares_dns_record.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-349)

  Источник: [ares_dns_record.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-702) · [Адаптер LMX: net.lm2:6651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6651) · [ares_dns_record.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-708) · [Адаптер LMX: net.lm2:6651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6651)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_93fa1976bf4969f0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_rr_del`](../../docs/core_catalog/bindings/net.lm2#L6353)

  Удалить record ресурса на основе раздела и index

  **Результат:** ARES_SUCCESS в случае успеха, в противном случае — error code.

  **Форма вызова [`ares_dns_record_rr_del`](../../docs/core_catalog/bindings/net.lm2#L6353):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_del(input_dnsrec input_sect input_idx)
  ```

  **Реализация C:** [ares_dns_record.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-450)

  Источник: [ares_dns_record.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-753) · [Адаптер LMX: net.lm2:6342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6342) · [ares_dns_record.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-760) · [Адаптер LMX: net.lm2:6342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6342)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_358a6f7ab279bd96).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_add_abin`](../../docs/core_catalog/bindings/net.lm2#L6470)

  Добавьте данные значения двоичного array (ABINP) для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP. Значение будет добавлено как последний элемент array.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_rr_add_abin`](../../docs/core_catalog/bindings/net.lm2#L6470):**

  ```lm2
  net\dns\cares\ares_dns_rr_add_abin(input_dns_rr input_key input_val input_len)
  ```

  **Реализация C:** [ares_dns_record.c:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-925)

  Источник: [ares_dns_record.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-879) · [Адаптер LMX: net.lm2:6456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6456) · [ares_dns_record.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-889) · [Адаптер LMX: net.lm2:6456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6456)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_6da5cbfe3dd8e37a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_del_abin`](../../docs/core_catalog/bindings/net.lm2#L6532)

  Удалить данные значения двоичного array (ABINP) для указанной record ресурса и ключа по указанному index. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP. Значение в index будет удалено.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_rr_del_abin`](../../docs/core_catalog/bindings/net.lm2#L6532):**

  ```lm2
  net\dns\cares\ares_dns_rr_del_abin(input_dns_rr input_key input_idx)
  ```

  **Реализация C:** [ares_dns_record.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-908)

  Источник: [ares_dns_record.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-894) · [Адаптер LMX: net.lm2:6520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6520) · [ares_dns_record.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-903) · [Адаптер LMX: net.lm2:6520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6520)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_a4e765215250b1c0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_del_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L6582)

  Удалите опцию для RR по идентификатору.

  **Результат:** ARES_SUCCESS, если удален, ARES_ENOTFOUND, если не найден.

  **Форма вызова [`ares_dns_rr_del_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L6582):**

  ```lm2
  net\dns\cares\ares_dns_rr_del_opt_byid(input_dns_rr input_key input_opt)
  ```

  **Реализация C:** [ares_dns_record.c:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1459)

  Источник: [ares_dns_record.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-922) · [Адаптер LMX: net.lm2:6571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6571) · [ares_dns_record.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-929) · [Адаптер LMX: net.lm2:6571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6571)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_777c43a0f5fc5d04).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_key_datatype`](../../docs/core_catalog/bindings/net.lm2#L5747)

  Получите datatype, связанный с ключом record ресурса.

  **Результат:** datatype

  **Форма вызова [`ares_dns_rr_key_datatype`](../../docs/core_catalog/bindings/net.lm2#L5747):**

  ```lm2
  net\dns\cares\ares_dns_rr_key_datatype(input_key)
  ```

  **Реализация C:** [ares_dns_mapping.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-466)

  Источник: [ares_dns_record.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-540) · [Адаптер LMX: net.lm2:5740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5740) · [ares_dns_record.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-546) · [Адаптер LMX: net.lm2:5740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5740)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_f99422192939846c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_key_to_rec_type`](../../docs/core_catalog/bindings/net.lm2#L5758)

  Получите type record ресурса DNS, связанный с ключом record ресурса.

  **Результат:** DNS type record ресурса

  **Форма вызова [`ares_dns_rr_key_to_rec_type`](../../docs/core_catalog/bindings/net.lm2#L5758):**

  ```lm2
  net\dns\cares\ares_dns_rr_key_to_rec_type(input_key)
  ```

  **Реализация C:** [ares_dns_mapping.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-191)

  Источник: [ares_dns_record.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-548) · [Адаптер LMX: net.lm2:5751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5751) · [ares_dns_record.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-554) · [Адаптер LMX: net.lm2:5751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5751)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_e0cb70d9a0b6cc87).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_key_tostr`](../../docs/core_catalog/bindings/net.lm2#L5769)

  Строковое представление parameter record ресурса DNS

  **Результат:** string

  **Форма вызова [`ares_dns_rr_key_tostr`](../../docs/core_catalog/bindings/net.lm2#L5769):**

  ```lm2
  net\dns\cares\ares_dns_rr_key_tostr(input_key)
  ```

  **Реализация C:** [ares_dns_mapping.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-285)

  Источник: [ares_dns_record.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-447) · [Адаптер LMX: net.lm2:5762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5762) · [ares_dns_record.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-452) · [Адаптер LMX: net.lm2:5762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5762)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_c128aed7d890fa57).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_section_tostr`](../../docs/core_catalog/bindings/net.lm2#L5781)

  Строковое представление раздела record ресурса DNS

  **Результат:** string

  **Форма вызова [`ares_dns_section_tostr`](../../docs/core_catalog/bindings/net.lm2#L5781):**

  ```lm2
  net\dns\cares\ares_dns_section_tostr(input_section)
  ```

  **Реализация C:** [ares_dns_mapping.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-752)

  Источник: [ares_dns_record.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-454) · [Адаптер LMX: net.lm2:5774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5774) · [ares_dns_record.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-459) · [Адаптер LMX: net.lm2:5774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5774)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_a83a786e726ddfe5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_write`](../../docs/core_catalog/bindings/net.lm2#L6693)

  Напишите полное сообщение DNS.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_write`](../../docs/core_catalog/bindings/net.lm2#L6693):**

  ```lm2
  net\dns\cares\ares_dns_write(input_dnsrec input_buf input_buf_len)
  ```

  **Реализация C:** [ares_dns_write.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_write.c&lang=ru#line-1201)

  Источник: [ares_dns_record.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1092) · [Адаптер LMX: net.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6681) · [ares_dns_record.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1100) · [Адаптер LMX: net.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6681)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_9ee4bebf729fdf66).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_a_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_444979bf6982a56c)

  * Анализируем buffer, начиная с *abuf и длиной alen byte, * ранее полученный в результате вызова ares_search. Поместите результаты в *host, если оно не равно нулю. * Кроме того, если значение addrttls не равно null, поместите в этот array до *naddrttls IPv4-address вместе с * их TTL и задайте для *naddrttls количество address, * записанных таким образом.

  **Форма вызова `ares_parse_a_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_parse_a_reply.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_a_reply.c&lang=ru#line-48)

  Источник: [ares.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1098) · [Описание LMX: network_extra_cares.lmx:216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-216) · [ares.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1106) · [Описание LMX: network_extra_cares.lmx:216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-216)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_444979bf6982a56c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_aaaa_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_ff85b05e2a514ba7)

  **Форма вызова `ares_parse_aaaa_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_parse_aaaa_reply.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_aaaa_reply.c&lang=ru#line-51)

  Источник: [ares.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1110) · [Описание LMX: network_extra_cares.lmx:217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_ff85b05e2a514ba7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_caa_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_4e93763143f1ac53)

  **Форма вызова `ares_parse_caa_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_parse_caa_reply.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_caa_reply.c&lang=ru#line-30)

  Источник: [ares.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1114) · [Описание LMX: network_extra_cares.lmx:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-218)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_4e93763143f1ac53).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_mx_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_2d2e1fe3150272c1)

  **Форма вызова `ares_parse_mx_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_parse_mx_reply.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_mx_reply.c&lang=ru#line-30)

  Источник: [ares.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1127) · [Описание LMX: network_extra_cares.lmx:219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-219)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_2d2e1fe3150272c1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_naptr_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_865b1ce5110a50f5)

  **Форма вызова `ares_parse_naptr_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_parse_naptr_reply.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_naptr_reply.c&lang=ru#line-29)

  Источник: [ares.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1136) · [Описание LMX: network_extra_cares.lmx:220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-220)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_865b1ce5110a50f5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_ns_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_d8c54d3ac76afb16)

  **Форма вызова `ares_parse_ns_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_parse_ns_reply.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_ns_reply.c&lang=ru#line-39)

  Источник: [ares.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1121) · [Описание LMX: network_extra_cares.lmx:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-221)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_d8c54d3ac76afb16).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_ptr_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b7ade3b482baad48)

  **Форма вызова `ares_parse_ptr_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_parse_ptr_reply.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_ptr_reply.c&lang=ru#line-186)

  Источник: [ares.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1117) · [Описание LMX: network_extra_cares.lmx:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-222)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_b7ade3b482baad48).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_soa_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_fc4340bd09fcf4f5)

  **Форма вызова `ares_parse_soa_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_parse_soa_reply.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_soa_reply.c&lang=ru#line-30)

  Источник: [ares.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1139) · [Описание LMX: network_extra_cares.lmx:223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-223)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_fc4340bd09fcf4f5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_srv_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_944c47b59f462df1)

  **Форма вызова `ares_parse_srv_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_parse_srv_reply.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_srv_reply.c&lang=ru#line-30)

  Источник: [ares.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1124) · [Описание LMX: network_extra_cares.lmx:224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-224)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_944c47b59f462df1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_txt_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_905a01a7abffc3f0)

  **Форма вызова `ares_parse_txt_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_parse_txt_reply.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_txt_reply.c&lang=ru#line-126)

  Источник: [ares.h:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1130) · [Описание LMX: network_extra_cares.lmx:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-225)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_905a01a7abffc3f0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_txt_reply_ext`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_5731d24b8dfd6562)

  **Форма вызова `ares_parse_txt_reply_ext`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_parse_txt_reply.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_txt_reply.c&lang=ru#line-136)

  Источник: [ares.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1133) · [Описание LMX: network_extra_cares.lmx:226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-226)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_5731d24b8dfd6562).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_parse_uri_reply`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_c9145241c3e6e291)

  **Форма вызова `ares_parse_uri_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_parse_uri_reply.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_uri_reply.c&lang=ru#line-30)

  Источник: [ares.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1142) · [Описание LMX: network_extra_cares.lmx:227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-227)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_c9145241c3e6e291).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `dnsrec`, `dns_rr`, `rr`, `sect`, `idx`, `key`, `opt`, `type` | Dnsrec хранит сообщение, dns_rr/rr — отдельную запись. Sect/idx выбирает запись, key — поле; opt либо idx выбирает опцию поля. Type задаёт тип записи для запроса списка ключей. |
| `len`, `val`, `val_len`, `cnt` | Len/val_len получает размер двоичного значения в байтах; val возвращает указатель на данные опции. Cnt получает число ключей, возвращённых get_keys. Данные getter принадлежат записи. |

- [`net\dns\ares_dns_opt_get_datatype`](../../docs/core_catalog/bindings/net.lm2#L5839)

  Расширения опций/parameter для некоторых RR могут быть несколько непрозрачными, это помогает вернуть наилучшее соответствие datatype для интерпретации record parameter.

  **Результат:** datatype

  **Форма вызова [`ares_dns_opt_get_datatype`](../../docs/core_catalog/bindings/net.lm2#L5839):**

  ```lm2
  net\dns\cares\ares_dns_opt_get_datatype(input_key input_opt)
  ```

  **Реализация C:** [ares_dns_mapping.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-830)

  Источник: [ares_dns_record.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-508) · [Адаптер LMX: net.lm2:5829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5829) · [ares_dns_record.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-517) · [Адаптер LMX: net.lm2:5829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5829)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_5e31b73e9347383e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_opt_get_name`](../../docs/core_catalog/bindings/net.lm2#L5853)

  Расширения опций/parameter для некоторых RR могут быть несколько непрозрачными, это помогает вернуть имя, если опция известна.

  **Результат:** имя или NULL, если неизвестно.

  **Форма вызова [`ares_dns_opt_get_name`](../../docs/core_catalog/bindings/net.lm2#L5853):**

  ```lm2
  net\dns\cares\ares_dns_opt_get_name(input_key input_opt)
  ```

  **Реализация C:** [ares_dns_mapping.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-903)

  Источник: [ares_dns_record.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-519) · [Адаптер LMX: net.lm2:5843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5843) · [ares_dns_record.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-526) · [Адаптер LMX: net.lm2:5843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5843)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_540c65abe4f2515c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_get_flags`](../../docs/core_catalog/bindings/net.lm2#L7149)

  Получите flag record DNS.

  **Результат:** Один или несколько \ares_dns_flags_t

  **Форма вызова [`ares_dns_record_get_flags`](../../docs/core_catalog/bindings/net.lm2#L7149):**

  ```lm2
  net\dns\cares\ares_dns_record_get_flags(input_dnsrec)
  ```

  **Реализация C:** [ares_dns_record.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-109)

  Источник: [ares_dns_record.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-616) · [Адаптер LMX: net.lm2:7142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7142) · [ares_dns_record.h:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-622) · [Адаптер LMX: net.lm2:7142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7142)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_2d64466ec580d39c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_get_id`](../../docs/core_catalog/bindings/net.lm2#L7156)

  Получите запрос DNS ID

  **Результат:** DNS идентификатор запроса

  **Форма вызова [`ares_dns_record_get_id`](../../docs/core_catalog/bindings/net.lm2#L7156):**

  ```lm2
  net\dns\cares\ares_dns_record_get_id(input_dnsrec)
  ```

  **Реализация C:** [ares_dns_record.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-92)

  Источник: [ares_dns_record.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-599) · [Адаптер LMX: net.lm2:7142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7142) · [ares_dns_record.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-605) · [Адаптер LMX: net.lm2:7142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7142)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_fbe2e96ca80ea351).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_get_opcode`](../../docs/core_catalog/bindings/net.lm2#L7105)

  Получить OpCode record DNS.

  **Результат:** код операции

  **Форма вызова [`ares_dns_record_get_opcode`](../../docs/core_catalog/bindings/net.lm2#L7105):**

  ```lm2
  net\dns\cares\ares_dns_record_get_opcode(input_dnsrec)
  ```

  **Реализация C:** [ares_dns_record.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-117)

  Источник: [ares_dns_record.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-624) · [Адаптер LMX: net.lm2:7098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7098) · [ares_dns_record.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-630) · [Адаптер LMX: net.lm2:7098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7098)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_25afe6be428f43fe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_get_rcode`](../../docs/core_catalog/bindings/net.lm2#L7116)

  Получить RCode record DNS

  **Результат:** rcode

  **Форма вызова [`ares_dns_record_get_rcode`](../../docs/core_catalog/bindings/net.lm2#L7116):**

  ```lm2
  net\dns\cares\ares_dns_record_get_rcode(input_dnsrec)
  ```

  **Реализация C:** [ares_dns_record.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-125)

  Источник: [ares_dns_record.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-632) · [Адаптер LMX: net.lm2:7109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7109) · [ares_dns_record.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-638) · [Адаптер LMX: net.lm2:7109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7109)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_11b9d00c9dbfb9d6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_rr_get`](../../docs/core_catalog/bindings/net.lm2#L6368)

  Получите доступную для record record ресурса на основе раздела и index.

  **Результат:** NULL при неправильном использовании, в противном случае — записываемый pointer на record ресурса.

  **Форма вызова [`ares_dns_record_rr_get`](../../docs/core_catalog/bindings/net.lm2#L6368):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_get(input_dnsrec input_sect input_idx)
  ```

  **Реализация C:** [ares_dns_record.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-474)

  Источник: [ares_dns_record.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-730) · [Адаптер LMX: net.lm2:6357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6357) · [ares_dns_record.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-737) · [Адаптер LMX: net.lm2:6357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6357)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_7945c9ae1a81faf1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_record_rr_get_const`](../../docs/core_catalog/bindings/net.lm2#L6676)

  Получите недоступную для record record ресурса на основе раздела и index.

  **Результат:** NULL при неправильном использовании, в противном случае константный pointer на record ресурса.

  **Форма вызова [`ares_dns_record_rr_get_const`](../../docs/core_catalog/bindings/net.lm2#L6676):**

  ```lm2
  net\dns\cares\ares_dns_record_rr_get_const(input_dnsrec input_sect input_idx)
  ```

  **Реализация C:** [ares_dns_record.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-499)

  Источник: [ares_dns_record.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-741) · [Адаптер LMX: net.lm2:6665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6665) · [ares_dns_record.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-749) · [Адаптер LMX: net.lm2:6665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6665)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_c2cd2732de18ff7f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_abin`](../../docs/core_catalog/bindings/net.lm2#L6875)

  Получите pointer на данные двоичного array по указанному index. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP. Если ABINP, данные гарантированно будут иметь терминатор NULL, который не включен в длину. Если вы хотите объединить все элементы array, вместо этого можно использовать ares_dns_rr_get_bin().

  **Результат:** двоичные данные pointer или NULL в случае ошибки

  **Форма вызова [`ares_dns_rr_get_abin`](../../docs/core_catalog/bindings/net.lm2#L6875):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_abin(input_dns_rr input_key input_idx input_len)
  ```

  **Реализация C:** [ares_dns_record.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-890)

  Источник: [ares_dns_record.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1017) · [Адаптер LMX: net.lm2:6860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6860) · [ares_dns_record.h:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1030) · [Адаптер LMX: net.lm2:6860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6860)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_8fbd989b9fbc671a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_abin_cnt`](../../docs/core_catalog/bindings/net.lm2#L6769)

  Получите счетчик array сохраненных двоичных значений. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP.

  **Результат:** количество значений

  **Форма вызова [`ares_dns_rr_get_abin_cnt`](../../docs/core_catalog/bindings/net.lm2#L6769):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_abin_cnt(input_dns_rr input_key)
  ```

  **Реализация C:** [ares_dns_record.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-873)

  Источник: [ares_dns_record.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1007) · [Адаптер LMX: net.lm2:6759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6759) · [ares_dns_record.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1014) · [Адаптер LMX: net.lm2:6759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6759)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_8a052f9607f2f9ec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_addr`](../../docs/core_catalog/bindings/net.lm2#L6755)

  Получите pointer на адрес ipv4. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR.

  **Результат:** pointer на адрес ipv4 или NULL в случае ошибки

  **Форма вызова [`ares_dns_rr_get_addr`](../../docs/core_catalog/bindings/net.lm2#L6755):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_addr(input_dns_rr input_key)
  ```

  **Реализация C:** [ares_dns_record.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-748)

  Источник: [ares_dns_record.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-933) · [Адаптер LMX: net.lm2:6746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6746) · [ares_dns_record.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-941) · [Адаптер LMX: net.lm2:6746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6746)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_2204be01d024ac10).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_addr6`](../../docs/core_catalog/bindings/net.lm2#L6742)

  Получите pointer на адрес ipv6. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR6.

  **Результат:** pointer на адрес ipv6 или NULL в случае ошибки

  **Форма вызова [`ares_dns_rr_get_addr6`](../../docs/core_catalog/bindings/net.lm2#L6742):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_addr6(input_dns_rr input_key)
  ```

  **Реализация C:** [ares_dns_record.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-765)

  Источник: [ares_dns_record.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-943) · [Адаптер LMX: net.lm2:6733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6733) · [ares_dns_record.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-951) · [Адаптер LMX: net.lm2:6733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6733)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_d0a7c50d45265781).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_bin`](../../docs/core_catalog/bindings/net.lm2#L6834)

  Получите pointer на двоичные данные. Может использоваться только с ключами с datatype ARES_DATATYPE_BIN, ARES_DATATYPE_BINP,  или ARES_DATATYPE_ABINP. Если BINP или ABINP, данные гарантированно будут иметь терминатор NULL, который не включен в длину.

  **Результат:** двоичные данные pointer или NULL в случае ошибки

  **Форма вызова [`ares_dns_rr_get_bin`](../../docs/core_catalog/bindings/net.lm2#L6834):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_bin(input_dns_rr input_key input_len)
  ```

  **Реализация C:** [ares_dns_record.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-833)

  Источник: [ares_dns_record.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-993) · [Адаптер LMX: net.lm2:6821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6821) · [ares_dns_record.h:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1004) · [Адаптер LMX: net.lm2:6821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6821)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_c8514c8a7bc40dc7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_class`](../../docs/core_catalog/bindings/net.lm2#L7168)

  Получить class record ресурса

  **Результат:** class

  **Форма вызова [`ares_dns_rr_get_class`](../../docs/core_catalog/bindings/net.lm2#L7168):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_class(input_rr)
  ```

  **Реализация C:** [ares_dns_record.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-521)

  Источник: [ares_dns_record.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-779) · [Адаптер LMX: net.lm2:7161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7161) · [ares_dns_record.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-784) · [Адаптер LMX: net.lm2:7161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7161)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_1a51fa52f61f403b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_keys`](../../docs/core_catalog/bindings/net.lm2#L5824)

  Получите список ключей record ресурсов, которые можно установить или получить для type record ресурса.

  **Результат:** array ключей, связанных с record ресурса

  **Форма вызова [`ares_dns_rr_get_keys`](../../docs/core_catalog/bindings/net.lm2#L5824):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_keys(input_type input_cnt)
  ```

  **Реализация C:** [ares_dns_mapping.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-603)

  Источник: [ares_dns_record.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-530) · [Адаптер LMX: net.lm2:5815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5815) · [ares_dns_record.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-538) · [Адаптер LMX: net.lm2:5815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5815)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_85f538d133a7931c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_name`](../../docs/core_catalog/bindings/net.lm2#L7190)

  Получить имя/имя хоста record ресурса

  **Результат:** Имя

  **Форма вызова [`ares_dns_rr_get_name`](../../docs/core_catalog/bindings/net.lm2#L7190):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_name(input_rr)
  ```

  **Реализация C:** [ares_dns_record.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-505)

  Источник: [ares_dns_record.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-765) · [Адаптер LMX: net.lm2:7183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7183) · [ares_dns_record.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-770) · [Адаптер LMX: net.lm2:7183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7183)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_4868370ad7e232c1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_opt`](../../docs/core_catalog/bindings/net.lm2#L6855)

  Получите опцию RR по index.

  **Результат:** Ключ/идентификатор опции в случае успеха, 65535 в случае неправильного использования.

  **Форма вызова [`ares_dns_rr_get_opt`](../../docs/core_catalog/bindings/net.lm2#L6855):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_opt(input_dns_rr input_key input_idx input_val input_val_len)
  ```

  **Реализация C:** [ares_dns_record.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1018)

  Источник: [ares_dns_record.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1043) · [Адаптер LMX: net.lm2:6839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6839) · [ares_dns_record.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1057) · [Адаптер LMX: net.lm2:6839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6839)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_f9aed0058419a873).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L6896)

  Получите опцию для RR по ключу/идентификатору опции.

  **Результат:** ARES_TRUE при успехе, ARES_FALSE при неправильном использовании.

  **Форма вызова [`ares_dns_rr_get_opt_byid`](../../docs/core_catalog/bindings/net.lm2#L6896):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_opt_byid(input_dns_rr input_key input_opt input_val input_val_len)
  ```

  **Реализация C:** [ares_dns_record.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1056)

  Источник: [ares_dns_record.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1060) · [Адаптер LMX: net.lm2:6880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6880) · [ares_dns_record.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1073) · [Адаптер LMX: net.lm2:6880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6880)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_68caaf0ae8f9f305).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_opt_cnt`](../../docs/core_catalog/bindings/net.lm2#L6777)

  Получите количество опций, сохраненных для RR.

  **Результат:** count или 0, если нет.

  **Форма вызова [`ares_dns_rr_get_opt_cnt`](../../docs/core_catalog/bindings/net.lm2#L6777):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_opt_cnt(input_dns_rr input_key)
  ```

  **Реализация C:** [ares_dns_record.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1001)

  Источник: [ares_dns_record.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1034) · [Адаптер LMX: net.lm2:6759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6759) · [ares_dns_record.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1040) · [Адаптер LMX: net.lm2:6759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6759)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_70f991f790b56231).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_str`](../../docs/core_catalog/bindings/net.lm2#L6729)

  Получить pointer на string. Может использоваться только с ключами с datatype ARES_DATATYPE_STR и ARES_DATATYPE_NAME.

  **Результат:** string pointer или NULL в случае ошибки

  **Форма вызова [`ares_dns_rr_get_str`](../../docs/core_catalog/bindings/net.lm2#L6729):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_str(input_dns_rr input_key)
  ```

  **Реализация C:** [ares_dns_record.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-983)

  Источник: [ares_dns_record.h:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-953) · [Адаптер LMX: net.lm2:6719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6719) · [ares_dns_record.h:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-960) · [Адаптер LMX: net.lm2:6719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6719)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_a4adb4b74aeb9a31).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_ttl`](../../docs/core_catalog/bindings/net.lm2#L7201)

  Получите record ресурса TTL.

  **Результат:** TTL

  **Форма вызова [`ares_dns_rr_get_ttl`](../../docs/core_catalog/bindings/net.lm2#L7201):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_ttl(input_rr)
  ```

  <a id="worked-capi_4226932c0c050588"></a>
  **Пример на LMX · `ares_dns_rr_get_ttl`**

  Сверим ответ `ares_dns_rr_get_ttl` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint net\dns\cares\ares_dns_rr_get_ttl(rr)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [ares_dns_record.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-529)

  Источник: [ares_dns_record.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-786) · [Адаптер LMX: net.lm2:7194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7194) · [ares_dns_record.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-791) · [Адаптер LMX: net.lm2:7194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7194)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_4226932c0c050588).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_type`](../../docs/core_catalog/bindings/net.lm2#L7179)

  Получить type record ресурса

  **Результат:** type

  **Форма вызова [`ares_dns_rr_get_type`](../../docs/core_catalog/bindings/net.lm2#L7179):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_type(input_rr)
  ```

  **Реализация C:** [ares_dns_record.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-513)

  Источник: [ares_dns_record.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-772) · [Адаптер LMX: net.lm2:7172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7172) · [ares_dns_record.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-777) · [Адаптер LMX: net.lm2:7172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7172)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_f70f85b99395bb80).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_u16`](../../docs/core_catalog/bindings/net.lm2#L6816)

  Получите 16-битное integer без знака. Может использоваться только с ключами с datatype ARES_DATATYPE_U16.

  **Результат:** 16-битное integer без знака

  **Форма вызова [`ares_dns_rr_get_u16`](../../docs/core_catalog/bindings/net.lm2#L6816):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_u16(input_dns_rr input_key)
  ```

  **Реализация C:** [ares_dns_record.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-799)

  Источник: [ares_dns_record.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-973) · [Адаптер LMX: net.lm2:6807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6807) · [ares_dns_record.h:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-980) · [Адаптер LMX: net.lm2:6807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6807)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_68cb4a1d8764fbf1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_u32`](../../docs/core_catalog/bindings/net.lm2#L6803)

  Получить 32-битное integer без знака. Может использоваться только с ключами с datatype ARES_DATATYPE_U32.

  **Результат:** 32-битное integer без знака

  **Форма вызова [`ares_dns_rr_get_u32`](../../docs/core_catalog/bindings/net.lm2#L6803):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_u32(input_dns_rr input_key)
  ```

  **Реализация C:** [ares_dns_record.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-816)

  Источник: [ares_dns_record.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-983) · [Адаптер LMX: net.lm2:6794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6794) · [ares_dns_record.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-990) · [Адаптер LMX: net.lm2:6794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6794)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_93ce5fc85bf98ea8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_get_u8`](../../docs/core_catalog/bindings/net.lm2#L6790)

  Получить 8-битное integer без знака. Может использоваться только с ключами с datatype ARES_DATATYPE_U8.

  **Результат:** 8-битное integer без знака

  **Форма вызова [`ares_dns_rr_get_u8`](../../docs/core_catalog/bindings/net.lm2#L6790):**

  ```lm2
  net\dns\cares\ares_dns_rr_get_u8(input_dns_rr input_key)
  ```

  **Реализация C:** [ares_dns_record.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-782)

  Источник: [ares_dns_record.h:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-963) · [Адаптер LMX: net.lm2:6781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6781) · [ares_dns_record.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-970) · [Адаптер LMX: net.lm2:6781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6781)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_4fdc58ba6fd48bd9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`dnsrec`, `id`, `flags`, `opcode`, `rcode` — Dnsrec получает новое DNS-сообщение. Id, flags, opcode и rcode задают его заголовок: идентификатор, флаги, вид операции и код ответа.

- [`net\dns\ares_dns_record_create`](../../docs/core_catalog/bindings/net.lm2#L6945)

  Создайте новый object record DNS.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_record_create`](../../docs/core_catalog/bindings/net.lm2#L6945):**

  ```lm2
  net\dns\cares\ares_dns_record_create(input_dnsrec input_id input_flags input_opcode input_rcode)
  ```

  <a id="worked-capi_d7c7020a8feffb51"></a>
  **Пример на LMX · `ares_dns_record_create`**

  Вызовем `ares_dns_record_create` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :net\dns\cares\ares_status_t net\dns\cares\ares_dns_record_create(dnsrec id flags opcode rcode)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [ares_dns_record.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-52)

  Источник: [ares_dns_record.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-575) · [Адаптер LMX: net.lm2:6929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6929) · [ares_dns_record.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-587) · [Адаптер LMX: net.lm2:6929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6929)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_d7c7020a8feffb51).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`dnsrec` — DNS record, который destroy освобождает вместе с принадлежащими ему данными.

- [`net\dns\ares_dns_record_destroy`](../../docs/core_catalog/bindings/net.lm2#L7071)

  Уничтожить object record DNS.

  **Форма вызова [`ares_dns_record_destroy`](../../docs/core_catalog/bindings/net.lm2#L7071):**

  ```lm2
  net\dns\cares\ares_dns_record_destroy(input_dnsrec)
  ```

  <a id="worked-capi_3a08efdb6d63d01c"></a>
  **Пример на LMX · `ares_dns_record_destroy`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      net\dns\cares\ares_dns_record_destroy(dnsrec)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `ares_dns_record_destroy`.

  **Реализация C:** [ares_dns_record.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-223)

  Источник: [ares_dns_record.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-593) · [Адаптер LMX: net.lm2:7066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7066) · [ares_dns_record.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-597) · [Адаптер LMX: net.lm2:7066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7066)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_3a08efdb6d63d01c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `dnsrec`, `id`, `dns_rr`, `key`, `opt` | Set_id меняет идентификатор сообщения dnsrec. Остальные setters выбирают поле key записи dns_rr; set_opt дополнительно выбирает ID опции opt. |
| `addr`, `val`, `len`, `val_len` | Addr/val — новое значение поля: адрес, строка, число либо двоичные данные. Len/val_len задаёт длину двоичных данных в байтах. |

- [`net\dns\ares_dns_record_set_id`](../../docs/core_catalog/bindings/net.lm2#L6434)

  Перезаписать идентификатор запроса DNS.

  **Результат:** ARES_TRUE в случае успеха, ARES_FALSE в случае ошибки использования.

  **Форма вызова [`ares_dns_record_set_id`](../../docs/core_catalog/bindings/net.lm2#L6434):**

  ```lm2
  net\dns\cares\ares_dns_record_set_id(input_dnsrec input_id)
  ```

  <a id="worked-capi_94a9d522015c7d62"></a>
  **Пример на LMX · `ares_dns_record_set_id`**

  Соберём входные данные для `ares_dns_record_set_id` в одном описании метода.

  ```lm2
  ReadAresDnsRecordSetId:
      dnsrec :@net\dns\cares\ares_dns_record_t
      id :ushort
      return: net\dns\cares\ares_bool_t
      run:
          return: net\dns\cares\ares_dns_record_set_id(dnsrec id)
  ```

  При вызове `run` получим значение типа `ares_bool_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [ares_dns_record.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-100)

  Источник: [ares_dns_record.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-607) · [Адаптер LMX: net.lm2:6425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6425) · [ares_dns_record.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-613) · [Адаптер LMX: net.lm2:6425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6425)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_94a9d522015c7d62).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_addr`](../../docs/core_catalog/bindings/net.lm2#L6515)

  Установите datatype адреса ipv4 для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_rr_set_addr`](../../docs/core_catalog/bindings/net.lm2#L6515):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_addr(input_dns_rr input_key input_addr)
  ```

  **Реализация C:** [ares_dns_record.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1105)

  Источник: [ares_dns_record.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-793) · [Адаптер LMX: net.lm2:6503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6503) · [ares_dns_record.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-801) · [Адаптер LMX: net.lm2:6503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6503)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_ea14c86843b97f38).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_addr6`](../../docs/core_catalog/bindings/net.lm2#L6498)

  Установите datatype адреса ipv6 для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR6.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_rr_set_addr6`](../../docs/core_catalog/bindings/net.lm2#L6498):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_addr6(input_dns_rr input_key input_addr)
  ```

  **Реализация C:** [ares_dns_record.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1123)

  Источник: [ares_dns_record.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-805) · [Адаптер LMX: net.lm2:6486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6486) · [ares_dns_record.h:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-814) · [Адаптер LMX: net.lm2:6486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6486)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_e8a43ab044c688a9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_bin`](../../docs/core_catalog/bindings/net.lm2#L6481)

  Установите двоичные данные (BIN или BINP) для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_BIN или ARES_DATATYPE_BINP.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_rr_set_bin`](../../docs/core_catalog/bindings/net.lm2#L6481):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_bin(input_dns_rr input_key input_val input_len)
  ```

  **Реализация C:** [ares_dns_record.c:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1242)

  Источник: [ares_dns_record.h:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-865) · [Адаптер LMX: net.lm2:6456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6456) · [ares_dns_record.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-874) · [Адаптер LMX: net.lm2:6456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6456)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_6ff1a0624ffafe35).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_opt`](../../docs/core_catalog/bindings/net.lm2#L6618)

  Установите опцию для RR.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_rr_set_opt`](../../docs/core_catalog/bindings/net.lm2#L6618):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_opt(input_dns_rr input_key input_opt input_val input_val_len)
  ```

  **Реализация C:** [ares_dns_record.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1424)

  Источник: [ares_dns_record.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-907) · [Адаптер LMX: net.lm2:6603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6603) · [ares_dns_record.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-916) · [Адаптер LMX: net.lm2:6603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6603)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_2f32d2f215d6b02f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_str`](../../docs/core_catalog/bindings/net.lm2#L6451)

  Установите строковые данные для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_STR или ARES_DATATYPE_NAME.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_rr_set_str`](../../docs/core_catalog/bindings/net.lm2#L6451):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_str(input_dns_rr input_key input_val)
  ```

  **Реализация C:** [ares_dns_record.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1314)

  Источник: [ares_dns_record.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-817) · [Адаптер LMX: net.lm2:6439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6439) · [ares_dns_record.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-825) · [Адаптер LMX: net.lm2:6439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6439)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_8c8b5e2d0478c77e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_u16`](../../docs/core_catalog/bindings/net.lm2#L6598)

  Установите 16-битное integer без знака для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_U16.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_rr_set_u16`](../../docs/core_catalog/bindings/net.lm2#L6598):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_u16(input_dns_rr input_key input_val)
  ```

  **Реализация C:** [ares_dns_record.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1160)

  Источник: [ares_dns_record.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-841) · [Адаптер LMX: net.lm2:6586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6586) · [ares_dns_record.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-849) · [Адаптер LMX: net.lm2:6586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6586)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_f1f3015036ab5d79).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_u32`](../../docs/core_catalog/bindings/net.lm2#L6566)

  Установите 32-битное integer без знака для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_U32.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_rr_set_u32`](../../docs/core_catalog/bindings/net.lm2#L6566):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_u32(input_dns_rr input_key input_val)
  ```

  **Реализация C:** [ares_dns_record.c:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1178)

  Источник: [ares_dns_record.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-853) · [Адаптер LMX: net.lm2:6554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6554) · [ares_dns_record.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-861) · [Адаптер LMX: net.lm2:6554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6554)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_1d710394ee00f7a6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dns_rr_set_u8`](../../docs/core_catalog/bindings/net.lm2#L6549)

  Установите 8-битное integer без знака для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_U8.

  **Результат:** ARES_SUCCESS об успехе

  **Форма вызова [`ares_dns_rr_set_u8`](../../docs/core_catalog/bindings/net.lm2#L6549):**

  ```lm2
  net\dns\cares\ares_dns_rr_set_u8(input_dns_rr input_key input_val)
  ```

  **Реализация C:** [ares_dns_record.c:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1142)

  Источник: [ares_dns_record.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-829) · [Адаптер LMX: net.lm2:6537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6537) · [ares_dns_record.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-837) · [Адаптер LMX: net.lm2:6537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6537)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_394d3770ab292d20).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

<a id="purpose-addresses"></a>
## Адреса и имена

Преобразования отделяют строковое имя, числовой адрес и их структурное представление.

| Аргументы | Назначение и применение |
| --- | --- |
| `encoded`, `abuf`, `alen`, `s`, `enclen` | Encoded указывает имя/строку внутри DNS-пакета abuf длиной alen байтов. Expand возвращает выделенную строку через s; enclen получает число занятых байтов исходного кодирования. |
| `af`, `src`, `dst`, `size` | Ntop читает двоичный src и пишет текст в dst ёмкостью size байтов. Pton читает текст src и пишет двоичный dst; af выбирает IPv4/IPv6. |
| `host`, `ai` | Объект hostent или addrinfo, освобождаемый соответствующей функцией. |

- [`net\dns\ares_expand_name`](../../docs/core_catalog/bindings/net.lm2#L5888)

  **Форма вызова [`ares_expand_name`](../../docs/core_catalog/bindings/net.lm2#L5888):**

  ```lm2
  net\dns\cares\ares_expand_name(input_encoded input_abuf input_alen input_s input_enclen)
  ```

  **Реализация C:** [ares_expand_name.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_expand_name.c&lang=ru#line-84)

  Источник: [ares.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-973) · [Адаптер LMX: net.lm2:5875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5875)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_cdc4f4f22f9795a8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_expand_string`](../../docs/core_catalog/bindings/net.lm2#L5906)

  **Форма вызова [`ares_expand_string`](../../docs/core_catalog/bindings/net.lm2#L5906):**

  ```lm2
  net\dns\cares\ares_expand_string(input_encoded input_abuf input_alen input_s input_enclen)
  ```

  **Реализация C:** [ares_expand_string.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_expand_string.c&lang=ru#line-93)

  Источник: [ares.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-977) · [Адаптер LMX: net.lm2:5893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5893)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_c486dcf8191f6586).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_free_hostent`](../../docs/core_catalog/bindings/net.lm2#L7251)

  **Форма вызова [`ares_free_hostent`](../../docs/core_catalog/bindings/net.lm2#L7251):**

  ```lm2
  net\dns\cares\ares_free_hostent(input_host)
  ```

  **Реализация C:** [ares_free_hostent.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_free_hostent.c&lang=ru#line-33)

  Источник: [ares.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1147) · [Адаптер LMX: net.lm2:7247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7247)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_68fdf2dc52c98222).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L7232)

  **Форма вызова [`ares_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L7232):**

  ```lm2
  net\dns\cares\ares_freeaddrinfo(input_ai)
  ```

  **Реализация C:** [ares_freeaddrinfo.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_freeaddrinfo.c&lang=ru#line-57)

  Источник: [ares.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-556) · [Адаптер LMX: net.lm2:7228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7228)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_5f018e78b7c0d450).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L5978)

  char * inet_ntop(af, src, dst, size) преобразует адрес сетевого format в format представления.

  **Результат:** pointer на адрес format представления («dst») или NULL (см. номер ошибки).
  автор:
  Пол Викси, 1996.

  **Форма вызова [`ares_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L5978):**

  ```lm2
  net\dns\cares\ares_inet_ntop(input_af input_src input_dst input_size)
  ```

  <a id="worked-capi_2a1d5121729b5dcd"></a>
  **Пример на LMX · `ares_inet_ntop`**

  Сохраним адрес, возвращённый `ares_inet_ntop`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char net\dns\cares\ares_inet_ntop(af src dst size)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [inet_ntop.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_ntop.c&lang=ru#line-64)

  Источник: [inet_ntop.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_ntop.c&lang=ru#line-56) · [ares.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1199) · [Адаптер LMX: net.lm2:5965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5965)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_2a1d5121729b5dcd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L5960)

  int inet_pton(af, src, dst) преобразует адрес (не сеть) из представления в сетевой format, например POSIX inet_pton(). Длина префикса "/bits" обозначает префикс, а не адрес (RFC 4291 раздел 2.3 по сравнению с текстовыми формами адреса из раздела 2.2), и отклоняется; В случае успеха dst всегда записывается полностью (4 byte для AF_INET, 16 byte для AF_INET6). Для сети с длиной префикса используйте ares_inet_net_pton().

  **Результат:** 1 в случае успеха, 0, если src не является допустимым адресом для af (как это делает POSIX
  inet_pton()  для любого неразбираемого ввода), или -1 с errno, установленным в EAFNOSUPPORT, если af не поддерживается.

  **Форма вызова [`ares_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L5960):**

  ```lm2
  net\dns\cares\ares_inet_pton(input_af input_src input_dst)
  ```

  **Реализация C:** [inet_net_pton.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_net_pton.c&lang=ru#line-443)

  Источник: [inet_net_pton.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_net_pton.c&lang=ru#line-429) · [ares.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1202) · [Адаптер LMX: net.lm2:5946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5946)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_fff5ee4c01044ed1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

<a id="example-capi_fff5ee4c01044ed1"></a>
### Пример на LMX · `ares_inet_pton`

Получим из системы константу `AF_INET` для IPv4. Передадим строку C `127.0.0.1` и буфер на четыре байта.

```lm2
ParseLoopback:
    family :int
    const: address :@char
    bytes :@
    return: int
    run:
        return: net\dns\cares\ares_inet_pton(family address bytes)
```

При результате 1 буфер содержит байты `[127, 0, 0, 1]` в сетевом порядке.

[`ares_inet_pton`](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_fff5ee4c01044ed1) · [Исходные данные](../../docs/core_catalog/bindings/network_extra_cares.help.lm2#L63) · [Проверка вызова](../../docs/core_catalog/bindings/network_extra_cares.help.lm2#L102)

**Практические примеры**

- [Собрать и разобрать DNS-вопрос без сети](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#scenario-more_systems_cares_dns_packet)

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

- [`net\dns\ares_cancel`](../../docs/core_catalog/bindings/net.lm2#L7051)

  ares_cancel() отменяет все текущие запросы/решения, которые могут происходить на данном канале. Он не убивает канал, используйте для этого ares_destroy().

  **Форма вызова [`ares_cancel`](../../docs/core_catalog/bindings/net.lm2#L7051):**

  ```lm2
  net\dns\cares\ares_cancel(input_channel)
  ```

  **Реализация C:** [ares_cancel.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_cancel.c&lang=ru#line-34)

  Источник: [ares_cancel.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_cancel.c&lang=ru#line-29) · [ares.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-513) · [Адаптер LMX: net.lm2:7045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7045)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_83856ee6421bfdc5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_dup`](../../docs/core_catalog/bindings/net.lm2#L6909)

  ares_dup() дублирует handle канала со всеми его параметрами и возвращает новый handle канала.

  **Форма вызова [`ares_dup`](../../docs/core_catalog/bindings/net.lm2#L6909):**

  ```lm2
  net\dns\cares\ares_dup(input_dest input_src)
  ```

  **Реализация C:** [ares_init.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-473)

  Источник: [ares_init.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-471) · [ares.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-507) · [Адаптер LMX: net.lm2:6901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6901)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_15b5ce8c9d6d8513).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_fds`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_a0a0c8239d43796e)

  **Форма вызова `ares_fds`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_fds.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_fds.c&lang=ru#line-30)

  Источник: [ares.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-906) · [Описание LMX: network_extra_cares.lmx:188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-188)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_a0a0c8239d43796e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_process`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_86dbe5150ff40109)

  На проводе произошло что-то интересное, или произошел timeout. Посмотрите, что происходит, и отреагируйте соответствующим образом.

  **Форма вызова `ares_process`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_process.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=ru#line-409)

  Источник: [ares_process.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=ru#line-406) · [ares.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-918) · [Описание LMX: network_extra_cares.lmx:229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-229)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_86dbe5150ff40109).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_process_fd`](../../docs/core_catalog/bindings/net.lm2#L6046)

  **Форма вызова [`ares_process_fd`](../../docs/core_catalog/bindings/net.lm2#L6046):**

  ```lm2
  net\dns\cares\ares_process_fd(input_channel input_read_fd input_write_fd)
  ```

  **Реализация C:** [ares_process.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=ru#line-342)

  Источник: [ares.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-961) · [Адаптер LMX: net.lm2:6039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6039)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_3a37d80311d6830f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_process_fds`](../../docs/core_catalog/bindings/net.lm2#L6257)

  Обработка событий для нескольких file descriptor на основе mask событий, связанной с каждым file descriptor. Рекомендуется вызывать ares_process_fd() несколько раз, поскольку это приведет к срабатыванию дополнительной логики, такой как обработка timeout при каждом вызове.

  **Результат:** ARES_ENOMEM при нехватке memory, ARES_EFORMERR при неправильном использовании, в противном случае ARES_SUCCESS

  **Форма вызова [`ares_process_fds`](../../docs/core_catalog/bindings/net.lm2#L6257):**

  ```lm2
  net\dns\cares\ares_process_fds(input_channel input_events input_nevents input_flags)
  ```

  **Реализация C:** [ares_process.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=ru#line-326)

  Источник: [ares.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-943) · [Адаптер LMX: net.lm2:6240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6240) · [ares.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-957) · [Адаптер LMX: net.lm2:6240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6240)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_b34497ee63110d14).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_process_pending_write`](../../docs/core_catalog/bindings/net.lm2#L7061)

  **Форма вызова [`ares_process_pending_write`](../../docs/core_catalog/bindings/net.lm2#L7061):**

  ```lm2
  net\dns\cares\ares_process_pending_write(input_channel)
  ```

  **Реализация C:** [ares_process.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=ru#line-483)

  Источник: [ares.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-546) · [Адаптер LMX: net.lm2:7045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7045)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_43e22a64386cf964).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_queue_active_queries`](../../docs/core_catalog/bindings/net.lm2#L7093)

  Получите общее количество активных запросов, ожидающих ответов от серверов. Некоторые запросы c-ares могут порождать несколько запросов, например ares_getaddrinfo() при использовании AF_UNSPEC, что будет отражено в этом числе.

  **Результат:** Количество активных запросов к серверам

  **Форма вызова [`ares_queue_active_queries`](../../docs/core_catalog/bindings/net.lm2#L7093):**

  ```lm2
  net\dns\cares\ares_queue_active_queries(input_channel)
  ```

  **Реализация C:** [ares_send.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=ru#line-356)

  Источник: [ares.h:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1224) · [Адаптер LMX: net.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7085) · [ares.h:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1231) · [Адаптер LMX: net.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7085)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_699c3c3096d1aba2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_queue_wait_empty`](../../docs/core_catalog/bindings/net.lm2#L6194)

  Блокировать до тех пор, пока не будет получено уведомление о том, что в queue больше нет запросов или пока не истечет указанное timeout.

  **Результат:** ARES_ENOTIMP, если не реализована поддержка потоков, ARES_ETIMEOUT, если истекает запрошенный timeout, ARES_SUCCESS, когда queue пуста.

  **Форма вызова [`ares_queue_wait_empty`](../../docs/core_catalog/bindings/net.lm2#L6194):**

  ```lm2
  net\dns\cares\ares_queue_wait_empty(input_channel input_timeout_ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Должно быть, уже не удерживается lock канала, только публичная function.

  </details>

  **Реализация C:** [ares_threads.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=ru#line-551)

  Источник: [ares_threads.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=ru#line-550) · [ares.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1211) · [Адаптер LMX: net.lm2:6184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6184)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_71af72266a23225e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_save_options`](../../docs/core_catalog/bindings/net.lm2#L6633)

  **Форма вызова [`ares_save_options`](../../docs/core_catalog/bindings/net.lm2#L6633):**

  ```lm2
  net\dns\cares\ares_save_options(input_channel input_options input_optmask)
  ```

  **Реализация C:** [ares_options.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_options.c&lang=ru#line-249)

  Источник: [ares.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-502) · [Адаптер LMX: net.lm2:6623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6623)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_7ebe9fafc20a6270).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_strerror`](../../docs/core_catalog/bindings/net.lm2#L5791)

  **Форма вызова [`ares_strerror`](../../docs/core_catalog/bindings/net.lm2#L5791):**

  ```lm2
  net\dns\cares\ares_strerror(input_code)
  ```

  **Реализация C:** [ares_strerror.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_strerror.c&lang=ru#line-30)

  Источник: [ares.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1151) · [Адаптер LMX: net.lm2:5786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5786)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_62a605ecb60b1bde).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_threadsafety`](../../docs/core_catalog/bindings/net.lm2#L6981)

  Была ли библиотека c-ares построена с потокобезопасностью.

  **Результат:** ARES_TRUE, если он создан с потокобезопасностью, ARES_FALSE, если нет.

  **Форма вызова [`ares_threadsafety`](../../docs/core_catalog/bindings/net.lm2#L6981):**

  ```lm2
  net\dns\cares\ares_threadsafety()
  ```

  <a id="worked-capi_a168d376a044b0de"></a>
  **Пример на LMX · `ares_threadsafety`**

  Соберём входные данные для `ares_threadsafety` в одном описании метода.

  ```lm2
  ReadAresThreadsafety:
      return: net\dns\cares\ares_bool_t
      run:
          return: net\dns\cares\ares_threadsafety()
  ```

  При вызове `run` получим значение типа `ares_bool_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C — варианты исходников:** [ares_threads.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=ru#line-415) · [ares_threads.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=ru#line-497)

  Источник: [ares.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1204) · [Адаптер LMX: net.lm2:6974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6974) · [ares.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1208) · [Адаптер LMX: net.lm2:6974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6974)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_a168d376a044b0de).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_timeout`](../../docs/core_catalog/bindings/net.lm2#L6646)

  **Форма вызова [`ares_timeout`](../../docs/core_catalog/bindings/net.lm2#L6646):**

  ```lm2
  net\dns\cares\ares_timeout(input_channel input_maxtv input_tv)
  ```

  **Реализация C:** [ares_timeout.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_timeout.c&lang=ru#line-146)

  Источник: [ares.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-914) · [Адаптер LMX: net.lm2:6638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6638)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_aba9e7c6d99a1a4c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`channel`, `options`, `dataptr`, `str` — Destroy освобождает channel, destroy_options — сохранённые options. Free_data/free_string освобождает результат c-ares соответствующего вида через dataptr/str. Library_cleanup аргументов не принимает.

- [`net\dns\ares_destroy`](../../docs/core_catalog/bindings/net.lm2#L7056)

  **Форма вызова [`ares_destroy`](../../docs/core_catalog/bindings/net.lm2#L7056):**

  ```lm2
  net\dns\cares\ares_destroy(input_channel)
  ```

  <a id="worked-capi_792ff55d21c6ae27"></a>
  **Пример на LMX · `ares_destroy`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      net\dns\cares\ares_destroy(channel)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `ares_destroy`.

  **Реализация C:** [ares_destroy.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_destroy.c&lang=ru#line-32)

  Источник: [ares.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-511) · [Адаптер LMX: net.lm2:7045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7045)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_792ff55d21c6ae27).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_destroy_options`](../../docs/core_catalog/bindings/net.lm2#L7242)

  **Форма вызова [`ares_destroy_options`](../../docs/core_catalog/bindings/net.lm2#L7242):**

  ```lm2
  net\dns\cares\ares_destroy_options(input_options)
  ```

  **Реализация C:** [ares_options.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_options.c&lang=ru#line-37)

  Источник: [ares.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-505) · [Адаптер LMX: net.lm2:7237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7237)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_091731932eef1916).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_free_data`](../../docs/core_catalog/bindings/net.lm2#L7014)

  * ares_free_data() — внешняя function API. * * Эта function должна использоваться приложением для освобождения memory данных, * которая была выделена внутри некоторой function c-ares и для которой pointer * уже был возвращен вызывающему приложению. Список * function c-ares, возвращающих pointer, которые необходимо освободить с помощью этой * function: * * ares_get_servers() * ares_parse_srv_reply() * ares_parse_txt_reply()

  **Форма вызова [`ares_free_data`](../../docs/core_catalog/bindings/net.lm2#L7014):**

  ```lm2
  net\dns\cares\ares_free_data(input_dataptr)
  ```

  **Реализация C:** [ares_data.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_data.c&lang=ru#line-46)

  Источник: [ares_data.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_data.c&lang=ru#line-32) · [ares.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1149) · [Адаптер LMX: net.lm2:7006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7006)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_b1064b31d55f5f3a).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_free_string`](../../docs/core_catalog/bindings/net.lm2#L7022)

  **Форма вызова [`ares_free_string`](../../docs/core_catalog/bindings/net.lm2#L7022):**

  ```lm2
  net\dns\cares\ares_free_string(input_str)
  ```

  **Реализация C:** [ares_free_string.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_free_string.c&lang=ru#line-30)

  Источник: [ares.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1145) · [Адаптер LMX: net.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7018)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_c49114d93684ea26).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_cleanup`](../../docs/core_catalog/bindings/net.lm2#L7001)

  **Форма вызова [`ares_library_cleanup`](../../docs/core_catalog/bindings/net.lm2#L7001):**

  ```lm2
  net\dns\cares\ares_library_cleanup()
  ```

  **Реализация C:** [ares_library_init.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=ru#line-158)

  Источник: [ares.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-491) · [Адаптер LMX: net.lm2:6997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6997)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_d80d92fb038d9e2e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `channel`, `servers` | Channel — resolver, чьи DNS-серверы запрашиваются. Servers получает выделенный список адресов; get_servers_csv возвращает строку результатом. |
| `socks`, `numsocks`, `version` | Getsock заполняет массив socks ёмкостью numsocks элементов и возвращает маску готовности для ожидания. Version получает числовой номер версии; результат version — её строка. |

- [`net\dns\ares_get_servers`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_3a76d772a579a006)

  **Форма вызова `ares_get_servers`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_update_servers.c:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1153)

  Источник: [ares.h:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1191) · [Описание LMX: network_extra_cares.lmx:193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_3a76d772a579a006).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_get_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L7081)

  **Форма вызова [`ares_get_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L7081):**

  ```lm2
  net\dns\cares\ares_get_servers_csv(input_channel)
  ```

  **Реализация C:** [ares_update_servers.c:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1358)

  Источник: [ares.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1189) · [Адаптер LMX: net.lm2:7076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7076)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_d9e2d1f368565667).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_get_servers_ports`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_de6cfc047109d74b)

  **Форма вызова `ares_get_servers_ports`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_update_servers.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1208)

  Источник: [ares.h:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1196) · [Описание LMX: network_extra_cares.lmx:195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-195)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_de6cfc047109d74b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_getsock`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_288ca4cd988aecea)

  **Форма вызова `ares_getsock`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_getsock.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_getsock.c&lang=ru#line-29)

  Источник: [ares.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-911) · [Описание LMX: network_extra_cares.lmx:201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-201)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_288ca4cd988aecea).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_version`](../../docs/core_catalog/bindings/net.lm2#L7223)

  **Форма вызова [`ares_version`](../../docs/core_catalog/bindings/net.lm2#L7223):**

  ```lm2
  net\dns\cares\ares_version(input_version)
  ```

  <a id="worked-capi_c3ac82fe01cec1dd"></a>
  **Пример на LMX · `ares_version`**

  Сохраним адрес, возвращённый `ares_version`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char net\dns\cares\ares_version(version)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [ares_version.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_version.c&lang=ru#line-29)

  Источник: [ares.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-493) · [Адаптер LMX: net.lm2:7218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7218)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_c3ac82fe01cec1dd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `channelptr`, `options`, `optmask`, `channel`, `flags` | Init возвращает новый resolver через channelptr; options задаёт настройки, выбранные optmask. Reinit обновляет channel. Flags выбирает глобальную инициализацию библиотеки. |
| `connectivity_manager`, `jvm`, `amalloc`, `afree`, `arealloc` | Connectivity_manager и jvm подключают системное разрешение имён Android. Amalloc/afree/arealloc заменяют функции управления памятью. |

- [`net\dns\ares_init`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_59e2ba490163eff2)

  Из бионических источников

  **Форма вызова `ares_init`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_init.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-67)

  Источник: [ares_init.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-51) · [ares.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-495) · [Описание LMX: network_extra_cares.lmx:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_59e2ba490163eff2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_init_options`](../../docs/core_catalog/bindings/net.lm2#L6924)

  **Форма вызова [`ares_init_options`](../../docs/core_catalog/bindings/net.lm2#L6924):**

  ```lm2
  net\dns\cares\ares_init_options(input_channelptr input_options input_optmask)
  ```

  **Реализация C:** [ares_init.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-256)

  Источник: [ares.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-498) · [Адаптер LMX: net.lm2:6914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6914)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_991c18a082ed5e40).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_android_initialized`](../../docs/core_catalog/bindings/net.lm2#L6989)

  **Форма вызова [`ares_library_android_initialized`](../../docs/core_catalog/bindings/net.lm2#L6989):**

  ```lm2
  net\dns\cares\ares_library_android_initialized()
  ```

  **Реализация C:** [ares_android.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=ru#line-234)

  Источник: [ares.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-483) · [Адаптер LMX: net.lm2:6984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6984)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_e8addecd50cc7713).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_init`](../../docs/core_catalog/bindings/net.lm2#L5800)

  **Форма вызова [`ares_library_init`](../../docs/core_catalog/bindings/net.lm2#L5800):**

  ```lm2
  net\dns\cares\ares_library_init(input_flags)
  ```

  <a id="worked-capi_3a55036aae11e3df"></a>
  **Пример на LMX · `ares_library_init`**

  Сверим ответ `ares_library_init` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := net\dns\cares\ares_library_init(flags), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [ares_library_init.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=ru#line-128)

  Источник: [ares.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-473) · [Адаптер LMX: net.lm2:5795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5795)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_3a55036aae11e3df).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

  <a id="scenario-more_systems_cares_dns_packet"></a>
  **Собрать и разобрать DNS-вопрос без сети**

  Создадим DNS-вопрос типа A для sensor.local с идентификатором 0x1234. Тип A запрашивает IPv4-адрес; запись в буфер не отправляет пакет.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/network_extra_cares.lm2"

  MoreSystemsCaresDnsPacket:
      return: int
      run:
          Standard\assert(net\dns\cares\ares_library_init(CaresNative\ARES_LIB_INIT_ALL()) = CaresNative\ARES_SUCCESS())
          @net\dns\cares\ares_dns_record_t:
              query := 0
              parsed := 0
          Standard\assert(net\dns\cares\ares_dns_record_create(@query 0x1234 CaresNative\ARES_FLAG_RD() CaresNative\ARES_OPCODE_QUERY() CaresNative\ARES_RCODE_NOERROR()) = CaresNative\ARES_SUCCESS())
          Standard\assert(net\dns\cares\ares_dns_record_query_add(query "sensor.local" CaresNative\ARES_REC_TYPE_A() CaresNative\ARES_CLASS_IN()) = CaresNative\ARES_SUCCESS())
          wire :@uchar 0
          size :size_t 0
          Standard\assert(net\dns\cares\ares_dns_write(query @wire @size) = CaresNative\ARES_SUCCESS() && size > 12)
          Standard\assert(net\dns\cares\ares_dns_parse(wire size 0 @parsed) = CaresNative\ARES_SUCCESS())
          Standard\assert(net\dns\cares\ares_dns_record_get_id(parsed) = 0x1234 && net\dns\cares\ares_dns_record_query_cnt(parsed) = 1)
          name :@char 0
          type :net\dns\cares\ares_dns_rec_type_t
          category :net\dns\cares\ares_dns_class_t
          Standard\assert(net\dns\cares\ares_dns_record_query_get(parsed 0 @name @type @category) = CaresNative\ARES_SUCCESS())
          Standard\assert(Standard\strcmp(name "sensor.local") = 0 && type = CaresNative\ARES_REC_TYPE_A() && category = CaresNative\ARES_CLASS_IN())
          net\dns\cares\ares_dns_record_destroy(parsed)
          net\dns\cares\ares_free_string(wire)
          net\dns\cares\ares_dns_record_destroy(query)
          net\dns\cares\ares_library_cleanup()
          Standard\puts("DNS: sensor.local A IN, ID = 0x1234")
          return: 0
  ```

  После разбора сохраняются идентификатор, имя, тип и класс IN. Оба объекта сообщения и выделенный буфер освобождаются отдельно.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cares_dns_packet.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cares_dns_packet.lm3&lang=ru&ref=main#line-1)

- [`net\dns\ares_library_init_android`](../../docs/core_catalog/bindings/net.lm2#L5810)

  **Форма вызова [`ares_library_init_android`](../../docs/core_catalog/bindings/net.lm2#L5810):**

  ```lm2
  net\dns\cares\ares_library_init_android(input_connectivity_manager)
  ```

  **Реализация C:** [ares_android.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=ru#line-107)

  Источник: [ares.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-482) · [Адаптер LMX: net.lm2:5805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5805)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_6baf33201308c6cb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_init_jvm`](../../docs/core_catalog/bindings/net.lm2#L7031)

  **Форма вызова [`ares_library_init_jvm`](../../docs/core_catalog/bindings/net.lm2#L7031):**

  ```lm2
  net\dns\cares\ares_library_init_jvm(input_jvm)
  ```

  **Реализация C:** [ares_android.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=ru#line-102)

  Источник: [ares.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-481) · [Адаптер LMX: net.lm2:7027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7027)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_698a5eec775b2fb5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_init_mem`](../../docs/core_catalog/bindings/net.lm2#L5941)

  **Форма вызова [`ares_library_init_mem`](../../docs/core_catalog/bindings/net.lm2#L5941):**

  ```lm2
  net\dns\cares\ares_library_init_mem(input_flags input_amalloc input_afree input_arealloc)
  ```

  **Реализация C:** [ares_library_init.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=ru#line-142)

  Источник: [ares.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-475) · [Адаптер LMX: net.lm2:5930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5930)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_fc92568cc42f1100).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_library_initialized`](../../docs/core_catalog/bindings/net.lm2#L6994)

  **Форма вызова [`ares_library_initialized`](../../docs/core_catalog/bindings/net.lm2#L6994):**

  ```lm2
  net\dns\cares\ares_library_initialized()
  ```

  **Реализация C:** [ares_library_init.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=ru#line-179)

  Источник: [ares.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-489) · [Адаптер LMX: net.lm2:6984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6984)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_cd8b686efdaccac9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_reinit`](../../docs/core_catalog/bindings/net.lm2#L7041)

  **Форма вызова [`ares_reinit`](../../docs/core_catalog/bindings/net.lm2#L7041):**

  ```lm2
  net\dns\cares\ares_reinit(input_channel)
  ```

  **Реализация C:** [ares_init.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-425)

  Источник: [ares.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-509) · [Адаптер LMX: net.lm2:7036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7036)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_741974da32c24070).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `channel`, `local_dev_name`, `local_ip`, `local_ip6` | Channel — настраиваемый resolver. Local_dev_name выбирает сетевой интерфейс; local_ip/local_ip6 задаёт локальный IPv4/IPv6-адрес для его сокетов. |
| `servers`, `sortstr` | Servers задаёт DNS-серверы списком адресов либо CSV-строкой. Sortstr описывает порядок сортировки полученных адресов по сетям. |
| `callback`, `user_data`, `funcs` | Callback с user_data обрабатывает создание/настройку сокетов, изменение состояния сервера либо ожидание записи — по выбранному setter. Funcs задаёт набор функций сокетов с тем же user_data. |

- [`net\dns\ares_set_local_dev`](../../docs/core_catalog/bindings/net.lm2#L6058)

  local_dev_name должен заканчиваться нулем.

  **Форма вызова [`ares_set_local_dev`](../../docs/core_catalog/bindings/net.lm2#L6058):**

  ```lm2
  net\dns\cares\ares_set_local_dev(input_channel input_local_dev_name)
  ```

  **Реализация C:** [ares_init.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-596)

  Источник: [ares_init.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-595) · [ares.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-526) · [Адаптер LMX: net.lm2:6051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6051)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_14f8ddbc0fe0c1be).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_local_ip4`](../../docs/core_catalog/bindings/net.lm2#L6309)

  Следующие 3 настраивают локальную binding для исходящего соединения socket. Используйте их для указания источника IP и/или сетевого устройства в многосетевых системах.

  **Форма вызова [`ares_set_local_ip4`](../../docs/core_catalog/bindings/net.lm2#L6309):**

  ```lm2
  net\dns\cares\ares_set_local_ip4(input_channel input_local_ip)
  ```

  **Реализация C:** [ares_init.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-574)

  Источник: [ares.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-515) · [Адаптер LMX: net.lm2:6301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6301) · [ares.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-519) · [Адаптер LMX: net.lm2:6301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6301)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_c5996966a624fd1e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_local_ip6`](../../docs/core_catalog/bindings/net.lm2#L6160)

  local_ip6 должен иметь длину 16 byte.

  **Форма вызова [`ares_set_local_ip6`](../../docs/core_catalog/bindings/net.lm2#L6160):**

  ```lm2
  net\dns\cares\ares_set_local_ip6(input_channel input_local_ip6)
  ```

  **Реализация C:** [ares_init.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-585)

  Источник: [ares_init.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-584) · [ares.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-522) · [Адаптер LMX: net.lm2:6153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6153)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_5a81d39361521666).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_pending_write_cb`](../../docs/core_catalog/bindings/net.lm2#L5992)

  **Форма вызова [`ares_set_pending_write_cb`](../../docs/core_catalog/bindings/net.lm2#L5992):**

  ```lm2
  net\dns\cares\ares_set_pending_write_cb(input_channel input_callback input_user_data)
  ```

  **Реализация C:** [ares_socket.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=ru#line-445)

  Источник: [ares.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-542) · [Адаптер LMX: net.lm2:5983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5983)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_95ed920f8fd47384).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_server_state_callback`](../../docs/core_catalog/bindings/net.lm2#L6006)

  **Форма вызова [`ares_set_server_state_callback`](../../docs/core_catalog/bindings/net.lm2#L6006):**

  ```lm2
  net\dns\cares\ares_set_server_state_callback(input_channel input_callback input_user_data)
  ```

  **Реализация C:** [ares_update_servers.c:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1398)

  Источник: [ares.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-538) · [Адаптер LMX: net.lm2:5997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5997)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_b75362b8fd7ff0dd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_servers`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_b1ad1ac624ed6bd5)

  **Форма вызова `ares_set_servers`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_update_servers.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1265)

  Источник: [ares.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1176) · [Описание LMX: network_extra_cares.lmx:249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-249)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_b1ad1ac624ed6bd5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L6070)

  format входящей string: хост[:порт][,хост[:порт]]...

  **Форма вызова [`ares_set_servers_csv`](../../docs/core_catalog/bindings/net.lm2#L6070):**

  ```lm2
  net\dns\cares\ares_set_servers_csv(input_channel input_servers)
  ```

  <a id="worked-capi_715108815d0e7412"></a>
  **Пример на LMX · `ares_set_servers_csv`**

  Сверим ответ `ares_set_servers_csv` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := net\dns\cares\ares_set_servers_csv(channel servers)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Мы все равно продолжим и будем чтить порты

  </details>

  **Реализация C:** [ares_update_servers.c:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1348)

  Источник: [ares_update_servers.c:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1347) · [ares.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1184) · [Адаптер LMX: net.lm2:6062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6062)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_715108815d0e7412).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_servers_ports`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_9e7d233b6a4276af)

  **Форма вызова `ares_set_servers_ports`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_update_servers.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1289)

  Источник: [ares.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1181) · [Описание LMX: network_extra_cares.lmx:251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-251)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_9e7d233b6a4276af).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_servers_ports_csv`](../../docs/core_catalog/bindings/net.lm2#L6076)

  **Форма вызова [`ares_set_servers_ports_csv`](../../docs/core_catalog/bindings/net.lm2#L6076):**

  ```lm2
  net\dns\cares\ares_set_servers_ports_csv(input_channel input_servers)
  ```

  **Реализация C:** [ares_update_servers.c:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1353)

  Источник: [ares.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1187) · [Адаптер LMX: net.lm2:6062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6062)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_25b6328d8178cc30).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_socket_callback`](../../docs/core_catalog/bindings/net.lm2#L6034)

  **Форма вызова [`ares_set_socket_callback`](../../docs/core_catalog/bindings/net.lm2#L6034):**

  ```lm2
  net\dns\cares\ares_set_socket_callback(input_channel input_callback input_user_data)
  ```

  **Реализация C:** [ares_socket.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=ru#line-424)

  Источник: [ares.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-530) · [Адаптер LMX: net.lm2:6025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6025)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_8fdfc5ebc0e98255).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_socket_configure_callback`](../../docs/core_catalog/bindings/net.lm2#L6020)

  **Форма вызова [`ares_set_socket_configure_callback`](../../docs/core_catalog/bindings/net.lm2#L6020):**

  ```lm2
  net\dns\cares\ares_set_socket_configure_callback(input_channel input_callback input_user_data)
  ```

  **Реализация C:** [ares_socket.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=ru#line-434)

  Источник: [ares.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-534) · [Адаптер LMX: net.lm2:6011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6011)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_e8f5e9ed10e6718d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_socket_functions`](../../docs/core_catalog/bindings/help/network_extra_cares.md#method-capi_6d43c933f0fe6dc6)

  **Форма вызова `ares_set_socket_functions`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [ares_set_socket_functions.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_set_socket_functions.c&lang=ru#line-579)

  Источник: [ares.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-579) · [Описание LMX: network_extra_cares.lmx:255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-255)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_6d43c933f0fe6dc6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_socket_functions_ex`](../../docs/core_catalog/bindings/net.lm2#L6276)

  Переопределите собственные function socket для OS с помощью предоставленного набора. Можно указать дополнительный преобразователь пользовательских данных, который будет передаваться в каждый зарегистрированный callback. Заменяет ares_set_socket_functions().

  **Результат:** ARES_SUCCESS в случае успеха или другой error code, например ARES_EFORMERR, в случае неправильного использования.

  **Форма вызова [`ares_set_socket_functions_ex`](../../docs/core_catalog/bindings/net.lm2#L6276):**

  ```lm2
  net\dns\cares\ares_set_socket_functions_ex(input_channel input_funcs input_user_data)
  ```

  **Реализация C:** [ares_set_socket_functions.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_set_socket_functions.c&lang=ru#line-89)

  Источник: [ares.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-805) · [Адаптер LMX: net.lm2:6262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6262) · [ares.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-819) · [Адаптер LMX: net.lm2:6262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6262)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_8ed3763acd42b9f5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

- [`net\dns\ares_set_sortlist`](../../docs/core_catalog/bindings/net.lm2#L6087)

  **Форма вызова [`ares_set_sortlist`](../../docs/core_catalog/bindings/net.lm2#L6087):**

  ```lm2
  net\dns\cares\ares_set_sortlist(input_channel input_sortstr)
  ```

  **Реализация C:** [ares_init.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-609)

  Источник: [ares.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-548) · [Адаптер LMX: net.lm2:6080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6080)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_cares.ru.md#method-capi_2d16246768afc03b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

[Все группы операторов](../operators.ru.md)
