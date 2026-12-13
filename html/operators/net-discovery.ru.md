# Обнаружение сетевых служб

Обнаружение сетевых служб — библиотека mdns.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\discovery`.

Обнаружение сервисов использует DNS-записи в локальном обмене. Приложение формирует запрос или объявление, отправляет его через сокет и разбирает найденные записи; имя сервиса, адрес и порт задают разные части результата.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| mdns | [Справка](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L4492) | Поиск служб в локальной сети и обработка пакетов Multicast DNS. |

## Содержание

- [Записи и пакеты](#purpose-records)
- [Соединения, события и параметры](#purpose-events)

<a id="purpose-records"></a>
## Записи и пакеты

Пакет содержит DNS-записи определённых типов; чтение и запись сохраняют их поля и длины.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `sock`, `address`, `address_size`, `from`, `addrlen`, `addr` | Sock — сокет обмена. Address/address_size задают получателя unicast; from/addrlen — входной адрес отправителя при разборе пакета. Parse_a/aaaa записывает адрес в addr. |
| `buffer`, `data`, `size`, `capacity`, `offset`, `length`, `strbuffer` | Buffer содержит пакет; data у add_* указывает текущую позицию записи. Size/offset/length ограничивают входной участок в байтах. Strbuffer принимает разобранное имя; его capacity измеряется в байтах. |
| `records`, `record_count` | В add_txt records — входной массив записей, record_count — его число элементов. В parse_txt records — выходной массив, capacity — ёмкость в записях. В records_parse records задаёт число записей для разбора. |
| `record_type`, `type`, `name`, `name_length`, `record`, `rclass`, `ttl`, `query_id` | Имя, тип и class описывают вопрос или запись; длина имени задаётся в байтах, ttl — в секундах. Query_id связывает ответ с запросом. |
| `answer`, `authority`, `authority_count`, `additional`, `additional_count`, `query`, `count` | Answer — основная запись ответа; authority/additional — дополнительные массивы с числом элементов. Multiquery получает массив query и число вопросов count. |
| `callback`, `user_data`, `string_table` | Callback получает разобранные записи и user_data. String_table хранит позиции уже записанных DNS-имён для сжатия ссылками. |

- [`net\discovery\mdns_answer_add_question_unicast`](../../docs/core_catalog/bindings/net.lm2#L5267)

  **Форма вызова [`mdns_answer_add_question_unicast`](../../docs/core_catalog/bindings/net.lm2#L5267):**

  ```lm2
  net\discovery\mdns\mdns_answer_add_question_unicast(input_buffer input_capacity input_data input_record_type input_name input_name_length input_string_table)
  ```

  **Реализация в заголовке:** [mdns.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1195) · [Адаптер LMX: net.lm2:5248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5248)

  Источник: [mdns.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1195) · [Адаптер LMX: net.lm2:5248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5248)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_ec2f65bceca4d6f8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:1195 (mdns: mdns_answer_add_question_unicast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1195) · [Адаптер LMX: net.lm2:5248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5248)

- [`net\discovery\mdns_answer_add_record`](../../docs/core_catalog/bindings/net.lm2#L5232)

  **Форма вызова [`mdns_answer_add_record`](../../docs/core_catalog/bindings/net.lm2#L5232):**

  ```lm2
  net\discovery\mdns\mdns_answer_add_record(input_buffer input_capacity input_data input_record input_string_table)
  ```

  **Реализация в заголовке:** [mdns.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1229) · [Адаптер LMX: net.lm2:5217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5217)

  Источник: [mdns.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1229) · [Адаптер LMX: net.lm2:5217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5217)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_efea4498a780a29f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:1229 (mdns: mdns_answer_add_record)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1229) · [Адаптер LMX: net.lm2:5217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5217)

- [`net\discovery\mdns_answer_add_record_header`](../../docs/core_catalog/bindings/net.lm2#L5243)

  **Форма вызова [`mdns_answer_add_record_header`](../../docs/core_catalog/bindings/net.lm2#L5243):**

  ```lm2
  net\discovery\mdns\mdns_answer_add_record_header(input_buffer input_capacity input_data input_record input_string_table)
  ```

  **Реализация в заголовке:** [mdns.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1212) · [Адаптер LMX: net.lm2:5217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5217)

  Источник: [mdns.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1212) · [Адаптер LMX: net.lm2:5217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5217)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_b05b0d71f487e44f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:1212 (mdns: mdns_answer_add_record_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1212) · [Адаптер LMX: net.lm2:5217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5217)

- [`net\discovery\mdns_answer_add_txt_record`](../../docs/core_catalog/bindings/net.lm2#L5293)

  **Форма вызова [`mdns_answer_add_txt_record`](../../docs/core_catalog/bindings/net.lm2#L5293):**

  ```lm2
  net\discovery\mdns\mdns_answer_add_txt_record(input_buffer input_capacity input_data input_records input_record_count input_rclass input_ttl input_string_table)
  ```

  **Реализация в заголовке:** [mdns.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1299) · [Адаптер LMX: net.lm2:5272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5272)

  Источник: [mdns.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1299) · [Адаптер LMX: net.lm2:5272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5272)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_d7ade5cc4a9564e6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:1299 (mdns: mdns_answer_add_txt_record)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1299) · [Адаптер LMX: net.lm2:5272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5272)

- [`net\discovery\mdns_answer_multicast_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L5037)

  **Форма вызова [`mdns_answer_multicast_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L5037):**

  ```lm2
  net\discovery\mdns\mdns_answer_multicast_rclass_ttl(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count input_rclass input_ttl)
  ```

  **Реализация в заголовке:** [mdns.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1427) · [Адаптер LMX: net.lm2:5013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5013)

  Источник: [mdns.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1427) · [Адаптер LMX: net.lm2:5013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5013)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_0ab316597d6a7642).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:1427 (mdns: mdns_answer_multicast_rclass_ttl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1427) · [Адаптер LMX: net.lm2:5013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5013)

- [`net\discovery\mdns_multiquery_send`](../../docs/core_catalog/bindings/net.lm2#L5122)

  Отправьте многоадресный запрос mDNS на указанный socket для заданных имен служб. Предоставленный buffer будет использоваться для построения packet запроса и должен быть выровнен по bit 32. Для запроса ID можно установить ненулевое значение для фильтрации ответов, однако в RFC указано, что для запроса ID должно быть установлено значение 0 для многоадресных запросов.

  **Форма вызова [`mdns_multiquery_send`](../../docs/core_catalog/bindings/net.lm2#L5122):**

  ```lm2
  net\discovery\mdns\mdns_multiquery_send(input_sock input_query input_count input_buffer input_capacity input_query_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отправьте многоадресный запрос mDNS на указанный socket для заданных имен служб. Предоставленный buffer будет использоваться для построения packet запроса и должен быть выровнен по bit 32. Для запроса ID можно установить ненулевое значение для фильтрации ответов, однако в RFC указано, что для запроса ID должно быть установлено значение 0 для многоадресных запросов.

  Каждый дополнительный запрос имени службы состоит из тройки — type record (mdns_record_type_t), pointer string имени (const char*) и длины имени (size_t). Список переменных argument должен завершаться record type 0. Запрос запросит одноадресный ответ, если socket привязан к временному порту, или многоадресный ответ, если socket mDNS привязан к порту 5353.

  Возвращает использованный запрос ID или <0 в случае ошибки.

  </details>

  **Реализация в заголовке:** [mdns.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1074) · [Адаптер LMX: net.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5102)

  Источник: [mdns.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-245) · [Адаптер LMX: net.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5102) · [mdns.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-254) · [Адаптер LMX: net.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5102)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_5571ffa97b189815).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:254 (mdns: mdns_multiquery_send)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-254) · [Адаптер LMX: net.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5102)

