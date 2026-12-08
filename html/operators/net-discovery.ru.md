# Обнаружение сетевых служб

Обнаружение сетевых служб — библиотека mdns.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\discovery`.

Обнаружение сервисов использует DNS-записи в локальном обмене. Приложение формирует запрос или объявление, отправляет его через сокет и разбирает найденные записи; имя сервиса, адрес и порт задают разные части результата.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| mdns | [Справка](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L4299) | Поиск служб в локальной сети и обработка пакетов Multicast DNS. |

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

- [`net\discovery\mdns_answer_add_question_unicast`](../../docs/core_catalog/bindings/net.lm2#L5060)

  **Форма вызова [`mdns_answer_add_question_unicast`](../../docs/core_catalog/bindings/net.lm2#L5060):**

  ```lm2
  net\discovery\mdns\mdns_answer_add_question_unicast(input_buffer input_capacity input_data input_record_type input_name input_name_length input_string_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1195)

  Источник: [mdns.h:1195](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1195)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_ec2f65bceca4d6f8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_answer_add_question_unicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1195)

- [`net\discovery\mdns_answer_add_record`](../../docs/core_catalog/bindings/net.lm2#L5029)

  **Форма вызова [`mdns_answer_add_record`](../../docs/core_catalog/bindings/net.lm2#L5029):**

  ```lm2
  net\discovery\mdns\mdns_answer_add_record(input_buffer input_capacity input_data input_record input_string_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1229)

  Источник: [mdns.h:1229](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1229)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_efea4498a780a29f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_answer_add_record](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1229)

- [`net\discovery\mdns_answer_add_record_header`](../../docs/core_catalog/bindings/net.lm2#L5038)

  **Форма вызова [`mdns_answer_add_record_header`](../../docs/core_catalog/bindings/net.lm2#L5038):**

  ```lm2
  net\discovery\mdns\mdns_answer_add_record_header(input_buffer input_capacity input_data input_record input_string_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1212)

  Источник: [mdns.h:1212](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1212)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_b05b0d71f487e44f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_answer_add_record_header](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1212)

- [`net\discovery\mdns_answer_add_txt_record`](../../docs/core_catalog/bindings/net.lm2#L5084)

  **Форма вызова [`mdns_answer_add_txt_record`](../../docs/core_catalog/bindings/net.lm2#L5084):**

  ```lm2
  net\discovery\mdns\mdns_answer_add_txt_record(input_buffer input_capacity input_data input_records input_record_count input_rclass input_ttl input_string_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1299)

  Источник: [mdns.h:1299](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1299)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_d7ade5cc4a9564e6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_answer_add_txt_record](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1299)

- [`net\discovery\mdns_answer_multicast_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L4848)

  **Форма вызова [`mdns_answer_multicast_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L4848):**

  ```lm2
  net\discovery\mdns\mdns_answer_multicast_rclass_ttl(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count input_rclass input_ttl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1427)

  Источник: [mdns.h:1427](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1427)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_0ab316597d6a7642).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_answer_multicast_rclass_ttl](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1427)

- [`net\discovery\mdns_multiquery_send`](../../docs/core_catalog/bindings/net.lm2#L4929)

  Отправьте многоадресный запрос mDNS на указанный socket для заданных имен служб. Предоставленный buffer будет использоваться для построения packet запроса и должен быть выровнен по bit 32. Для запроса ID можно установить ненулевое значение для фильтрации ответов, однако в RFC указано, что для запроса ID должно быть установлено значение 0 для многоадресных запросов. Каждый дополнительный запрос имени службы состоит из тройки — type record (mdns_record_type_t), pointer string имени (const char*) и длины имени (size_t). Список переменных argument должен завершаться record type 0. Запрос запросит одноадресный ответ, если socket привязан к временному порту, или многоадресный ответ, если socket mDNS привязан к порту 5353. Возвращает использованный запрос ID или <0 в случае ошибки.

  **Форма вызова [`mdns_multiquery_send`](../../docs/core_catalog/bindings/net.lm2#L4929):**

  ```lm2
  net\discovery\mdns\mdns_multiquery_send(input_sock input_query input_count input_buffer input_capacity input_query_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1074)

  Источник: [mdns.h:245](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L245) · [mdns.h:254](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_5571ffa97b189815).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_multiquery_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L254)

- [`net\discovery\mdns_query_answer_multicast`](../../docs/core_catalog/bindings/net.lm2#L4905)

  Отправьте переменный многоадресный ответ на запрос mDNS на любой вопрос с переменным количеством record. Используйте верхний bit field class запроса (MDNS_UNICAST_RESPONSE) в полученном запросе, чтобы определить, должен ли ответ быть отправлен одноадресно (bit установлен) или многоадресно (bit не установлен). buffer должен быть выровнен по bit 32. Возвращает 0 в случае успеха или <0 в случае ошибки.

  **Форма вызова [`mdns_query_answer_multicast`](../../docs/core_catalog/bindings/net.lm2#L4905):**

  ```lm2
  net\discovery\mdns\mdns_query_answer_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1476)

  Источник: [mdns.h:278](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L278) · [mdns.h:283](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_981c2be807c5abac).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_query_answer_multicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L283)

- [`net\discovery\mdns_query_answer_unicast`](../../docs/core_catalog/bindings/net.lm2#L4737)

  Отправьте переменный одноадресный ответ на запрос mDNS на любой вопрос с переменным количеством record на указанный адрес. Используйте верхний bit field class запроса (MDNS_UNICAST_RESPONSE) в полученном запросе, чтобы определить, должен ли ответ быть отправлен одноадресно (bit установлен) или многоадресно (bit не установлен). buffer должен быть выровнен по bit 32. type и имя record должны соответствовать данным из полученного запроса. Возвращает 0 в случае успеха или <0 в случае ошибки.

  **Форма вызова [`mdns_query_answer_unicast`](../../docs/core_catalog/bindings/net.lm2#L4737):**

  ```lm2
  net\discovery\mdns\mdns_query_answer_unicast(input_sock input_address input_address_size input_buffer input_capacity input_query_id input_record_type input_name input_name_length input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1363)

  Источник: [mdns.h:266](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L266) · [mdns.h:272](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_2cc0bd03e586fe76).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_query_answer_unicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L272)

- [`net\discovery\mdns_query_recv`](../../docs/core_catalog/bindings/net.lm2#L4820)

  Получайте одноадресные ответы на запрос mDNS, отправленный с помощью mdns_[multi]query_send, при необходимости отфильтровывая любые ответы, не соответствующие данному запросу ID. Установите для запроса ID значение 0, чтобы проанализировать все ответы, даже если он не соответствует запросу ID, установленному в конкретном запросе. Любые данные будут переданы в данный callback для анализа. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных ответов.

  **Форма вызова [`mdns_query_recv`](../../docs/core_catalog/bindings/net.lm2#L4820):**

  ```lm2
  net\discovery\mdns\mdns_query_recv(input_sock input_buffer input_capacity input_callback input_user_data input_query_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1128)

  Источник: [mdns.h:257](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L257) · [mdns.h:263](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_72f6900ad2547067).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_query_recv](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L263)

- [`net\discovery\mdns_query_send`](../../docs/core_catalog/bindings/net.lm2#L4763)

  Отправьте многоадресный запрос mDNS на указанный socket для данного имени службы. Предоставленный buffer будет использоваться для построения packet запроса и должен быть выровнен по bit 32. Для запроса ID можно установить ненулевое значение для фильтрации ответов, однако в RFC указано, что для запроса ID должно быть установлено значение 0 для многоадресных запросов. Запрос запросит одноадресный ответ, если socket привязан к временному порту, или многоадресный ответ, если socket mDNS привязан к порту 5353. Возвращает использованный запрос ID или <0 в случае ошибки.

  **Форма вызова [`mdns_query_send`](../../docs/core_catalog/bindings/net.lm2#L4763):**

  ```lm2
  net\discovery\mdns\mdns_query_send(input_sock input_type input_name input_length input_buffer input_capacity input_query_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1064)

  Источник: [mdns.h:235](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L235) · [mdns.h:242](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_780cb7c04ca944dc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_query_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L242)

- [`net\discovery\mdns_record_parse_a`](../../docs/core_catalog/bindings/net.lm2#L4646)

  Анализ record A, возвращает адрес IPv4 в record.

  **Форма вызова [`mdns_record_parse_a`](../../docs/core_catalog/bindings/net.lm2#L4646):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_a(input_buffer input_size input_offset input_length input_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1536)

  Источник: [mdns.h:314](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L314) · [mdns.h:316](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_a74f2a5478d19ca2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_record_parse_a](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L316)

- [`net\discovery\mdns_record_parse_aaaa`](../../docs/core_catalog/bindings/net.lm2#L4665)

  Анализ record AAAA, возвращает IPv6-адрес в record.

  **Форма вызова [`mdns_record_parse_aaaa`](../../docs/core_catalog/bindings/net.lm2#L4665):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_aaaa(input_buffer input_size input_offset input_length input_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1549)

  Источник: [mdns.h:319](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L319) · [mdns.h:321](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_200d23e2526dfe95).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_record_parse_aaaa](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L321)

- [`net\discovery\mdns_record_parse_ptr`](../../docs/core_catalog/bindings/net.lm2#L4605)

  function анализа record

  **Форма вызова [`mdns_record_parse_ptr`](../../docs/core_catalog/bindings/net.lm2#L4605):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_ptr(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1504)

  Источник: [mdns.h:302](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L302) · [mdns.h:306](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_f136557c653d82f0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_record_parse_ptr](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L306)

- [`net\discovery\mdns_record_parse_srv`](../../docs/core_catalog/bindings/net.lm2#L4585)

  Анализирует record SRV, возвращает приоритет, вес, порт и имя в record.

  **Форма вызова [`mdns_record_parse_srv`](../../docs/core_catalog/bindings/net.lm2#L4585):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_srv(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1514)

  Источник: [mdns.h:309](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L309) · [mdns.h:311](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L311)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_3863965362d81c3a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_record_parse_srv](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L311)

- [`net\discovery\mdns_record_parse_txt`](../../docs/core_catalog/bindings/net.lm2#L4627)

  Анализирует record TXT, возвращает количество проанализированных record ключ=значение и сохраняет пары ключ-значение в предоставленном buffer.

  **Форма вызова [`mdns_record_parse_txt`](../../docs/core_catalog/bindings/net.lm2#L4627):**

  ```lm2
  net\discovery\mdns\mdns_record_parse_txt(input_buffer input_size input_offset input_length input_records input_capacity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1562)

  Источник: [mdns.h:324](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L324) · [mdns.h:327](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_d68661b4cf425fb7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_record_parse_txt](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L327)

- [`net\discovery\mdns_record_update_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L5147)

  **Форма вызова [`mdns_record_update_rclass_ttl`](../../docs/core_catalog/bindings/net.lm2#L5147):**

  ```lm2
  net\discovery\mdns\mdns_record_update_rclass_ttl(input_record input_rclass input_ttl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1287)

  Источник: [mdns.h:1287](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1287)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_bc34ebced1b41a21).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_record_update_rclass_ttl](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1287)

- [`net\discovery\mdns_records_parse`](../../docs/core_catalog/bindings/net.lm2#L4991)

  **Форма вызова [`mdns_records_parse`](../../docs/core_catalog/bindings/net.lm2#L4991):**

  ```lm2
  net\discovery\mdns\mdns_records_parse(input_sock input_from input_addrlen input_buffer input_size input_offset input_type input_query_id input_records input_callback input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-776)

  Источник: [mdns.h:776](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L776)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_899e7ffb87dd17c0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_records_parse](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L776)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`records` — массив записей ответа, `record_count` — число его элементов; результат сообщает число DNS records, которые формирует этот набор.

- [`net\discovery\mdns_answer_get_record_count`](../../docs/core_catalog/bindings/net.lm2#L5134)

  **Форма вызова [`mdns_answer_get_record_count`](../../docs/core_catalog/bindings/net.lm2#L5134):**

  ```lm2
  net\discovery\mdns\mdns_answer_get_record_count(input_records input_record_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1349)

  Источник: [mdns.h:1349](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1349)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_bc5da6d05ca907af).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_answer_get_record_count](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1349)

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

- [`net\discovery\mdns_announce_multicast`](../../docs/core_catalog/bindings/net.lm2#L4875)

  Отправьте переменное многоадресное объявление mDNS (в качестве незапрошенного ответа) с переменным количеством record. buffer должен быть выровнен по bit 32. Возвращает 0 в случае успеха или <0 в случае ошибки. Используйте это при запуске службы, чтобы объявить о своем instance в локальной сети.

  **Форма вызова [`mdns_announce_multicast`](../../docs/core_catalog/bindings/net.lm2#L4875):**

  ```lm2
  net\discovery\mdns\mdns_announce_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1485)

  Источник: [mdns.h:287](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L287) · [mdns.h:291](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_a84d9e26160c5561).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_announce_multicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L291)

- [`net\discovery\mdns_discovery_recv`](../../docs/core_catalog/bindings/net.lm2#L4784)

  Получайте одноадресные ответы на DNS-SD , отправленные с помощью mdns_discovery_send. Любые данные будут переданы в данный callback для анализа. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных ответов.

  **Форма вызова [`mdns_discovery_recv`](../../docs/core_catalog/bindings/net.lm2#L4784):**

  ```lm2
  net\discovery\mdns\mdns_discovery_recv(input_sock input_buffer input_capacity input_callback input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-879)

  Источник: [mdns.h:228](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L228) · [mdns.h:232](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_da7693767397058a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_discovery_recv](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L232)

- [`net\discovery\mdns_discovery_send`](../../docs/core_catalog/bindings/net.lm2#L4379)

  Отправьте многоадресный запрос DNS-SD reqeuest на данный socket, чтобы обнаружить доступные службы. Возвращает 0 в случае успеха или <0 в случае ошибки.

  **Форма вызова [`mdns_discovery_send`](../../docs/core_catalog/bindings/net.lm2#L4379):**

  ```lm2
  net\discovery\mdns\mdns_discovery_send(input_sock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-874)

  Источник: [mdns.h:223](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L223) · [mdns.h:226](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_1a17c528ee5ca7a0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_discovery_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L226)

- [`net\discovery\mdns_goodbye_multicast`](../../docs/core_catalog/bindings/net.lm2#L4889)

  Отправьте переменное многоадресное объявление mDNS. Используйте это на стороне службы для удаления ресурса из локальной сети. record должны быть идентичны соответствующему объявлению.

  **Форма вызова [`mdns_goodbye_multicast`](../../docs/core_catalog/bindings/net.lm2#L4889):**

  ```lm2
  net\discovery\mdns\mdns_goodbye_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:1494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1494)

  Источник: [mdns.h:295](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L295) · [mdns.h:298](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_7d9b2d5a0eda1c06).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_goodbye_multicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L298)

- [`net\discovery\mdns_htonl`](../../docs/core_catalog/bindings/net.lm2#L5122)

  **Форма вызова [`mdns_htonl`](../../docs/core_catalog/bindings/net.lm2#L5122):**

  ```lm2
  net\discovery\mdns\mdns_htonl(input_data input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-380)

  Источник: [mdns.h:380](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_bc9e0d8a3104f2cc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_htonl](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L380)

- [`net\discovery\mdns_htons`](../../docs/core_catalog/bindings/net.lm2#L5110)

  **Форма вызова [`mdns_htons`](../../docs/core_catalog/bindings/net.lm2#L5110):**

  ```lm2
  net\discovery\mdns\mdns_htons(input_data input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-373)

  Источник: [mdns.h:373](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_d424090b5ccc1ee0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_htons](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L373)

- [`net\discovery\mdns_multicast_send`](../../docs/core_catalog/bindings/net.lm2#L4679)

  **Форма вызова [`mdns_multicast_send`](../../docs/core_catalog/bindings/net.lm2#L4679):**

  ```lm2
  net\discovery\mdns\mdns_multicast_send(input_sock input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-819)

  Источник: [mdns.h:819](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L819)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_ea92f8e9c5dd89c4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_multicast_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L819)

- [`net\discovery\mdns_ntohl`](../../docs/core_catalog/bindings/net.lm2#L4367)

  **Форма вызова [`mdns_ntohl`](../../docs/core_catalog/bindings/net.lm2#L4367):**

  ```lm2
  net\discovery\mdns\mdns_ntohl(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-366)

  Источник: [mdns.h:366](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_378426872175fead).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_ntohl](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L366)

- [`net\discovery\mdns_ntohs`](../../docs/core_catalog/bindings/net.lm2#L4358)

  Реализации

  **Форма вызова [`mdns_ntohs`](../../docs/core_catalog/bindings/net.lm2#L4358):**

  ```lm2
  net\discovery\mdns\mdns_ntohs(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-359)

  Источник: [mdns.h:356](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L356) · [mdns.h:359](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L359)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_37a84d2fbf02d1ca).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_ntohs](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L359)

- [`net\discovery\mdns_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L4796)

  Прослушивайте входящие запросы многоадресной рассылки DNS-SD  и mDNS. socket должен был быть открыт на порту MDNS_PORT с помощью одной из function открытия или настройки socket mdns. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных запросов.

  **Форма вызова [`mdns_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L4796):**

  ```lm2
  net\discovery\mdns\mdns_socket_listen(input_sock input_buffer input_capacity input_callback input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-983)

  Источник: [mdns.h:215](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L215) · [mdns.h:220](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L220)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_46072de6decf85ed).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_socket_listen](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L220)

- [`net\discovery\mdns_socket_open_ipv4`](../../docs/core_catalog/bindings/net.lm2#L5189)

  mDNS/DNS-SD публичный API

  **Форма вызова [`mdns_socket_open_ipv4`](../../docs/core_catalog/bindings/net.lm2#L5189):**

  ```lm2
  net\discovery\mdns\mdns_socket_open_ipv4(input_saddr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-387)

  Источник: [mdns.h:177](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L177) · [mdns.h:185](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_1f6234831ce23796).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_socket_open_ipv4](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L185)

- [`net\discovery\mdns_socket_open_ipv6`](../../docs/core_catalog/bindings/net.lm2#L5203)

  Откройте и настройте socket IPv6 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для in6addr_any. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

  **Форма вызова [`mdns_socket_open_ipv6`](../../docs/core_catalog/bindings/net.lm2#L5203):**

  ```lm2
  net\discovery\mdns\mdns_socket_open_ipv6(input_saddr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-451)

  Источник: [mdns.h:195](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L195) · [mdns.h:201](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_8717cb23910b640f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_socket_open_ipv6](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L201)

- [`net\discovery\mdns_string_equal`](../../docs/core_catalog/bindings/net.lm2#L4531)

  Сравните, равны ли две string. Если string равны, возвращается >0, а переменные offset обновляются до конца соответствующих string. Если string не равны, возвращается 0, а переменные offset не обновляются.

  **Форма вызова [`mdns_string_equal`](../../docs/core_catalog/bindings/net.lm2#L4531):**

  ```lm2
  net\discovery\mdns\mdns_string_equal(input_buffer_lhs input_size_lhs input_ofs_lhs input_buffer_rhs input_size_rhs input_ofs_rhs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-583)

  Источник: [mdns.h:341](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L341) · [mdns.h:345](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_8e59e636acd9c41b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_string_equal](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L345)

- [`net\discovery\mdns_string_extract`](../../docs/core_catalog/bindings/net.lm2#L4550)

  Внутренние function

  **Форма вызова [`mdns_string_extract`](../../docs/core_catalog/bindings/net.lm2#L4550):**

  ```lm2
  net\discovery\mdns\mdns_string_extract(input_buffer input_size input_offset input_str input_capacity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-624)

  Источник: [mdns.h:330](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L330) · [mdns.h:333](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_642a96e44e5c447d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_string_extract](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L333)

- [`net\discovery\mdns_string_find`](../../docs/core_catalog/bindings/net.lm2#L4494)

  **Форма вызова [`mdns_string_find`](../../docs/core_catalog/bindings/net.lm2#L4494):**

  ```lm2
  net\discovery\mdns\mdns_string_find(input_str input_length input_c input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-720)

  Источник: [mdns.h:339](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L339)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_884a7667dd951244).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_string_find](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L339)

- [`net\discovery\mdns_string_make`](../../docs/core_catalog/bindings/net.lm2#L5011)

  **Форма вызова [`mdns_string_make`](../../docs/core_catalog/bindings/net.lm2#L5011):**

  ```lm2
  net\discovery\mdns\mdns_string_make(input_buffer input_capacity input_data input_name input_length input_string_table)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-738)

  Источник: [mdns.h:349](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_b09883d699f0366e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_string_make](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L349)

- [`net\discovery\mdns_string_make_ref`](../../docs/core_catalog/bindings/net.lm2#L5098)

  **Форма вызова [`mdns_string_make_ref`](../../docs/core_catalog/bindings/net.lm2#L5098):**

  ```lm2
  net\discovery\mdns\mdns_string_make_ref(input_data input_capacity input_ref_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-731)

  Источник: [mdns.h:731](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L731)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_bed42eb848210876).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_string_make_ref](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L731)

- [`net\discovery\mdns_string_skip`](../../docs/core_catalog/bindings/net.lm2#L4508)

  **Форма вызова [`mdns_string_skip`](../../docs/core_catalog/bindings/net.lm2#L4508):**

  ```lm2
  net\discovery\mdns\mdns_string_skip(input_buffer input_size input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-563)

  Источник: [mdns.h:336](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_32f779f0e904eadb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_string_skip](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L336)

- [`net\discovery\mdns_string_table_add`](../../docs/core_catalog/bindings/net.lm2#L5178)

  **Форма вызова [`mdns_string_table_add`](../../docs/core_catalog/bindings/net.lm2#L5178):**

  ```lm2
  net\discovery\mdns\mdns_string_table_add(input_string_table input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-706)

  Источник: [mdns.h:706](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L706)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_402df844843cc741).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_string_table_add](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L706)

- [`net\discovery\mdns_string_table_find`](../../docs/core_catalog/bindings/net.lm2#L5167)

  **Форма вызова [`mdns_string_table_find`](../../docs/core_catalog/bindings/net.lm2#L5167):**

  ```lm2
  net\discovery\mdns\mdns_string_table_find(input_string_table input_buffer input_capacity input_str input_first_length input_total_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-662)

  Источник: [mdns.h:353](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L353)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_86c71b9670a73bb6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_string_table_find](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L353)

- [`net\discovery\mdns_unicast_send`](../../docs/core_catalog/bindings/net.lm2#L4697)

  **Форма вызова [`mdns_unicast_send`](../../docs/core_catalog/bindings/net.lm2#L4697):**

  ```lm2
  net\discovery\mdns\mdns_unicast_send(input_sock input_address input_address_size input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-810)

  Источник: [mdns.h:810](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L810)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_934c8b2d08754182).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_unicast_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L810)

<a id="example-capi_37a84d2fbf02d1ca"></a>
#### Шаблон вызова: `net\discovery\mdns_ntohs`

Чтение DNS-байтов 0x12, 0x34 как целого 4660.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        const_void_ptr: data
        return: uint16_t
        run:
            return: net\discovery\mdns_ntohs(data)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `data` | An admitted readable two-byte region containing 18 then 52; this pointer need not be aligned to uint16_t. |

Условия этого примера:

- The input region remains readable for the call and is not retained or modified.

Проверка ожидает нативный результат: `4660`.

[Пример LMX](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/network_extra_mdns.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `rawdata`, `size`, `offset` | Исходный DNS-пакет, его размер и байтовое смещение следующей метки имени. |
| `val` | Байт длины/типа метки: is_string_ref проверяет признак сжатой ссылки. |

- [`net\discovery\mdns_get_next_substring`](../../docs/core_catalog/bindings/net.lm2#L4564)

  **Форма вызова [`mdns_get_next_substring`](../../docs/core_catalog/bindings/net.lm2#L4564):**

  ```lm2
  net\discovery\mdns\mdns_get_next_substring(input_rawdata input_size input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-529)

  Источник: [mdns.h:529](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_2c56395c37e49ceb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_get_next_substring](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L529)

- [`net\discovery\mdns_is_string_ref`](../../docs/core_catalog/bindings/net.lm2#L5233)

  **Форма вызова [`mdns_is_string_ref`](../../docs/core_catalog/bindings/net.lm2#L5233):**

  ```lm2
  net\discovery\mdns\mdns_is_string_ref(input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-524)

  Источник: [mdns.h:524](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L524)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_86bb8d8fb1a9f919).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_is_string_ref](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L524)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`sock` — mDNS socket, который требуется закрыть.

- [`net\discovery\mdns_socket_close`](../../docs/core_catalog/bindings/net.lm2#L4388)

  Закройте socket, открытый с помощью mdns_socket_open_ipv4 и mdns_socket_open_ipv6.

  **Форма вызова [`mdns_socket_close`](../../docs/core_catalog/bindings/net.lm2#L4388):**

  ```lm2
  net\discovery\mdns\mdns_socket_close(input_sock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-515)

  Источник: [mdns.h:211](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L211) · [mdns.h:213](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_3fddaf01b5767298).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_socket_close](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L213)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`sock` — открытый socket; `saddr` задаёт локальный IPv4/IPv6 address для настройки mDNS multicast.

- [`net\discovery\mdns_socket_setup_ipv4`](../../docs/core_catalog/bindings/net.lm2#L4945)

  Настройте уже открытый socket IPv4 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для INADDR_ANY. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

  **Форма вызова [`mdns_socket_setup_ipv4`](../../docs/core_catalog/bindings/net.lm2#L4945):**

  ```lm2
  net\discovery\mdns\mdns_socket_setup_ipv4(input_sock input_saddr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-399)

  Источник: [mdns.h:187](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L187) · [mdns.h:193](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_f95f9e332768de1b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_socket_setup_ipv4](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L193)

- [`net\discovery\mdns_socket_setup_ipv6`](../../docs/core_catalog/bindings/net.lm2#L4961)

  Настройте уже открытый socket IPv6 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для in6addr_any. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

  **Форма вызова [`mdns_socket_setup_ipv6`](../../docs/core_catalog/bindings/net.lm2#L4961):**

  ```lm2
  net\discovery\mdns\mdns_socket_setup_ipv6(input_sock input_saddr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mdns.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-463)

  Источник: [mdns.h:203](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L203) · [mdns.h:209](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#method-capi_33d90b6d763b00af).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_socket_setup_ipv6](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L209)

[Все группы операторов](../operators.ru.md)
