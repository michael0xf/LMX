# Обнаружение сетевых служб

Обнаружение сетевых служб — библиотека mdns.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `net.discovery`.

Обнаружение сервисов использует DNS-записи в локальном обмене. Приложение формирует запрос или объявление, отправляет его через сокет и разбирает найденные записи; имя сервиса, адрес и порт задают разные части результата.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| mdns | [Справка](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L4319) | Поиск служб в локальной сети и обработка пакетов Multicast DNS. |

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

- [`net.discovery\mdns_answer_add_question_unicast`](../../docs/core_catalog/bindings/net.lm2#L4975)

  **Форма вызова [`mdns_answer_add_question_unicast`](../../docs/core_catalog/bindings/net.lm2#L4975):**

  ```lm2
  net.discovery\mdns\mdns_answer_add_question_unicast(input_buffer input_capacity input_data input_record_type input_name input_name_length input_string_table)
  ```

  **Реализация в заголовке:** [mdns.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1195) · [LMX adapter: net.lm2:4956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4956)

  Источник: [mdns.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1195) · [LMX adapter: net.lm2:4956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4956)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_ec2f65bceca4d6f8).

  <a id="reading-method-capi_ec2f65bceca4d6f8"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_answer_add_record`](../../docs/core_catalog/bindings/net.lm2#L4940)

  **Форма вызова [`mdns_answer_add_record`](../../docs/core_catalog/bindings/net.lm2#L4940):**

  ```lm2
  net.discovery\mdns\mdns_answer_add_record(input_buffer input_capacity input_data input_record input_string_table)
  ```

  **Реализация в заголовке:** [mdns.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1229) · [LMX adapter: net.lm2:4925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4925)

  Источник: [mdns.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1229) · [LMX adapter: net.lm2:4925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4925)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_efea4498a780a29f).

  <a id="reading-method-capi_efea4498a780a29f"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_answer_add_record_header`](../../docs/core_catalog/bindings/net.lm2#L4951)

  **Форма вызова [`mdns_answer_add_record_header`](../../docs/core_catalog/bindings/net.lm2#L4951):**

  ```lm2
  net.discovery\mdns\mdns_answer_add_record_header(input_buffer input_capacity input_data input_record input_string_table)
  ```

  **Реализация в заголовке:** [mdns.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1212) · [LMX adapter: net.lm2:4925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4925)

  Источник: [mdns.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1212) · [LMX adapter: net.lm2:4925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4925)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_b05b0d71f487e44f).

  <a id="reading-method-capi_b05b0d71f487e44f"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_answer_add_txt_record`](../../docs/core_catalog/bindings/net.lm2#L5001)

  **Форма вызова [`mdns_answer_add_txt_record`](../../docs/core_catalog/bindings/net.lm2#L5001):**

  ```lm2
  net.discovery\mdns\mdns_answer_add_txt_record(input_buffer input_capacity input_data input_records input_record_count input_rclass input_ttl input_string_table)
  ```

  **Реализация в заголовке:** [mdns.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1299) · [LMX adapter: net.lm2:4980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4980)

  Источник: [mdns.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1299) · [LMX adapter: net.lm2:4980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4980)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_d7ade5cc4a9564e6).

  <a id="reading-method-capi_d7ade5cc4a9564e6"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_answer_multicast_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L4745)

  **Форма вызова [`mdns_answer_multicast_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L4745):**

  ```lm2
  net.discovery\mdns\mdns_answer_multicast_rclass_ttl(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count input_rclass input_ttl)
  ```

  **Реализация в заголовке:** [mdns.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1427) · [LMX adapter: net.lm2:4721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4721)

  Источник: [mdns.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1427) · [LMX adapter: net.lm2:4721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4721)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_0ab316597d6a7642).

  <a id="reading-method-capi_0ab316597d6a7642"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_multiquery_send`](../../docs/core_catalog/bindings/net.lm2#L4830)

  Отправьте многоадресный запрос mDNS на указанный socket для заданных имен служб. Предоставленный buffer будет использоваться для построения packet запроса и должен быть выровнен по bit 32. Для запроса ID можно установить ненулевое значение для фильтрации ответов, однако в RFC указано, что для запроса ID должно быть установлено значение 0 для многоадресных запросов.

  **Форма вызова [`mdns_multiquery_send`](../../docs/core_catalog/bindings/net.lm2#L4830):**

  ```lm2
  net.discovery\mdns\mdns_multiquery_send(input_sock input_query input_count input_buffer input_capacity input_query_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отправьте многоадресный запрос mDNS на указанный socket для заданных имен служб. Предоставленный buffer будет использоваться для построения packet запроса и должен быть выровнен по bit 32. Для запроса ID можно установить ненулевое значение для фильтрации ответов, однако в RFC указано, что для запроса ID должно быть установлено значение 0 для многоадресных запросов.

  Каждый дополнительный запрос имени службы состоит из тройки — type record (mdns_record_type_t), pointer string имени (const char*) и длины имени (size_t). Список переменных argument должен завершаться record type 0. Запрос запросит одноадресный ответ, если socket привязан к временному порту, или многоадресный ответ, если socket mDNS привязан к порту 5353.

  Возвращает использованный запрос ID или <0 в случае ошибки.

  </details>

  **Реализация в заголовке:** [mdns.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1074) · [LMX adapter: net.lm2:4810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4810)

  Источник: [mdns.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-245) · [LMX adapter: net.lm2:4810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4810) · [mdns.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-254) · [LMX adapter: net.lm2:4810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4810)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_5571ffa97b189815).

  <a id="reading-method-capi_5571ffa97b189815"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_query_answer_multicast`](../../docs/core_catalog/bindings/net.lm2#L4805)

  Отправьте переменный многоадресный ответ на запрос mDNS на любой вопрос с переменным количеством record. Используйте верхний bit field class запроса (MDNS_UNICAST_RESPONSE) в полученном запросе, чтобы определить, должен ли ответ быть отправлен одноадресно (bit установлен) или многоадресно (bit не установлен). buffer должен быть выровнен по bit 32. Возвращает 0 в случае успеха или <0 в случае ошибки.

  **Форма вызова [`mdns_query_answer_multicast`](../../docs/core_catalog/bindings/net.lm2#L4805):**

  ```lm2
  net.discovery\mdns\mdns_query_answer_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  **Реализация в заголовке:** [mdns.h:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1476) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4750)

  Источник: [mdns.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-278) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4750) · [mdns.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-283) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4750)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_981c2be807c5abac).

  <a id="reading-method-capi_981c2be807c5abac"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_query_answer_unicast`](../../docs/core_catalog/bindings/net.lm2#L4626)

  Отправьте переменный одноадресный ответ на запрос mDNS на любой вопрос с переменным количеством record на указанный адрес. Используйте верхний bit field class запроса (MDNS_UNICAST_RESPONSE) в полученном запросе, чтобы определить, должен ли ответ быть отправлен одноадресно (bit установлен) или многоадресно (bit не установлен). buffer должен быть выровнен по bit 32. type и имя record должны соответствовать данным из полученного запроса. Возвращает 0 в случае успеха или <0 в случае ошибки.

  **Форма вызова [`mdns_query_answer_unicast`](../../docs/core_catalog/bindings/net.lm2#L4626):**

  ```lm2
  net.discovery\mdns\mdns_query_answer_unicast(input_sock input_address input_address_size input_buffer input_capacity input_query_id input_record_type input_name input_name_length input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  **Реализация в заголовке:** [mdns.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1363) · [LMX adapter: net.lm2:4590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4590)

  Источник: [mdns.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-266) · [LMX adapter: net.lm2:4590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4590) · [mdns.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-272) · [LMX adapter: net.lm2:4590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4590)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_2cc0bd03e586fe76).

  <a id="reading-method-capi_2cc0bd03e586fe76"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_query_recv`](../../docs/core_catalog/bindings/net.lm2#L4716)

  Получайте одноадресные ответы на запрос mDNS, отправленный с помощью mdns_[multi]query_send, при необходимости отфильтровывая любые ответы, не соответствующие данному запросу ID. Установите для запроса ID значение 0, чтобы проанализировать все ответы, даже если он не соответствует запросу ID, установленному в конкретном запросе. Любые данные будут переданы в данный callback для анализа. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных ответов.

  **Форма вызова [`mdns_query_recv`](../../docs/core_catalog/bindings/net.lm2#L4716):**

  ```lm2
  net.discovery\mdns\mdns_query_recv(input_sock input_buffer input_capacity input_callback input_user_data input_query_id)
  ```

  **Реализация в заголовке:** [mdns.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1128) · [LMX adapter: net.lm2:4695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4695)

  Источник: [mdns.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-257) · [LMX adapter: net.lm2:4695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4695) · [mdns.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-263) · [LMX adapter: net.lm2:4695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4695)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_72f6900ad2547067).

  <a id="reading-method-capi_72f6900ad2547067"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_query_send`](../../docs/core_catalog/bindings/net.lm2#L4653)

  Отправьте многоадресный запрос mDNS на указанный socket для данного имени службы. Предоставленный buffer будет использоваться для построения packet запроса и должен быть выровнен по bit 32. Для запроса ID можно установить ненулевое значение для фильтрации ответов, однако в RFC указано, что для запроса ID должно быть установлено значение 0 для многоадресных запросов. Запрос запросит одноадресный ответ, если socket привязан к временному порту, или многоадресный ответ, если socket mDNS привязан к порту 5353. Возвращает использованный запрос ID или <0 в случае ошибки.

  **Форма вызова [`mdns_query_send`](../../docs/core_catalog/bindings/net.lm2#L4653):**

  ```lm2
  net.discovery\mdns\mdns_query_send(input_sock input_type input_name input_length input_buffer input_capacity input_query_id)
  ```

  **Реализация в заголовке:** [mdns.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1064) · [LMX adapter: net.lm2:4631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4631)

  Источник: [mdns.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-235) · [LMX adapter: net.lm2:4631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4631) · [mdns.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-242) · [LMX adapter: net.lm2:4631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4631)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_780cb7c04ca944dc).

  <a id="reading-method-capi_780cb7c04ca944dc"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_record_parse_a`](../../docs/core_catalog/bindings/net.lm2#L4532)

  Анализ record A, возвращает адрес IPv4 в record.

  **Форма вызова [`mdns_record_parse_a`](../../docs/core_catalog/bindings/net.lm2#L4532):**

  ```lm2
  net.discovery\mdns\mdns_record_parse_a(input_buffer input_size input_offset input_length input_addr)
  ```

  <a id="worked-capi_a74f2a5478d19ca2"></a>
  **Пример на LMX · `mdns_record_parse_a`**

  Сохраним адрес, возвращённый `mdns_record_parse_a`, и проверим его перед обращением к данным.

  ```lm2
  address :@net.discovery\mdns\struct_sockaddr_in net.discovery\mdns\mdns_record_parse_a(buffer size offset length addr)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [mdns.h:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1536) · [LMX adapter: net.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4518)

  Источник: [mdns.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-314) · [LMX adapter: net.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4518) · [mdns.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-316) · [LMX adapter: net.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4518)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_a74f2a5478d19ca2).

  <a id="reading-method-capi_a74f2a5478d19ca2"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_record_parse_aaaa`](../../docs/core_catalog/bindings/net.lm2#L4551)

  Анализ record AAAA, возвращает IPv6-адрес в record.

  **Форма вызова [`mdns_record_parse_aaaa`](../../docs/core_catalog/bindings/net.lm2#L4551):**

  ```lm2
  net.discovery\mdns\mdns_record_parse_aaaa(input_buffer input_size input_offset input_length input_addr)
  ```

  **Реализация в заголовке:** [mdns.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1549) · [LMX adapter: net.lm2:4537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4537)

  Источник: [mdns.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-319) · [LMX adapter: net.lm2:4537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4537) · [mdns.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-321) · [LMX adapter: net.lm2:4537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4537)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_200d23e2526dfe95).

  <a id="reading-method-capi_200d23e2526dfe95"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_record_parse_ptr`](../../docs/core_catalog/bindings/net.lm2#L4491)

  function анализа record

  **Форма вызова [`mdns_record_parse_ptr`](../../docs/core_catalog/bindings/net.lm2#L4491):**

  ```lm2
  net.discovery\mdns\mdns_record_parse_ptr(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разобрать record PTR, возвращает имя в record.

  </details>

  **Реализация в заголовке:** [mdns.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1504) · [LMX adapter: net.lm2:4475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4475)

  Источник: [mdns.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-302) · [LMX adapter: net.lm2:4475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4475) · [mdns.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-306) · [LMX adapter: net.lm2:4475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4475)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_f136557c653d82f0).

  <a id="reading-method-capi_f136557c653d82f0"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_record_parse_srv`](../../docs/core_catalog/bindings/net.lm2#L4471)

  Анализирует record SRV, возвращает приоритет, вес, порт и имя в record.

  **Форма вызова [`mdns_record_parse_srv`](../../docs/core_catalog/bindings/net.lm2#L4471):**

  ```lm2
  net.discovery\mdns\mdns_record_parse_srv(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
  ```

  **Реализация в заголовке:** [mdns.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1514) · [LMX adapter: net.lm2:4455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4455)

  Источник: [mdns.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-309) · [LMX adapter: net.lm2:4455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4455) · [mdns.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-311) · [LMX adapter: net.lm2:4455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4455)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_3863965362d81c3a).

  <a id="reading-method-capi_3863965362d81c3a"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_record_parse_txt`](../../docs/core_catalog/bindings/net.lm2#L4513)

  Анализирует record TXT, возвращает количество проанализированных record ключ=значение и сохраняет пары ключ-значение в предоставленном buffer.

  **Форма вызова [`mdns_record_parse_txt`](../../docs/core_catalog/bindings/net.lm2#L4513):**

  ```lm2
  net.discovery\mdns\mdns_record_parse_txt(input_buffer input_size input_offset input_length input_records input_capacity)
  ```

  **Реализация в заголовке:** [mdns.h:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1562) · [LMX adapter: net.lm2:4496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4496)

  Источник: [mdns.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-324) · [LMX adapter: net.lm2:4496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4496) · [mdns.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-327) · [LMX adapter: net.lm2:4496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4496)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_d68661b4cf425fb7).

  <a id="reading-method-capi_d68661b4cf425fb7"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_record_update_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L5063)

  **Форма вызова [`mdns_record_update_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L5063):**

  ```lm2
  net.discovery\mdns\mdns_record_update_rclass_ttl(input_record input_rclass input_ttl)
  ```

  **Реализация в заголовке:** [mdns.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1287) · [LMX adapter: net.lm2:5055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5055)

  Источник: [mdns.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1287) · [LMX adapter: net.lm2:5055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5055)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_bc34ebced1b41a21).

  <a id="reading-method-capi_bc34ebced1b41a21"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_records_parse`](../../docs/core_catalog/bindings/net.lm2#L4898)

  **Форма вызова [`mdns_records_parse`](../../docs/core_catalog/bindings/net.lm2#L4898):**

  ```lm2
  net.discovery\mdns\mdns_records_parse(input_sock input_from input_addrlen input_buffer input_size input_offset input_type input_query_id input_records input_callback input_user_data)
  ```

  **Реализация в заголовке:** [mdns.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-776) · [LMX adapter: net.lm2:4869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4869)

  Источник: [mdns.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-776) · [LMX adapter: net.lm2:4869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4869)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_899e7ffb87dd17c0).

  <a id="reading-method-capi_899e7ffb87dd17c0"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`records` — массив записей ответа, `record_count` — число его элементов; результат сообщает число DNS records, которые формирует этот набор.

- [`net.discovery\mdns_answer_get_record_count`](../../docs/core_catalog/bindings/net.lm2#L5050)

  **Форма вызова [`mdns_answer_get_record_count`](../../docs/core_catalog/bindings/net.lm2#L5050):**

  ```lm2
  net.discovery\mdns\mdns_answer_get_record_count(input_records input_record_count)
  ```

  <a id="worked-capi_bc5da6d05ca907af"></a>
  **Пример на LMX · `mdns_answer_get_record_count`**

  Сравним результат `mdns_answer_get_record_count` с порогом 16, включая саму границу.

  ```lm2
  measured :uint16_t net.discovery\mdns\mdns_answer_get_record_count(records record_count)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [mdns.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1349) · [LMX adapter: net.lm2:5043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5043)

  Источник: [mdns.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1349) · [LMX adapter: net.lm2:5043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5043)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_bc5da6d05ca907af).

  <a id="reading-method-capi_bc5da6d05ca907af"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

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