- [`net\discovery\mdns_query_answer_multicast`](../../docs/core_catalog/bindings/net.lm2#L5097)

  Отправьте переменный многоадресный ответ на запрос mDNS на любой вопрос с переменным количеством record. Используйте верхний bit field class запроса (MDNS_UNICAST_RESPONSE) в полученном запросе, чтобы определить, должен ли ответ быть отправлен одноадресно (bit установлен) или многоадресно (bit не установлен). buffer должен быть выровнен по bit 32. Возвращает 0 в случае успеха или <0 в случае ошибки.

  **Форма вызова [`mdns_query_answer_multicast`](../../docs/core_catalog/bindings/net.lm2#L5097):**

  ```lm2
  net\discovery\mdns\mdns_query_answer_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  **Реализация в заголовке:** [mdns.h:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1476) · [Адаптер LMX: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)

  Источник: [mdns.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-278) · [Адаптер LMX: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042) · [mdns.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-283) · [Адаптер LMX: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_981c2be807c5abac).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:283 (mdns: mdns_query_answer_multicast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-283) · [Адаптер LMX: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)

- [`net\discovery\mdns_query_answer_unicast`](../../docs/core_catalog/bindings/net.lm2#L4918)

  Отправьте переменный одноадресный ответ на запрос mDNS на любой вопрос с переменным количеством record на указанный адрес. Используйте верхний bit field class запроса (MDNS_UNICAST_RESPONSE) в полученном запросе, чтобы определить, должен ли ответ быть отправлен одноадресно (bit установлен) или многоадресно (bit не установлен). buffer должен быть выровнен по bit 32. type и имя record должны соответствовать данным из полученного запроса. Возвращает 0 в случае успеха или <0 в случае ошибки.

  **Форма вызова [`mdns_query_answer_unicast`](../../docs/core_catalog/bindings/net.lm2#L4918):**

  ```lm2
  net\discovery\mdns\mdns_query_answer_unicast(input_sock input_address input_address_size input_buffer input_capacity input_query_id input_record_type input_name input_name_length input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  **Реализация в заголовке:** [mdns.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1363) · [Адаптер LMX: net.lm2:4882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4882)

  Источник: [mdns.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-266) · [Адаптер LMX: net.lm2:4882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4882) · [mdns.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-272) · [Адаптер LMX: net.lm2:4882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4882)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_2cc0bd03e586fe76).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:272 (mdns: mdns_query_answer_unicast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-272) · [Адаптер LMX: net.lm2:4882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4882)

- [`net\discovery\mdns_query_recv`](../../docs/core_catalog/bindings/net.lm2#L5008)

  Получайте одноадресные ответы на запрос mDNS, отправленный с помощью mdns_[multi]query_send, при необходимости отфильтровывая любые ответы, не соответствующие данному запросу ID. Установите для запроса ID значение 0, чтобы проанализировать все ответы, даже если он не соответствует запросу ID, установленному в конкретном запросе. Любые данные будут переданы в данный callback для анализа. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных ответов.

  **Форма вызова [`mdns_query_recv`](../../docs/core_catalog/bindings/net.lm2#L5008):**

  ```lm2
  net\discovery\mdns\mdns_query_recv(input_sock input_buffer input_capacity input_callback input_user_data input_query_id)
  ```

  **Реализация в заголовке:** [mdns.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1128) · [Адаптер LMX: net.lm2:4987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4987)

  Источник: [mdns.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-257) · [Адаптер LMX: net.lm2:4987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4987) · [mdns.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-263) · [Адаптер LMX: net.lm2:4987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4987)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_72f6900ad2547067).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:263 (mdns: mdns_query_recv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-263) · [Адаптер LMX: net.lm2:4987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4987)

- [`net\discovery\mdns_query_send`](../../docs/core_catalog/bindings/net.lm2#L4945)

  Отправьте многоадресный запрос mDNS на указанный socket для данного имени службы. Предоставленный buffer будет использоваться для построения packet запроса и должен быть выровнен по bit 32. Для запроса ID можно установить ненулевое значение для фильтрации ответов, однако в RFC указано, что для запроса ID должно быть установлено значение 0 для многоадресных запросов. Запрос запросит одноадресный ответ, если socket привязан к временному порту, или многоадресный ответ, если socket mDNS привязан к порту 5353. Возвращает использованный запрос ID или <0 в случае ошибки.

  **Форма вызова [`mdns_query_send`](../../docs/core_catalog/bindings/net.lm2#L4945):**

  ```lm2
  net\discovery\mdns\mdns_query_send(input_sock input_type input_name input_length input_buffer input_capacity input_query_id)
  ```

  **Реализация в заголовке:** [mdns.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1064) · [Адаптер LMX: net.lm2:4923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4923)

  Источник: [mdns.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-235) · [Адаптер LMX: net.lm2:4923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4923) · [mdns.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-242) · [Адаптер LMX: net.lm2:4923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4923)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_780cb7c04ca944dc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:242 (mdns: mdns_query_send)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-242) · [Адаптер LMX: net.lm2:4923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4923)

- [`net\discovery\mdns_record_parse_a`](../../docs/core_catalog/bindings/net.lm2#L4824)

  Анализ record A, возвращает адрес IPv4 в record.

  **Форма вызова [`mdns_record_parse_a`](../../docs/core_catalog/bindings/net.lm2#L4824):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_a(input_buffer input_size input_offset input_length input_addr)
  ```

  <a id="worked-capi_a74f2a5478d19ca2"></a>
  **Пример на LMX · `mdns_record_parse_a`**

  Сохраним адрес, возвращённый `mdns_record_parse_a`, и проверим его перед обращением к данным.

  ```lm2
  @net\discovery\mdns\struct_sockaddr_in: address := net\discovery\mdns\mdns_record_parse_a(buffer size offset length addr)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [mdns.h:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1536) · [Адаптер LMX: net.lm2:4810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4810)

  Источник: [mdns.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-314) · [Адаптер LMX: net.lm2:4810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4810) · [mdns.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-316) · [Адаптер LMX: net.lm2:4810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4810)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_a74f2a5478d19ca2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:316 (mdns: mdns_record_parse_a)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-316) · [Адаптер LMX: net.lm2:4810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4810)

- [`net\discovery\mdns_record_parse_aaaa`](../../docs/core_catalog/bindings/net.lm2#L4843)

  Анализ record AAAA, возвращает IPv6-адрес в record.

  **Форма вызова [`mdns_record_parse_aaaa`](../../docs/core_catalog/bindings/net.lm2#L4843):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_aaaa(input_buffer input_size input_offset input_length input_addr)
  ```

  **Реализация в заголовке:** [mdns.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1549) · [Адаптер LMX: net.lm2:4829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4829)

  Источник: [mdns.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-319) · [Адаптер LMX: net.lm2:4829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4829) · [mdns.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-321) · [Адаптер LMX: net.lm2:4829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4829)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_200d23e2526dfe95).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:321 (mdns: mdns_record_parse_aaaa)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-321) · [Адаптер LMX: net.lm2:4829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4829)

- [`net\discovery\mdns_record_parse_ptr`](../../docs/core_catalog/bindings/net.lm2#L4783)

  function анализа record

  **Форма вызова [`mdns_record_parse_ptr`](../../docs/core_catalog/bindings/net.lm2#L4783):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_ptr(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разобрать record PTR, возвращает имя в record.

  </details>

  **Реализация в заголовке:** [mdns.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1504) · [Адаптер LMX: net.lm2:4767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4767)

  Источник: [mdns.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-302) · [Адаптер LMX: net.lm2:4767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4767) · [mdns.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-306) · [Адаптер LMX: net.lm2:4767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4767)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_f136557c653d82f0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:306 (mdns: mdns_record_parse_ptr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-306) · [Адаптер LMX: net.lm2:4767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4767)

- [`net\discovery\mdns_record_parse_srv`](../../docs/core_catalog/bindings/net.lm2#L4763)

  Анализирует record SRV, возвращает приоритет, вес, порт и имя в record.

  **Форма вызова [`mdns_record_parse_srv`](../../docs/core_catalog/bindings/net.lm2#L4763):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_srv(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
  ```

  **Реализация в заголовке:** [mdns.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1514) · [Адаптер LMX: net.lm2:4747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4747)

  Источник: [mdns.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-309) · [Адаптер LMX: net.lm2:4747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4747) · [mdns.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-311) · [Адаптер LMX: net.lm2:4747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4747)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_3863965362d81c3a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:311 (mdns: mdns_record_parse_srv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-311) · [Адаптер LMX: net.lm2:4747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4747)

- [`net\discovery\mdns_record_parse_txt`](../../docs/core_catalog/bindings/net.lm2#L4805)

  Анализирует record TXT, возвращает количество проанализированных record ключ=значение и сохраняет пары ключ-значение в предоставленном buffer.

  **Форма вызова [`mdns_record_parse_txt`](../../docs/core_catalog/bindings/net.lm2#L4805):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_txt(input_buffer input_size input_offset input_length input_records input_capacity)
  ```

  **Реализация в заголовке:** [mdns.h:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1562) · [Адаптер LMX: net.lm2:4788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4788)

  Источник: [mdns.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-324) · [Адаптер LMX: net.lm2:4788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4788) · [mdns.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-327) · [Адаптер LMX: net.lm2:4788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4788)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_d68661b4cf425fb7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:327 (mdns: mdns_record_parse_txt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-327) · [Адаптер LMX: net.lm2:4788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4788)

- [`net\discovery\mdns_record_update_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L5355)

  **Форма вызова [`mdns_record_update_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L5355):**

  ```lm2
  net\discovery\mdns\mdns_record_update_rclass_ttl(input_record input_rclass input_ttl)
  ```

  **Реализация в заголовке:** [mdns.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1287) · [Адаптер LMX: net.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5347)

  Источник: [mdns.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1287) · [Адаптер LMX: net.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5347)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_bc34ebced1b41a21).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:1287 (mdns: mdns_record_update_rclass_ttl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1287) · [Адаптер LMX: net.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5347)

- [`net\discovery\mdns_records_parse`](../../docs/core_catalog/bindings/net.lm2#L5190)

  **Форма вызова [`mdns_records_parse`](../../docs/core_catalog/bindings/net.lm2#L5190):**

  ```lm2
  net\discovery\mdns\mdns_records_parse(input_sock input_from input_addrlen input_buffer input_size input_offset input_type input_query_id input_records input_callback input_user_data)
  ```

  **Реализация в заголовке:** [mdns.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-776) · [Адаптер LMX: net.lm2:5161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5161)

  Источник: [mdns.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-776) · [Адаптер LMX: net.lm2:5161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5161)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_899e7ffb87dd17c0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:776 (mdns: mdns_records_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-776) · [Адаптер LMX: net.lm2:5161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5161)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`records` — массив записей ответа, `record_count` — число его элементов; результат сообщает число DNS records, которые формирует этот набор.

- [`net\discovery\mdns_answer_get_record_count`](../../docs/core_catalog/bindings/net.lm2#L5342)

  **Форма вызова [`mdns_answer_get_record_count`](../../docs/core_catalog/bindings/net.lm2#L5342):**

  ```lm2
  net\discovery\mdns\mdns_answer_get_record_count(input_records input_record_count)
  ```

  <a id="worked-capi_bc5da6d05ca907af"></a>
  **Пример на LMX · `mdns_answer_get_record_count`**

  Сравним результат `mdns_answer_get_record_count` с порогом 16, включая саму границу.

  ```lm2
  uint16_t: measured := net\discovery\mdns\mdns_answer_get_record_count(records record_count)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [mdns.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1349) · [Адаптер LMX: net.lm2:5335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5335)

  Источник: [mdns.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1349) · [Адаптер LMX: net.lm2:5335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5335)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_bc5da6d05ca907af).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:1349 (mdns: mdns_answer_get_record_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1349) · [Адаптер LMX: net.lm2:5335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5335)

<a id="purpose-events"></a>
## Соединения, события и параметры

Сокет и цикл событий обеспечивают доставку запросов и обнаруженных записей.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `sock`, `saddr`, `address`, `address_size` | Sock — сокет обмена; saddr задаёт локальный адрес при открытии, address/address_size — получателя unicast. |
| `buffer`, `capacity`, `size`, `data` | Send читает size байтов buffer; recv/listen заполняет буфер ёмкостью capacity байтов. В string_make data — текущая позиция выходного пакета. |
| `answer`, `authority`, `authority_count`, `additional`, `additional_count`, `callback`, `user_data` | Публикация получает основную запись и массивы authority/additional с количествами. При приёме callback вызывается для записей с переданным user_data. |
| `buffer_lhs`, `size_lhs`, `ofs_lhs`, `buffer_rhs`, `size_rhs`, `ofs_rhs`, `offset`, `str`, `length`, `name`, `c` | Разбор имён получает исходные пакеты/длины и обновляет указатели смещений. Extract пишет имя в str; find ищет символ c. Make читает name длиной length байтов. |
| `string_table`, `ref_offset`, `first_length`, `total_length` | String_table хранит позиции DNS-имён; ref_offset задаёт ссылку в пакете. First_length и total_length описывают первую метку и оставшееся имя в байтах. |
| `val` | Htons/htonl записывает val в сетевом порядке в data; ntohs/ntohl читает число из data. |

- [`net\discovery\mdns_announce_multicast`](../../docs/core_catalog/bindings/net.lm2#L5065)

  Отправьте переменное многоадресное объявление mDNS (в качестве незапрошенного ответа) с переменным количеством record. buffer должен быть выровнен по bit 32. Возвращает 0 в случае успеха или <0 в случае ошибки. Используйте это при запуске службы, чтобы объявить о своем instance в локальной сети.

  **Форма вызова [`mdns_announce_multicast`](../../docs/core_catalog/bindings/net.lm2#L5065):**

  ```lm2
  net\discovery\mdns\mdns_announce_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  **Реализация в заголовке:** [mdns.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1485) · [Адаптер LMX: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)

  Источник: [mdns.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-287) · [Адаптер LMX: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042) · [mdns.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-291) · [Адаптер LMX: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_a84d9e26160c5561).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:291 (mdns: mdns_announce_multicast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-291) · [Адаптер LMX: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)

- [`net\discovery\mdns_discovery_recv`](../../docs/core_catalog/bindings/net.lm2#L4968)

  Получайте одноадресные ответы на DNS-SD , отправленные с помощью mdns_discovery_send. Любые данные будут переданы в данный callback для анализа. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных ответов.

  **Форма вызова [`mdns_discovery_recv`](../../docs/core_catalog/bindings/net.lm2#L4968):**

  ```lm2
  net\discovery\mdns\mdns_discovery_recv(input_sock input_buffer input_capacity input_callback input_user_data)
  ```

  **Реализация в заголовке:** [mdns.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-879) · [Адаптер LMX: net.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950)

  Источник: [mdns.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-228) · [Адаптер LMX: net.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950) · [mdns.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-232) · [Адаптер LMX: net.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_da7693767397058a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:232 (mdns: mdns_discovery_recv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-232) · [Адаптер LMX: net.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950)

- [`net\discovery\mdns_discovery_send`](../../docs/core_catalog/bindings/net.lm2#L4522)

  Отправьте многоадресный запрос DNS-SD reqeuest на данный socket, чтобы обнаружить доступные службы. Возвращает 0 в случае успеха или <0 в случае ошибки.

  **Форма вызова [`mdns_discovery_send`](../../docs/core_catalog/bindings/net.lm2#L4522):**

  ```lm2
  net\discovery\mdns\mdns_discovery_send(input_sock)
  ```

  <a id="worked-capi_1a17c528ee5ca7a0"></a>
  **Пример на LMX · `mdns_discovery_send`**

  Сверим ответ `mdns_discovery_send` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := net\discovery\mdns\mdns_discovery_send(sock)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [mdns.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-874) · [Адаптер LMX: net.lm2:4515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4515)

  Источник: [mdns.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-223) · [Адаптер LMX: net.lm2:4515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4515) · [mdns.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-226) · [Адаптер LMX: net.lm2:4515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4515)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_1a17c528ee5ca7a0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:226 (mdns: mdns_discovery_send)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-226) · [Адаптер LMX: net.lm2:4515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4515)

- [`net\discovery\mdns_goodbye_multicast`](../../docs/core_catalog/bindings/net.lm2#L5080)

  Отправьте переменное многоадресное объявление mDNS. Используйте это на стороне службы для удаления ресурса из локальной сети. record должны быть идентичны соответствующему объявлению.

  **Форма вызова [`mdns_goodbye_multicast`](../../docs/core_catalog/bindings/net.lm2#L5080):**

  ```lm2
  net\discovery\mdns\mdns_goodbye_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  **Реализация в заголовке:** [mdns.h:1494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1494) · [Адаптер LMX: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)

  Источник: [mdns.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-295) · [Адаптер LMX: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042) · [mdns.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-298) · [Адаптер LMX: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_7d9b2d5a0eda1c06).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:298 (mdns: mdns_goodbye_multicast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-298) · [Адаптер LMX: net.lm2:5042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)

- [`net\discovery\mdns_htonl`](../../docs/core_catalog/bindings/net.lm2#L5330)

  **Форма вызова [`mdns_htonl`](../../docs/core_catalog/bindings/net.lm2#L5330):**

  ```lm2
  net\discovery\mdns\mdns_htonl(input_data input_val)
  ```

  **Реализация в заголовке:** [mdns.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-380) · [Адаптер LMX: net.lm2:5323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5323)

  Источник: [mdns.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-380) · [Адаптер LMX: net.lm2:5323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5323)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_bc9e0d8a3104f2cc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:380 (mdns: mdns_htonl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-380) · [Адаптер LMX: net.lm2:5323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5323)

- [`net\discovery\mdns_htons`](../../docs/core_catalog/bindings/net.lm2#L5318)

  **Форма вызова [`mdns_htons`](../../docs/core_catalog/bindings/net.lm2#L5318):**

  ```lm2
  net\discovery\mdns\mdns_htons(input_data input_val)
  ```

  **Реализация в заголовке:** [mdns.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-373) · [Адаптер LMX: net.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5311)

  Источник: [mdns.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-373) · [Адаптер LMX: net.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5311)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_d424090b5ccc1ee0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:373 (mdns: mdns_htons)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-373) · [Адаптер LMX: net.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5311)

- [`net\discovery\mdns_multicast_send`](../../docs/core_catalog/bindings/net.lm2#L4858)

  **Форма вызова [`mdns_multicast_send`](../../docs/core_catalog/bindings/net.lm2#L4858):**

  ```lm2
  net\discovery\mdns\mdns_multicast_send(input_sock input_buffer input_size)
  ```

  **Реализация в заголовке:** [mdns.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-819) · [Адаптер LMX: net.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4848)

  Источник: [mdns.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-819) · [Адаптер LMX: net.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4848)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_ea92f8e9c5dd89c4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:819 (mdns: mdns_multicast_send)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-819) · [Адаптер LMX: net.lm2:4848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4848)

- [`net\discovery\mdns_ntohl`](../../docs/core_catalog/bindings/net.lm2#L4510)

  **Форма вызова [`mdns_ntohl`](../../docs/core_catalog/bindings/net.lm2#L4510):**

  ```lm2
  net\discovery\mdns\mdns_ntohl(input_data)
  ```

  **Реализация в заголовке:** [mdns.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-366) · [Адаптер LMX: net.lm2:4505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4505)

  Источник: [mdns.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-366) · [Адаптер LMX: net.lm2:4505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4505)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_378426872175fead).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:366 (mdns: mdns_ntohl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-366) · [Адаптер LMX: net.lm2:4505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4505)

- [`net\discovery\mdns_ntohs`](../../docs/core_catalog/bindings/net.lm2#L4501)

  Реализации

  **Форма вызова [`mdns_ntohs`](../../docs/core_catalog/bindings/net.lm2#L4501):**

  ```lm2
  net\discovery\mdns\mdns_ntohs(input_data)
  ```

  **Реализация в заголовке:** [mdns.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-359) · [Адаптер LMX: net.lm2:4495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4495)

  Источник: [mdns.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-356) · [Адаптер LMX: net.lm2:4495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4495) · [mdns.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-359) · [Адаптер LMX: net.lm2:4495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4495)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_37a84d2fbf02d1ca).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:359 (mdns: mdns_ntohs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-359) · [Адаптер LMX: net.lm2:4495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4495)

- [`net\discovery\mdns_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L4982)

  Прослушивайте входящие запросы многоадресной рассылки DNS-SD  и mDNS. socket должен был быть открыт на порту MDNS_PORT с помощью одной из function открытия или настройки socket mdns. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных запросов.

  **Форма вызова [`mdns_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L4982):**

  ```lm2
  net\discovery\mdns\mdns_socket_listen(input_sock input_buffer input_capacity input_callback input_user_data)
  ```

  **Реализация в заголовке:** [mdns.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-983) · [Адаптер LMX: net.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950)

  Источник: [mdns.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-215) · [Адаптер LMX: net.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950) · [mdns.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-220) · [Адаптер LMX: net.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_46072de6decf85ed).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:220 (mdns: mdns_socket_listen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-220) · [Адаптер LMX: net.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950)

- [`net\discovery\mdns_socket_open_ipv4`](../../docs/core_catalog/bindings/net.lm2#L5402)

  mDNS/DNS-SD публичный API

  **Форма вызова [`mdns_socket_open_ipv4`](../../docs/core_catalog/bindings/net.lm2#L5402):**

  ```lm2
  net\discovery\mdns\mdns_socket_open_ipv4(input_saddr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Откройте и настройте socket IPv4 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для INADDR_ANY. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

  </details>

  **Реализация в заголовке:** [mdns.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-387) · [Адаптер LMX: net.lm2:5395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5395)

  Источник: [mdns.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-177) · [Адаптер LMX: net.lm2:5395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5395) · [mdns.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-185) · [Адаптер LMX: net.lm2:5395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5395)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_1f6234831ce23796).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:185 (mdns: mdns_socket_open_ipv4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-185) · [Адаптер LMX: net.lm2:5395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5395)

- [`net\discovery\mdns_socket_open_ipv6`](../../docs/core_catalog/bindings/net.lm2#L5417)

  Откройте и настройте socket IPv6 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для in6addr_any. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

  **Форма вызова [`mdns_socket_open_ipv6`](../../docs/core_catalog/bindings/net.lm2#L5417):**

  ```lm2
  net\discovery\mdns\mdns_socket_open_ipv6(input_saddr)
  ```

  **Реализация в заголовке:** [mdns.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-451) · [Адаптер LMX: net.lm2:5407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5407)

  Источник: [mdns.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-195) · [Адаптер LMX: net.lm2:5407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5407) · [mdns.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-201) · [Адаптер LMX: net.lm2:5407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5407)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_8717cb23910b640f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:201 (mdns: mdns_socket_open_ipv6)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-201) · [Адаптер LMX: net.lm2:5407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5407)

- [`net\discovery\mdns_string_equal`](../../docs/core_catalog/bindings/net.lm2#L4707)

  Сравните, равны ли две string. Если string равны, возвращается >0, а переменные offset обновляются до конца соответствующих string. Если string не равны, возвращается 0, а переменные offset не обновляются.

  **Форма вызова [`mdns_string_equal`](../../docs/core_catalog/bindings/net.lm2#L4707):**

  ```lm2
  net\discovery\mdns\mdns_string_equal(input_buffer_lhs input_size_lhs input_ofs_lhs input_buffer_rhs input_size_rhs input_ofs_rhs)
  ```

  **Реализация в заголовке:** [mdns.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-583) · [Адаптер LMX: net.lm2:4689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4689)

  Источник: [mdns.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-341) · [Адаптер LMX: net.lm2:4689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4689) · [mdns.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-345) · [Адаптер LMX: net.lm2:4689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4689)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_8e59e636acd9c41b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:345 (mdns: mdns_string_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-345) · [Адаптер LMX: net.lm2:4689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4689)

- [`net\discovery\mdns_string_extract`](../../docs/core_catalog/bindings/net.lm2#L4728)

  Внутренние function

  **Форма вызова [`mdns_string_extract`](../../docs/core_catalog/bindings/net.lm2#L4728):**

  ```lm2
  net\discovery\mdns\mdns_string_extract(input_buffer input_size input_offset input_str input_capacity)
  ```

  **Реализация в заголовке:** [mdns.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-624) · [Адаптер LMX: net.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4712)

  Источник: [mdns.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-330) · [Адаптер LMX: net.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4712) · [mdns.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-333) · [Адаптер LMX: net.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4712)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_642a96e44e5c447d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:333 (mdns: mdns_string_extract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-333) · [Адаптер LMX: net.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4712)

- [`net\discovery\mdns_string_find`](../../docs/core_catalog/bindings/net.lm2#L4668)

  **Форма вызова [`mdns_string_find`](../../docs/core_catalog/bindings/net.lm2#L4668):**

  ```lm2
  net\discovery\mdns\mdns_string_find(input_str input_length input_c input_offset)
  ```

  **Реализация в заголовке:** [mdns.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-720) · [Адаптер LMX: net.lm2:4656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4656)

  Источник: [mdns.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-339) · [Адаптер LMX: net.lm2:4656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4656)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_884a7667dd951244).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:339 (mdns: mdns_string_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-339) · [Адаптер LMX: net.lm2:4656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4656)

- [`net\discovery\mdns_string_make`](../../docs/core_catalog/bindings/net.lm2#L5212)

  **Форма вызова [`mdns_string_make`](../../docs/core_catalog/bindings/net.lm2#L5212):**

  ```lm2
  net\discovery\mdns\mdns_string_make(input_buffer input_capacity input_data input_name input_length input_string_table)
  ```

  **Реализация в заголовке:** [mdns.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-738) · [Адаптер LMX: net.lm2:5195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5195)

  Источник: [mdns.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-349) · [Адаптер LMX: net.lm2:5195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5195)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_b09883d699f0366e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:349 (mdns: mdns_string_make)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-349) · [Адаптер LMX: net.lm2:5195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5195)

  <a id="scenario-more_systems_mdns_name"></a>
  **Упаковать доменное имя в формат mDNS**

  Имя printer.local. передаётся как цепочка меток с длинами, а не как обычная строка. Запишем его в буфер без отправки пакета.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMdnsName:
      return: int
      run:
          [64]uchar: wire
          [64]char: decoded
          Standard\memset(@wire[0] 0 64)
          size_t: offset := 0
          @: end := net\discovery\mdns\mdns_string_make(@wire[0] 64 @wire[0] "printer.local." 14 0)
          Standard\assert(end = @wire[15] && wire[0] = 7 && wire[8] = 5 && wire[14] = 0)
          net\discovery\mdns\mdns_string_t: name := net\discovery\mdns\mdns_string_extract(@wire[0] 15 @offset @decoded[0] 64)
          Standard\assert(name\length = 14 && Standard\memcmp(name\str "printer.local." 14) = 0)
          Standard\assert(offset = 15)
          Standard\puts("mDNS name: printer.local.; wire bytes = 15")
          return: 0
  ```

  Обратное чтение возвращает исходное имя, а смещение сдвигается ровно за завершающий нулевой байт.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mdns_name.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mdns_name.lm3&lang=ru&ref=main#line-1)

- [`net\discovery\mdns_string_make_ref`](../../docs/core_catalog/bindings/net.lm2#L5306)

  **Форма вызова [`mdns_string_make_ref`](../../docs/core_catalog/bindings/net.lm2#L5306):**

  ```lm2
  net\discovery\mdns\mdns_string_make_ref(input_data input_capacity input_ref_offset)
  ```

  **Реализация в заголовке:** [mdns.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-731) · [Адаптер LMX: net.lm2:5298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5298)

  Источник: [mdns.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-731) · [Адаптер LMX: net.lm2:5298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5298)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_bed42eb848210876).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:731 (mdns: mdns_string_make_ref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-731) · [Адаптер LMX: net.lm2:5298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5298)

- [`net\discovery\mdns_string_skip`](../../docs/core_catalog/bindings/net.lm2#L4684)

  **Форма вызова [`mdns_string_skip`](../../docs/core_catalog/bindings/net.lm2#L4684):**

  ```lm2
  net\discovery\mdns\mdns_string_skip(input_buffer input_size input_offset)
  ```

  **Реализация в заголовке:** [mdns.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-563) · [Адаптер LMX: net.lm2:4673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4673)

  Источник: [mdns.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-336) · [Адаптер LMX: net.lm2:4673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4673)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_32f779f0e904eadb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:336 (mdns: mdns_string_skip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-336) · [Адаптер LMX: net.lm2:4673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4673)

- [`net\discovery\mdns_string_table_add`](../../docs/core_catalog/bindings/net.lm2#L5390)

  **Форма вызова [`mdns_string_table_add`](../../docs/core_catalog/bindings/net.lm2#L5390):**

  ```lm2
  net\discovery\mdns\mdns_string_table_add(input_string_table input_offset)
  ```

  **Реализация в заголовке:** [mdns.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-706) · [Адаптер LMX: net.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5382)

  Источник: [mdns.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-706) · [Адаптер LMX: net.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5382)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_402df844843cc741).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:706 (mdns: mdns_string_table_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-706) · [Адаптер LMX: net.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5382)

- [`net\discovery\mdns_string_table_find`](../../docs/core_catalog/bindings/net.lm2#L5377)

  **Форма вызова [`mdns_string_table_find`](../../docs/core_catalog/bindings/net.lm2#L5377):**

  ```lm2
  net\discovery\mdns\mdns_string_table_find(input_string_table input_buffer input_capacity input_str input_first_length input_total_length)
  ```

  **Реализация в заголовке:** [mdns.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-662) · [Адаптер LMX: net.lm2:5360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5360)

  Источник: [mdns.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-353) · [Адаптер LMX: net.lm2:5360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5360)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_86c71b9670a73bb6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:353 (mdns: mdns_string_table_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-353) · [Адаптер LMX: net.lm2:5360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5360)

- [`net\discovery\mdns_unicast_send`](../../docs/core_catalog/bindings/net.lm2#L4877)

  **Форма вызова [`mdns_unicast_send`](../../docs/core_catalog/bindings/net.lm2#L4877):**

  ```lm2
  net\discovery\mdns\mdns_unicast_send(input_sock input_address input_address_size input_buffer input_size)
  ```

  **Реализация в заголовке:** [mdns.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-810) · [Адаптер LMX: net.lm2:4863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4863)

  Источник: [mdns.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-810) · [Адаптер LMX: net.lm2:4863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4863)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_934c8b2d08754182).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:810 (mdns: mdns_unicast_send)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-810) · [Адаптер LMX: net.lm2:4863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4863)

<a id="example-capi_37a84d2fbf02d1ca"></a>
#### Пример на LMX · `mdns_ntohs`

В сообщении DNS старший байт числа идёт первым. Прочитаем два байта `12 34` в шестнадцатеричной записи.

```lm2
DnsNumber:
    const: @: bytes
    return: uint16_t
    run:
        return: net\discovery\mdns\mdns_ntohs(bytes)
```

Получаем число `0x1234`, или 4660. Это значение уже можно использовать в вычислениях.

[`mdns_ntohs`](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_37a84d2fbf02d1ca) · [Исходные данные](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2#L53) · [Проверка вызова](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2#L67)

**Практические примеры**

- [Упаковать доменное имя в формат mDNS](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#scenario-more_systems_mdns_name)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `rawdata`, `size`, `offset` | Исходный DNS-пакет, его размер и байтовое смещение следующей метки имени. |
| `val` | Байт длины/типа метки: is_string_ref проверяет признак сжатой ссылки. |

- [`net\discovery\mdns_get_next_substring`](../../docs/core_catalog/bindings/net.lm2#L4742)

  **Форма вызова [`mdns_get_next_substring`](../../docs/core_catalog/bindings/net.lm2#L4742):**

  ```lm2
  net\discovery\mdns\mdns_get_next_substring(input_rawdata input_size input_offset)
  ```

  **Реализация в заголовке:** [mdns.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-529) · [Адаптер LMX: net.lm2:4733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4733)

  Источник: [mdns.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-529) · [Адаптер LMX: net.lm2:4733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4733)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_2c56395c37e49ceb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:529 (mdns: mdns_get_next_substring)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-529) · [Адаптер LMX: net.lm2:4733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4733)

- [`net\discovery\mdns_is_string_ref`](../../docs/core_catalog/bindings/net.lm2#L5463)

  **Форма вызова [`mdns_is_string_ref`](../../docs/core_catalog/bindings/net.lm2#L5463):**

  ```lm2
  net\discovery\mdns\mdns_is_string_ref(input_val)
  ```

  <a id="worked-capi_86bb8d8fb1a9f919"></a>
  **Пример на LMX · `mdns_is_string_ref`**

  Сохраним ответ `mdns_is_string_ref` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0, flag := net\discovery\mdns\mdns_is_string_ref(val)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [mdns.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-524) · [Адаптер LMX: net.lm2:5458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5458)

  Источник: [mdns.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-524) · [Адаптер LMX: net.lm2:5458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5458)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_86bb8d8fb1a9f919).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:524 (mdns: mdns_is_string_ref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-524) · [Адаптер LMX: net.lm2:5458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5458)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`sock` — mDNS socket, который требуется закрыть.

- [`net\discovery\mdns_socket_close`](../../docs/core_catalog/bindings/net.lm2#L4531)

  Закройте socket, открытый с помощью mdns_socket_open_ipv4 и mdns_socket_open_ipv6.

  **Форма вызова [`mdns_socket_close`](../../docs/core_catalog/bindings/net.lm2#L4531):**

  ```lm2
  net\discovery\mdns\mdns_socket_close(input_sock)
  ```

  <a id="worked-capi_3fddaf01b5767298"></a>
  **Пример на LMX · `mdns_socket_close`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      net\discovery\mdns\mdns_socket_close(sock)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `mdns_socket_close`.

  **Реализация в заголовке:** [mdns.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-515) · [Адаптер LMX: net.lm2:4526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4526)

  Источник: [mdns.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-211) · [Адаптер LMX: net.lm2:4526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4526) · [mdns.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-213) · [Адаптер LMX: net.lm2:4526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4526)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_3fddaf01b5767298).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:213 (mdns: mdns_socket_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-213) · [Адаптер LMX: net.lm2:4526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4526)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`sock` — открытый socket; `saddr` задаёт локальный IPv4/IPv6 address для настройки mDNS multicast.

- [`net\discovery\mdns_socket_setup_ipv4`](../../docs/core_catalog/bindings/net.lm2#L5139)

  Настройте уже открытый socket IPv4 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для INADDR_ANY. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

  **Форма вызова [`mdns_socket_setup_ipv4`](../../docs/core_catalog/bindings/net.lm2#L5139):**

  ```lm2
  net\discovery\mdns\mdns_socket_setup_ipv4(input_sock input_saddr)
  ```

  <a id="worked-capi_f95f9e332768de1b"></a>
  **Пример на LMX · `mdns_socket_setup_ipv4`**

  Сверим ответ `mdns_socket_setup_ipv4` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := net\discovery\mdns\mdns_socket_setup_ipv4(sock saddr)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [mdns.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-399) · [Адаптер LMX: net.lm2:5127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5127)

  Источник: [mdns.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-187) · [Адаптер LMX: net.lm2:5127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5127) · [mdns.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-193) · [Адаптер LMX: net.lm2:5127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5127)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_f95f9e332768de1b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:193 (mdns: mdns_socket_setup_ipv4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-193) · [Адаптер LMX: net.lm2:5127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5127)

- [`net\discovery\mdns_socket_setup_ipv6`](../../docs/core_catalog/bindings/net.lm2#L5156)

  Настройте уже открытый socket IPv6 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для in6addr_any. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

  **Форма вызова [`mdns_socket_setup_ipv6`](../../docs/core_catalog/bindings/net.lm2#L5156):**

  ```lm2
  net\discovery\mdns\mdns_socket_setup_ipv6(input_sock input_saddr)
  ```

  **Реализация в заголовке:** [mdns.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-463) · [Адаптер LMX: net.lm2:5144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5144)

  Источник: [mdns.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-203) · [Адаптер LMX: net.lm2:5144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5144) · [mdns.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-209) · [Адаптер LMX: net.lm2:5144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5144)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_33d90b6d763b00af).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:209 (mdns: mdns_socket_setup_ipv6)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-209) · [Адаптер LMX: net.lm2:5144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5144)

[Все группы операторов](../operators.ru.md)