- [`net.discovery\mdns_announce_multicast`](../../docs/core_catalog/bindings/net.lm2#L4773)

  Отправьте переменное многоадресное объявление mDNS (в качестве незапрошенного ответа) с переменным количеством record. buffer должен быть выровнен по bit 32. Возвращает 0 в случае успеха или <0 в случае ошибки. Используйте это при запуске службы, чтобы объявить о своем instance в локальной сети.

  **Форма вызова [`mdns_announce_multicast`](../../docs/core_catalog/bindings/net.lm2#L4773):**

  ```lm2
  net.discovery\mdns\mdns_announce_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  **Реализация в заголовке:** [mdns.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1485) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4750)

  Источник: [mdns.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-287) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4750) · [mdns.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-291) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4750)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_a84d9e26160c5561).

  <a id="reading-method-capi_a84d9e26160c5561"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_discovery_recv`](../../docs/core_catalog/bindings/net.lm2#L4676)

  Получайте одноадресные ответы на DNS-SD , отправленные с помощью mdns_discovery_send. Любые данные будут переданы в данный callback для анализа. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных ответов.

  **Форма вызова [`mdns_discovery_recv`](../../docs/core_catalog/bindings/net.lm2#L4676):**

  ```lm2
  net.discovery\mdns\mdns_discovery_recv(input_sock input_buffer input_capacity input_callback input_user_data)
  ```

  **Реализация в заголовке:** [mdns.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-879) · [LMX adapter: net.lm2:4658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4658)

  Источник: [mdns.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-228) · [LMX adapter: net.lm2:4658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4658) · [mdns.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-232) · [LMX adapter: net.lm2:4658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4658)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_da7693767397058a).

  <a id="reading-method-capi_da7693767397058a"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_discovery_send`](../../docs/core_catalog/bindings/net.lm2#L4350)

  Отправьте многоадресный запрос DNS-SD reqeuest на данный socket, чтобы обнаружить доступные службы. Возвращает 0 в случае успеха или <0 в случае ошибки.

  **Форма вызова [`mdns_discovery_send`](../../docs/core_catalog/bindings/net.lm2#L4350):**

  ```lm2
  net.discovery\mdns\mdns_discovery_send(input_sock)
  ```

  <a id="worked-capi_1a17c528ee5ca7a0"></a>
  **Пример на LMX · `mdns_discovery_send`**

  Сверим ответ `mdns_discovery_send` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := net.discovery\mdns\mdns_discovery_send(sock)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [mdns.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-874) · [LMX adapter: net.lm2:4343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4343)

  Источник: [mdns.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-223) · [LMX adapter: net.lm2:4343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4343) · [mdns.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-226) · [LMX adapter: net.lm2:4343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4343)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_1a17c528ee5ca7a0).

  <a id="reading-method-capi_1a17c528ee5ca7a0"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_goodbye_multicast`](../../docs/core_catalog/bindings/net.lm2#L4788)

  Отправьте переменное многоадресное объявление mDNS. Используйте это на стороне службы для удаления ресурса из локальной сети. record должны быть идентичны соответствующему объявлению.

  **Форма вызова [`mdns_goodbye_multicast`](../../docs/core_catalog/bindings/net.lm2#L4788):**

  ```lm2
  net.discovery\mdns\mdns_goodbye_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  **Реализация в заголовке:** [mdns.h:1494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1494) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4750)

  Источник: [mdns.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-295) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4750) · [mdns.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-298) · [LMX adapter: net.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4750)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_7d9b2d5a0eda1c06).

  <a id="reading-method-capi_7d9b2d5a0eda1c06"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_htonl`](../../docs/core_catalog/bindings/net.lm2#L5038)

  **Форма вызова [`mdns_htonl`](../../docs/core_catalog/bindings/net.lm2#L5038):**

  ```lm2
  net.discovery\mdns\mdns_htonl(input_data input_val)
  ```

  **Реализация в заголовке:** [mdns.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-380) · [LMX adapter: net.lm2:5031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5031)

  Источник: [mdns.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-380) · [LMX adapter: net.lm2:5031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5031)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_bc9e0d8a3104f2cc).

  <a id="reading-method-capi_bc9e0d8a3104f2cc"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_htons`](../../docs/core_catalog/bindings/net.lm2#L5026)

  **Форма вызова [`mdns_htons`](../../docs/core_catalog/bindings/net.lm2#L5026):**

  ```lm2
  net.discovery\mdns\mdns_htons(input_data input_val)
  ```

  **Реализация в заголовке:** [mdns.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-373) · [LMX adapter: net.lm2:5019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5019)

  Источник: [mdns.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-373) · [LMX adapter: net.lm2:5019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5019)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_d424090b5ccc1ee0).

  <a id="reading-method-capi_d424090b5ccc1ee0"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_multicast_send`](../../docs/core_catalog/bindings/net.lm2#L4566)

  **Форма вызова [`mdns_multicast_send`](../../docs/core_catalog/bindings/net.lm2#L4566):**

  ```lm2
  net.discovery\mdns\mdns_multicast_send(input_sock input_buffer input_size)
  ```

  **Реализация в заголовке:** [mdns.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-819) · [LMX adapter: net.lm2:4556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4556)

  Источник: [mdns.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-819) · [LMX adapter: net.lm2:4556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4556)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_ea92f8e9c5dd89c4).

  <a id="reading-method-capi_ea92f8e9c5dd89c4"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_ntohl`](../../docs/core_catalog/bindings/net.lm2#L4338)

  **Форма вызова [`mdns_ntohl`](../../docs/core_catalog/bindings/net.lm2#L4338):**

  ```lm2
  net.discovery\mdns\mdns_ntohl(input_data)
  ```

  **Реализация в заголовке:** [mdns.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-366) · [LMX adapter: net.lm2:4333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4333)

  Источник: [mdns.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-366) · [LMX adapter: net.lm2:4333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4333)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_378426872175fead).

  <a id="reading-method-capi_378426872175fead"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_ntohs`](../../docs/core_catalog/bindings/net.lm2#L4329)

  Реализации

  **Форма вызова [`mdns_ntohs`](../../docs/core_catalog/bindings/net.lm2#L4329):**

  ```lm2
  net.discovery\mdns\mdns_ntohs(input_data)
  ```

  **Реализация в заголовке:** [mdns.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-359) · [LMX adapter: net.lm2:4323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4323)

  Источник: [mdns.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-356) · [LMX adapter: net.lm2:4323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4323) · [mdns.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-359) · [LMX adapter: net.lm2:4323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4323)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_37a84d2fbf02d1ca).

  <a id="reading-method-capi_37a84d2fbf02d1ca"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L4690)

  Прослушивайте входящие запросы многоадресной рассылки DNS-SD  и mDNS. socket должен был быть открыт на порту MDNS_PORT с помощью одной из function открытия или настройки socket mdns. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных запросов.

  **Форма вызова [`mdns_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L4690):**

  ```lm2
  net.discovery\mdns\mdns_socket_listen(input_sock input_buffer input_capacity input_callback input_user_data)
  ```

  **Реализация в заголовке:** [mdns.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-983) · [LMX adapter: net.lm2:4658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4658)

  Источник: [mdns.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-215) · [LMX adapter: net.lm2:4658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4658) · [mdns.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-220) · [LMX adapter: net.lm2:4658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4658)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_46072de6decf85ed).

  <a id="reading-method-capi_46072de6decf85ed"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_socket_open_ipv4`](../../docs/core_catalog/bindings/net.lm2#L5110)

  mDNS/DNS-SD публичный API

  **Форма вызова [`mdns_socket_open_ipv4`](../../docs/core_catalog/bindings/net.lm2#L5110):**

  ```lm2
  net.discovery\mdns\mdns_socket_open_ipv4(input_saddr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Откройте и настройте socket IPv4 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для INADDR_ANY. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

  </details>

  **Реализация в заголовке:** [mdns.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-387) · [LMX adapter: net.lm2:5103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5103)

  Источник: [mdns.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-177) · [LMX adapter: net.lm2:5103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5103) · [mdns.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-185) · [LMX adapter: net.lm2:5103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5103)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_1f6234831ce23796).

  <a id="reading-method-capi_1f6234831ce23796"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_socket_open_ipv6`](../../docs/core_catalog/bindings/net.lm2#L5125)

  Откройте и настройте socket IPv6 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для in6addr_any. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

  **Форма вызова [`mdns_socket_open_ipv6`](../../docs/core_catalog/bindings/net.lm2#L5125):**

  ```lm2
  net.discovery\mdns\mdns_socket_open_ipv6(input_saddr)
  ```

  **Реализация в заголовке:** [mdns.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-451) · [LMX adapter: net.lm2:5115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5115)

  Источник: [mdns.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-195) · [LMX adapter: net.lm2:5115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5115) · [mdns.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-201) · [LMX adapter: net.lm2:5115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5115)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_8717cb23910b640f).

  <a id="reading-method-capi_8717cb23910b640f"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_string_equal`](../../docs/core_catalog/bindings/net.lm2#L4415)

  Сравните, равны ли две string. Если string равны, возвращается >0, а переменные offset обновляются до конца соответствующих string. Если string не равны, возвращается 0, а переменные offset не обновляются.

  **Форма вызова [`mdns_string_equal`](../../docs/core_catalog/bindings/net.lm2#L4415):**

  ```lm2
  net.discovery\mdns\mdns_string_equal(input_buffer_lhs input_size_lhs input_ofs_lhs input_buffer_rhs input_size_rhs input_ofs_rhs)
  ```

  **Реализация в заголовке:** [mdns.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-583) · [LMX adapter: net.lm2:4397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4397)

  Источник: [mdns.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-341) · [LMX adapter: net.lm2:4397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4397) · [mdns.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-345) · [LMX adapter: net.lm2:4397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4397)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_8e59e636acd9c41b).

  <a id="reading-method-capi_8e59e636acd9c41b"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_string_extract`](../../docs/core_catalog/bindings/net.lm2#L4436)

  Внутренние function

  **Форма вызова [`mdns_string_extract`](../../docs/core_catalog/bindings/net.lm2#L4436):**

  ```lm2
  net.discovery\mdns\mdns_string_extract(input_buffer input_size input_offset input_str input_capacity)
  ```

  **Реализация в заголовке:** [mdns.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-624) · [LMX adapter: net.lm2:4420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4420)

  Источник: [mdns.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-330) · [LMX adapter: net.lm2:4420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4420) · [mdns.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-333) · [LMX adapter: net.lm2:4420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4420)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_642a96e44e5c447d).

  <a id="reading-method-capi_642a96e44e5c447d"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_string_find`](../../docs/core_catalog/bindings/net.lm2#L4376)

  **Форма вызова [`mdns_string_find`](../../docs/core_catalog/bindings/net.lm2#L4376):**

  ```lm2
  net.discovery\mdns\mdns_string_find(input_str input_length input_c input_offset)
  ```

  **Реализация в заголовке:** [mdns.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-720) · [LMX adapter: net.lm2:4364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4364)

  Источник: [mdns.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-339) · [LMX adapter: net.lm2:4364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4364)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_884a7667dd951244).

  <a id="reading-method-capi_884a7667dd951244"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_string_make`](../../docs/core_catalog/bindings/net.lm2#L4920)

  **Форма вызова [`mdns_string_make`](../../docs/core_catalog/bindings/net.lm2#L4920):**

  ```lm2
  net.discovery\mdns\mdns_string_make(input_buffer input_capacity input_data input_name input_length input_string_table)
  ```

  **Реализация в заголовке:** [mdns.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-738) · [LMX adapter: net.lm2:4903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4903)

  Источник: [mdns.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-349) · [LMX adapter: net.lm2:4903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4903)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_b09883d699f0366e).

  <a id="reading-method-capi_b09883d699f0366e"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

  <a id="scenario-more_systems_mdns_name"></a>
  **Упаковать доменное имя в формат mDNS**

  Имя printer.local. передаётся как цепочка меток с длинами, а не как обычная строка. Запишем его в буфер без отправки пакета.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMdnsName:
      return: int
      run:
          wire :[64]uchar
          decoded :[64]char
          standard.memset(@wire[0] 0 64)
          offset :size_t 0
          end :@ net.discovery\mdns\mdns_string_make(@wire[0] 64 @wire[0] "printer.local." 14 0)
          standard.assert(end = @wire[15] && wire[0] = 7 && wire[8] = 5 && wire[14] = 0)
          name :net.discovery\mdns\mdns_string_t net.discovery\mdns\mdns_string_extract(@wire[0] 15 @offset @decoded[0] 64)
          standard.assert(name\length = 14 && standard.memcmp(name\str "printer.local." 14) = 0)
          standard.assert(offset = 15)
          standard.puts("mDNS name: printer.local.; wire bytes = 15")
          return: 0
  ```

  Обратное чтение возвращает исходное имя, а смещение сдвигается ровно за завершающий нулевой байт.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mdns_name.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mdns_name.lm3&lang=ru&ref=main#line-1)

- [`net.discovery\mdns_string_make_ref`](../../docs/core_catalog/bindings/net.lm2#L5014)

  **Форма вызова [`mdns_string_make_ref`](../../docs/core_catalog/bindings/net.lm2#L5014):**

  ```lm2
  net.discovery\mdns\mdns_string_make_ref(input_data input_capacity input_ref_offset)
  ```

  **Реализация в заголовке:** [mdns.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-731) · [LMX adapter: net.lm2:5006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5006)

  Источник: [mdns.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-731) · [LMX adapter: net.lm2:5006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5006)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_bed42eb848210876).

  <a id="reading-method-capi_bed42eb848210876"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_string_skip`](../../docs/core_catalog/bindings/net.lm2#L4392)

  **Форма вызова [`mdns_string_skip`](../../docs/core_catalog/bindings/net.lm2#L4392):**

  ```lm2
  net.discovery\mdns\mdns_string_skip(input_buffer input_size input_offset)
  ```

  **Реализация в заголовке:** [mdns.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-563) · [LMX adapter: net.lm2:4381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4381)

  Источник: [mdns.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-336) · [LMX adapter: net.lm2:4381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4381)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_32f779f0e904eadb).

  <a id="reading-method-capi_32f779f0e904eadb"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_string_table_add`](../../docs/core_catalog/bindings/net.lm2#L5098)

  **Форма вызова [`mdns_string_table_add`](../../docs/core_catalog/bindings/net.lm2#L5098):**

  ```lm2
  net.discovery\mdns\mdns_string_table_add(input_string_table input_offset)
  ```

  **Реализация в заголовке:** [mdns.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-706) · [LMX adapter: net.lm2:5090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5090)

  Источник: [mdns.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-706) · [LMX adapter: net.lm2:5090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5090)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_402df844843cc741).

  <a id="reading-method-capi_402df844843cc741"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_string_table_find`](../../docs/core_catalog/bindings/net.lm2#L5085)

  **Форма вызова [`mdns_string_table_find`](../../docs/core_catalog/bindings/net.lm2#L5085):**

  ```lm2
  net.discovery\mdns\mdns_string_table_find(input_string_table input_buffer input_capacity input_str input_first_length input_total_length)
  ```

  **Реализация в заголовке:** [mdns.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-662) · [LMX adapter: net.lm2:5068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5068)

  Источник: [mdns.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-353) · [LMX adapter: net.lm2:5068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5068)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_86c71b9670a73bb6).

  <a id="reading-method-capi_86c71b9670a73bb6"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_unicast_send`](../../docs/core_catalog/bindings/net.lm2#L4585)

  **Форма вызова [`mdns_unicast_send`](../../docs/core_catalog/bindings/net.lm2#L4585):**

  ```lm2
  net.discovery\mdns\mdns_unicast_send(input_sock input_address input_address_size input_buffer input_size)
  ```

  **Реализация в заголовке:** [mdns.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-810) · [LMX adapter: net.lm2:4571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4571)

  Источник: [mdns.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-810) · [LMX adapter: net.lm2:4571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4571)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_934c8b2d08754182).

  <a id="reading-method-capi_934c8b2d08754182"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

<a id="example-capi_37a84d2fbf02d1ca"></a>
#### Пример на LMX · `mdns_ntohs`

В сообщении DNS старший байт числа идёт первым. Прочитаем два байта `12 34` в шестнадцатеричной записи.

```lm2
DnsNumber:
    const: bytes :@
    return: uint16_t
    run:
        return: net.discovery\mdns\mdns_ntohs(bytes)
```

Получаем число `0x1234`, или 4660. Это значение уже можно использовать в вычислениях.

[`mdns_ntohs`](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_37a84d2fbf02d1ca) · [Исходные данные](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2#L60)

**Практические примеры**

- [Упаковать доменное имя в формат mDNS](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#scenario-more_systems_mdns_name)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `rawdata`, `size`, `offset` | Исходный DNS-пакет, его размер и байтовое смещение следующей метки имени. |
| `val` | Байт длины/типа метки: is_string_ref проверяет признак сжатой ссылки. |

- [`net.discovery\mdns_get_next_substring`](../../docs/core_catalog/bindings/net.lm2#L4450)

  **Форма вызова [`mdns_get_next_substring`](../../docs/core_catalog/bindings/net.lm2#L4450):**

  ```lm2
  net.discovery\mdns\mdns_get_next_substring(input_rawdata input_size input_offset)
  ```

  **Реализация в заголовке:** [mdns.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-529) · [LMX adapter: net.lm2:4441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4441)

  Источник: [mdns.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-529) · [LMX adapter: net.lm2:4441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4441)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_2c56395c37e49ceb).

  <a id="reading-method-capi_2c56395c37e49ceb"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_is_string_ref`](../../docs/core_catalog/bindings/net.lm2#L5135)

  **Форма вызова [`mdns_is_string_ref`](../../docs/core_catalog/bindings/net.lm2#L5135):**

  ```lm2
  net.discovery\mdns\mdns_is_string_ref(input_val)
  ```

  <a id="worked-capi_86bb8d8fb1a9f919"></a>
  **Пример на LMX · `mdns_is_string_ref`**

  Сохраним ответ `mdns_is_string_ref` и отметим его в счётчике истинных ответов.

  ```lm2
  int:
      matches := 0, flag := net.discovery\mdns\mdns_is_string_ref(val)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [mdns.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-524) · [LMX adapter: net.lm2:5130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5130)

  Источник: [mdns.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-524) · [LMX adapter: net.lm2:5130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5130)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_86bb8d8fb1a9f919).

  <a id="reading-method-capi_86bb8d8fb1a9f919"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`sock` — mDNS socket, который требуется закрыть.

- [`net.discovery\mdns_socket_close`](../../docs/core_catalog/bindings/net.lm2#L4359)

  Закройте socket, открытый с помощью mdns_socket_open_ipv4 и mdns_socket_open_ipv6.

  **Форма вызова [`mdns_socket_close`](../../docs/core_catalog/bindings/net.lm2#L4359):**

  ```lm2
  net.discovery\mdns\mdns_socket_close(input_sock)
  ```

  <a id="worked-capi_3fddaf01b5767298"></a>
  **Пример на LMX · `mdns_socket_close`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      net.discovery\mdns\mdns_socket_close(sock)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `mdns_socket_close`.

  **Реализация в заголовке:** [mdns.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-515) · [LMX adapter: net.lm2:4354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4354)

  Источник: [mdns.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-211) · [LMX adapter: net.lm2:4354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4354) · [mdns.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-213) · [LMX adapter: net.lm2:4354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4354)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_3fddaf01b5767298).

  <a id="reading-method-capi_3fddaf01b5767298"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`sock` — открытый socket; `saddr` задаёт локальный IPv4/IPv6 address для настройки mDNS multicast.

- [`net.discovery\mdns_socket_setup_ipv4`](../../docs/core_catalog/bindings/net.lm2#L4847)

  Настройте уже открытый socket IPv4 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для INADDR_ANY. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

  **Форма вызова [`mdns_socket_setup_ipv4`](../../docs/core_catalog/bindings/net.lm2#L4847):**

  ```lm2
  net.discovery\mdns\mdns_socket_setup_ipv4(input_sock input_saddr)
  ```

  <a id="worked-capi_f95f9e332768de1b"></a>
  **Пример на LMX · `mdns_socket_setup_ipv4`**

  Сверим ответ `mdns_socket_setup_ipv4` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := net.discovery\mdns\mdns_socket_setup_ipv4(sock saddr)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [mdns.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-399) · [LMX adapter: net.lm2:4835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4835)

  Источник: [mdns.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-187) · [LMX adapter: net.lm2:4835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4835) · [mdns.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-193) · [LMX adapter: net.lm2:4835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4835)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_f95f9e332768de1b).

  <a id="reading-method-capi_f95f9e332768de1b"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

- [`net.discovery\mdns_socket_setup_ipv6`](../../docs/core_catalog/bindings/net.lm2#L4864)

  Настройте уже открытый socket IPv6 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для in6addr_any. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

  **Форма вызова [`mdns_socket_setup_ipv6`](../../docs/core_catalog/bindings/net.lm2#L4864):**

  ```lm2
  net.discovery\mdns\mdns_socket_setup_ipv6(input_sock input_saddr)
  ```

  **Реализация в заголовке:** [mdns.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-463) · [LMX adapter: net.lm2:4852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4852)

  Источник: [mdns.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-203) · [LMX adapter: net.lm2:4852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4852) · [mdns.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-209) · [LMX adapter: net.lm2:4852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4852)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_33d90b6d763b00af).

  <a id="reading-method-capi_33d90b6d763b00af"></a>

  [По теме: Как DNS и mDNS связывают имена, addresses и services](../read.html?doc=html/reading/names-addresses.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
