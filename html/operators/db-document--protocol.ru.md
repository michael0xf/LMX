# Протокол и сетевые потоки

Протокол и сетевые потоки — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L932) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-protocol"></a>
## Протокол и сетевые потоки

Сетевое сообщение состоит из заголовка и полей выбранного opcode. Потоки и сокеты передают его байты; функции RPC читают и заполняют поля сообщения, а не выполняют запрос к коллекции сами по себе.

### Заголовок сообщения

| Аргументы | Назначение и использование |
| --- | --- |
| `rpc` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `data`, `length`, `data_end` | Байты сообщения или BSON-последовательности с явной длиной/границей. Компрессированный payload хранится отдельно от размера исходного сообщения. |
| `op_code`, `message_length`, `request_id`, `response_to` | Поля заголовка и секций RPC: тип операции, длина, идентификаторы запроса/ответа, флаги и индекс нужной секции. |

- [`db\document\mcd_rpc_header_get_message_length`](../../docs/core_catalog/bindings/db.lm2#L9861)

  Получите field msgHeader.messageLength .

  **Форма вызова [`mcd_rpc_header_get_message_length`](../../docs/core_catalog/bindings/db.lm2#L9861):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_header_get_message_length(input_rpc)
  ```

  <a id="worked-capi_9d335bcc48452874"></a>
  **Пример на LMX · `mcd_rpc_header_get_message_length`**

  Сравним результат `mcd_rpc_header_get_message_length` с порогом 16, включая саму границу.

  ```lm2
  int32_t: measured := db\document\mongo_c_driver\mcd_rpc_header_get_message_length(rpc)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [mcd-rpc.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1654)

  Источник: [mcd-rpc.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-144) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855) · [mcd-rpc.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-146) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9d335bcc48452874).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:146 (mongo_c_driver: mcd_rpc_header_get_message_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-146) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

- [`db\document\mcd_rpc_header_get_op_code`](../../docs/core_catalog/bindings/db.lm2#L9867)

  Получите field msgHeader.opCode .

  **Форма вызова [`mcd_rpc_header_get_op_code`](../../docs/core_catalog/bindings/db.lm2#L9867):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_header_get_op_code(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно вызвать, даже если сообщение RPC находится в состоянии iovecs.

  </details>

  **Реализация C:** [mcd-rpc.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1675)

  Источник: [mcd-rpc.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-156) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855) · [mcd-rpc.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-160) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8c28ffc060025f44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:160 (mongo_c_driver: mcd_rpc_header_get_op_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-160) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

- [`db\document\mcd_rpc_header_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L9873)

  Получите field msgHeader.requestId .

  **Форма вызова [`mcd_rpc_header_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L9873):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_header_get_request_id(input_rpc)
  ```

  **Реализация C:** [mcd-rpc.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1661)

  Источник: [mcd-rpc.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-148) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855) · [mcd-rpc.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-150) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b6925fe5e7056540).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:150 (mongo_c_driver: mcd_rpc_header_get_request_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-150) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

- [`db\document\mcd_rpc_header_get_response_to`](../../docs/core_catalog/bindings/db.lm2#L9879)

  Получите field msgHeader.responseTo .

  **Форма вызова [`mcd_rpc_header_get_response_to`](../../docs/core_catalog/bindings/db.lm2#L9879):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_header_get_response_to(input_rpc)
  ```

  **Реализация C:** [mcd-rpc.c:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1668)

  Источник: [mcd-rpc.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-152) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855) · [mcd-rpc.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-154) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b2dbcd58b7798553).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:154 (mongo_c_driver: mcd_rpc_header_get_response_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-154) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

- [`db\document\mcd_rpc_header_set_message_length`](../../docs/core_catalog/bindings/db.lm2#L2644)

  Установите field msgHeader.messageLength .

  **Форма вызова [`mcd_rpc_header_set_message_length`](../../docs/core_catalog/bindings/db.lm2#L2644):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_header_set_message_length(input_rpc input_message_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает длину field как часть msgHeader.messageLength..

  </details>

  **Реализация C:** [mcd-rpc.c:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1683)

  Источник: [mcd-rpc.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-162) · [Адаптер LMX: db.lm2:2636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2636) · [mcd-rpc.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-166) · [Адаптер LMX: db.lm2:2636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2636)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_74085047935bf3f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:166 (mongo_c_driver: mcd_rpc_header_set_message_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-166) · [Адаптер LMX: db.lm2:2636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2636)

- [`db\document\mcd_rpc_header_set_op_code`](../../docs/core_catalog/bindings/db.lm2#L2699)

  Установите field msgHeader.opCode .

  **Форма вызова [`mcd_rpc_header_set_op_code`](../../docs/core_catalog/bindings/db.lm2#L2699):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_header_set_op_code(input_rpc input_op_code)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. field msgHeader.opCode  можно задать более одного раза.

  Возвращает длину field как часть msgHeader.messageLength..

  </details>

  **Реализация C:** [mcd-rpc.c:1707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1707)

  Источник: [mcd-rpc.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-180) · [Адаптер LMX: db.lm2:2691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2691) · [mcd-rpc.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-186) · [Адаптер LMX: db.lm2:2691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2691)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_953e059d7c6e6d15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:186 (mongo_c_driver: mcd_rpc_header_set_op_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-186) · [Адаптер LMX: db.lm2:2691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2691)

- [`db\document\mcd_rpc_header_set_request_id`](../../docs/core_catalog/bindings/db.lm2#L2724)

  Установите field msgHeader.requestId .

  **Форма вызова [`mcd_rpc_header_set_request_id`](../../docs/core_catalog/bindings/db.lm2#L2724):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_header_set_request_id(input_rpc input_request_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает длину field как часть msgHeader.messageLength..

  </details>

  **Реализация C:** [mcd-rpc.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1691)

  Источник: [mcd-rpc.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-168) · [Адаптер LMX: db.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2716) · [mcd-rpc.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-172) · [Адаптер LMX: db.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2716)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3153448baa82d22a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:172 (mongo_c_driver: mcd_rpc_header_set_request_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-172) · [Адаптер LMX: db.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2716)

- [`db\document\mcd_rpc_header_set_response_to`](../../docs/core_catalog/bindings/db.lm2#L2748)

  Установите field msgHeader.responseTo .

  **Форма вызова [`mcd_rpc_header_set_response_to`](../../docs/core_catalog/bindings/db.lm2#L2748):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_header_set_response_to(input_rpc input_response_to)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает длину field как часть msgHeader.messageLength..

  </details>

  **Реализация C:** [mcd-rpc.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1699)

  Источник: [mcd-rpc.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-174) · [Адаптер LMX: db.lm2:2740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2740) · [mcd-rpc.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-178) · [Адаптер LMX: db.lm2:2740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2740)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c9efb365e613ea63).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:178 (mongo_c_driver: mcd_rpc_header_set_response_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-178) · [Адаптер LMX: db.lm2:2740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2740)

- [`db\document\mcd_rpc_message_destroy`](../../docs/core_catalog/bindings/db.lm2#L11880)

  Уничтожьте данный object сообщения RPC.

  **Форма вызова [`mcd_rpc_message_destroy`](../../docs/core_catalog/bindings/db.lm2#L11880):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_message_destroy(input_rpc)
  ```

  **Реализация C:** [mcd-rpc.c:1625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1625)

  Источник: [mcd-rpc.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-131) · [Адаптер LMX: db.lm2:11875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11875) · [mcd-rpc.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-133) · [Адаптер LMX: db.lm2:11875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11875)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_df1f6deaee02a757).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:133 (mongo_c_driver: mcd_rpc_message_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-133) · [Адаптер LMX: db.lm2:11875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11875)

- [`db\document\mcd_rpc_message_from_data`](../../docs/core_catalog/bindings/db.lm2#L1503)

  Преобразуйте данный array byte в object сообщения RPC. object сообщения RPC должен быть освобожден `mcd_rpc_message_destroy`.

  **Форма вызова [`mcd_rpc_message_from_data`](../../docs/core_catalog/bindings/db.lm2#L1503):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_message_from_data(input_data input_length input_data_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  действительные входные данные. Полезно для диагностики неисправностей.

  Примечание. field object сообщения RPC автоматически преобразуются из прямого порядка байтов в собственный порядок байтов.

  В случае успеха возвращает новый object сообщения RPC. Возвращает `NULL` в случае сбоя.

  </details>

  **Реализация C:** [mcd-rpc.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-808)

  Источник: [mcd-rpc.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-84) · [Адаптер LMX: db.lm2:1492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1492) · [mcd-rpc.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-96) · [Адаптер LMX: db.lm2:1492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1492)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8862386962221155).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:96 (mongo_c_driver: mcd_rpc_message_from_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-96) · [Адаптер LMX: db.lm2:1492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1492)

- [`db\document\mcd_rpc_message_from_data_in_place`](../../docs/core_catalog/bindings/db.lm2#L2598)

  Установленная версия `mcd_rpc_message_from_data`.

  **Форма вызова [`mcd_rpc_message_from_data_in_place`](../../docs/core_catalog/bindings/db.lm2#L2598):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_message_from_data_in_place(input_rpc input_data input_length input_data_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В случае успеха возвращает `true`. Возвращает `false` в случае сбоя.

  </details>

  **Реализация C:** [mcd-rpc.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-831)

  Источник: [mcd-rpc.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-98) · [Адаптер LMX: db.lm2:2586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2586) · [mcd-rpc.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-104) · [Адаптер LMX: db.lm2:2586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2586)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5de83f5890a6eb80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:104 (mongo_c_driver: mcd_rpc_message_from_data_in_place)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-104) · [Адаптер LMX: db.lm2:2586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2586)

- [`db\document\mcd_rpc_message_new`](../../docs/core_catalog/bindings/db.lm2#L9385)

  Верните object сообщения RPC в инициализированном состоянии, field которого будут установлены вручную. return value должно быть освобождено с помощью `mcd_rpc_message_destroy`.

  **Форма вызова [`mcd_rpc_message_new`](../../docs/core_catalog/bindings/db.lm2#L9385):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_message_new()
  ```

  **Реализация C:** [mcd-rpc.c:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1544)

  Источник: [mcd-rpc.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-126) · [Адаптер LMX: db.lm2:9378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9378) · [mcd-rpc.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:9378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9378)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d6524081d4ae553a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:129 (mongo_c_driver: mcd_rpc_message_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:9378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9378)

- [`db\document\mcd_rpc_message_reset`](../../docs/core_catalog/bindings/db.lm2#L11886)

  Восстановите данный object сообщения RPC в инициализированное состояние.

  **Форма вызова [`mcd_rpc_message_reset`](../../docs/core_catalog/bindings/db.lm2#L11886):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_message_reset(input_rpc)
  ```

  **Реализация C:** [mcd-rpc.c:1637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1637)

  Источник: [mcd-rpc.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-135) · [Адаптер LMX: db.lm2:11875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11875) · [mcd-rpc.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-137) · [Адаптер LMX: db.lm2:11875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11875)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1a5dc86266cdb730).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:137 (mongo_c_driver: mcd_rpc_message_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-137) · [Адаптер LMX: db.lm2:11875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11875)

- [`db\document\mcd_rpc_message_set_length`](../../docs/core_catalog/bindings/db.lm2#L2784)

  Установите длину сообщения для данного object сообщения RPC. Ожидается, что он будет использоваться вместе с return value установщиков.

  **Форма вызова [`mcd_rpc_message_set_length`](../../docs/core_catalog/bindings/db.lm2#L2784):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_message_set_length(input_rpc input_value)
  ```

  **Реализация C:** [mcd-rpc.c:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1647)

  Источник: [mcd-rpc.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-139) · [Адаптер LMX: db.lm2:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2776) · [mcd-rpc.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-142) · [Адаптер LMX: db.lm2:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2776)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2ba7b666dc1612ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:142 (mongo_c_driver: mcd_rpc_message_set_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-142) · [Адаптер LMX: db.lm2:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2776)

- [`db\document\mcd_rpc_message_to_iovecs`](../../docs/core_catalog/bindings/db.lm2#L2818)

  Преобразуйте данный object сообщения RPC в array structure iovec, переведя object сообщения RPC в состояние iovec. return value должно быть освобождено с помощью `bson_free`.

  **Форма вызова [`mcd_rpc_message_to_iovecs`](../../docs/core_catalog/bindings/db.lm2#L2818):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_message_to_iovecs(input_rpc input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если не указано иное, поведение доступа к любому field сообщения RPC, когда object находится в состоянии iovecs, является неопределенным. Используйте `mcd_rpc_message_reset`, чтобы вернуть object в инициализированное состояние перед дальнейшим повторным использованием.

  Расположение данных structure iovec соответствует определению `mongoc_iovec_t`, определенному в `<mongoc/mongoc-iovec.h>`.

  длина: если не `NULL`, `*length` , устанавливается количество structure iovec в array.

  В случае успеха возвращает array structure iovec. Возвращает `NULL` в случае сбоя.

  </details>

  **Реализация C:** [mcd-rpc.c:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1449)

  Источник: [mcd-rpc.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-106) · [Адаптер LMX: db.lm2:2809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2809) · [mcd-rpc.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-124) · [Адаптер LMX: db.lm2:2809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2809)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1a49cfd854724cad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:124 (mongo_c_driver: mcd_rpc_message_to_iovecs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-124) · [Адаптер LMX: db.lm2:2809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2809)

### Поля протокольных операций

| Аргументы | Назначение и использование |
| --- | --- |
| `rpc` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `documents`, `documents_len`, `length`, `body`, `document_sequence`, `document_sequence_length`, `compressed_message`, `compressed_message_length` | Байты сообщения или BSON-последовательности с явной длиной/границей. Компрессированный payload хранится отдельно от размера исходного сообщения. |
| `index`, `flags`, `flag_bits`, `kind`, `section_count`, `number_returned`, `starting_from`, `checksum` | Поля заголовка и секций RPC: тип операции, длина, идентификаторы запроса/ответа, флаги и индекс нужной секции. |

- [`db\document\mcd_rpc_op_compressed_get_compressed_message`](../../docs/core_catalog/bindings/db.lm2#L9809)

  Получите field OP_COMPRESSED compressedMessage .

  **Форма вызова [`mcd_rpc_op_compressed_get_compressed_message`](../../docs/core_catalog/bindings/db.lm2#L9809):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_get_compressed_message(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_COMPRESSED.

  </details>

  **Реализация C:** [mcd-rpc.c:1744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1744)

  Источник: [mcd-rpc.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-209) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803) · [mcd-rpc.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-213) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8567c6972d2e0ad0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:213 (mongo_c_driver: mcd_rpc_op_compressed_get_compressed_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-213) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803)

- [`db\document\mcd_rpc_op_compressed_get_compressed_message_length`](../../docs/core_catalog/bindings/db.lm2#L9983)

  Получите длину field OP_COMPRESSED compressedMessage .

  **Форма вызова [`mcd_rpc_op_compressed_get_compressed_message_length`](../../docs/core_catalog/bindings/db.lm2#L9983):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_get_compressed_message_length(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_COMPRESSED.

  </details>

  **Реализация C:** [mcd-rpc.c:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1752)

  Источник: [mcd-rpc.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-215) · [Адаптер LMX: db.lm2:9977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9977) · [mcd-rpc.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-219) · [Адаптер LMX: db.lm2:9977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9977)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a5025e5a724541a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:219 (mongo_c_driver: mcd_rpc_op_compressed_get_compressed_message_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-219) · [Адаптер LMX: db.lm2:9977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9977)

- [`db\document\mcd_rpc_op_compressed_get_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L10021)

  Получите field OP_COMPRESSED compressorId .

  **Форма вызова [`mcd_rpc_op_compressed_get_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L10021):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_get_compressor_id(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_COMPRESSED.

  </details>

  **Реализация C:** [mcd-rpc.c:1736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1736)

  Источник: [mcd-rpc.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-203) · [Адаптер LMX: db.lm2:10015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10015) · [mcd-rpc.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-207) · [Адаптер LMX: db.lm2:10015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10015)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6e2127204b6c1eb4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:207 (mongo_c_driver: mcd_rpc_op_compressed_get_compressor_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-207) · [Адаптер LMX: db.lm2:10015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10015)

- [`db\document\mcd_rpc_op_compressed_get_original_opcode`](../../docs/core_catalog/bindings/db.lm2#L9885)

  Получите field OP_COMPRESSED originalOpcode .

  **Форма вызова [`mcd_rpc_op_compressed_get_original_opcode`](../../docs/core_catalog/bindings/db.lm2#L9885):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_get_original_opcode(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_COMPRESSED.

  Эту function можно вызвать, даже если сообщение RPC находится в состоянии iovecs.

  </details>

  **Реализация C:** [mcd-rpc.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1719)

  Источник: [mcd-rpc.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-189) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855) · [mcd-rpc.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-195) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_eb0c3aa4bf82b688).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:195 (mongo_c_driver: mcd_rpc_op_compressed_get_original_opcode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-195) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

- [`db\document\mcd_rpc_op_compressed_get_uncompressed_size`](../../docs/core_catalog/bindings/db.lm2#L9891)

  Получите field OP_COMPRESSED uncompressedSize .

  **Форма вызова [`mcd_rpc_op_compressed_get_uncompressed_size`](../../docs/core_catalog/bindings/db.lm2#L9891):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_get_uncompressed_size(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_COMPRESSED.

  </details>

  **Реализация C:** [mcd-rpc.c:1728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1728)

  Источник: [mcd-rpc.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-197) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855) · [mcd-rpc.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-201) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7bc1c0f8d9d9ec77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:201 (mongo_c_driver: mcd_rpc_op_compressed_get_uncompressed_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-201) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

- [`db\document\mcd_rpc_op_compressed_set_compressed_message`](../../docs/core_catalog/bindings/db.lm2#L2559)

  Установите field OP_COMPRESSED compressedMessage .

  **Форма вызова [`mcd_rpc_op_compressed_set_compressed_message`](../../docs/core_catalog/bindings/db.lm2#L2559):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_set_compressed_message(input_rpc input_compressed_message input_compressed_message_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_COMPRESSED.

  </details>

  **Реализация C:** [mcd-rpc.c:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1787)

  Источник: [mcd-rpc.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-239) · [Адаптер LMX: db.lm2:2549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2549) · [mcd-rpc.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-243) · [Адаптер LMX: db.lm2:2549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2549)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6307eddbd24914f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:243 (mongo_c_driver: mcd_rpc_op_compressed_set_compressed_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-243) · [Адаптер LMX: db.lm2:2549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2549)

- [`db\document\mcd_rpc_op_compressed_set_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L2945)

  Установите field OP_COMPRESSED compressorId .

  **Форма вызова [`mcd_rpc_op_compressed_set_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L2945):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_set_compressor_id(input_rpc input_compressor_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_COMPRESSED.

  </details>

  **Реализация C:** [mcd-rpc.c:1778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1778)

  Источник: [mcd-rpc.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-233) · [Адаптер LMX: db.lm2:2937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2937) · [mcd-rpc.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-237) · [Адаптер LMX: db.lm2:2937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2937)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ac7c282ae40d5bc1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:237 (mongo_c_driver: mcd_rpc_op_compressed_set_compressor_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-237) · [Адаптер LMX: db.lm2:2937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2937)

- [`db\document\mcd_rpc_op_compressed_set_original_opcode`](../../docs/core_catalog/bindings/db.lm2#L2712)

  Установите field OP_COMPRESSED originalOpcode .

  **Форма вызова [`mcd_rpc_op_compressed_set_original_opcode`](../../docs/core_catalog/bindings/db.lm2#L2712):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_set_original_opcode(input_rpc input_original_opcode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_COMPRESSED.

  </details>

  **Реализация C:** [mcd-rpc.c:1760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1760)

  Источник: [mcd-rpc.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-221) · [Адаптер LMX: db.lm2:2703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2703) · [mcd-rpc.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-225) · [Адаптер LMX: db.lm2:2703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2703)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a6c800eefc3d8486).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:225 (mongo_c_driver: mcd_rpc_op_compressed_set_original_opcode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-225) · [Адаптер LMX: db.lm2:2703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2703)

- [`db\document\mcd_rpc_op_compressed_set_uncompressed_size`](../../docs/core_catalog/bindings/db.lm2#L2772)

  Установите field OP_COMPRESSED uncompressedSize .

  **Форма вызова [`mcd_rpc_op_compressed_set_uncompressed_size`](../../docs/core_catalog/bindings/db.lm2#L2772):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_set_uncompressed_size(input_rpc input_uncompressed_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_COMPRESSED.

  </details>

  **Реализация C:** [mcd-rpc.c:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1769)

  Источник: [mcd-rpc.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-227) · [Адаптер LMX: db.lm2:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2764) · [mcd-rpc.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-231) · [Адаптер LMX: db.lm2:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2764)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8c8bc8debbf707be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:231 (mongo_c_driver: mcd_rpc_op_compressed_set_uncompressed_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-231) · [Адаптер LMX: db.lm2:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2764)

- [`db\document\mcd_rpc_op_delete_get_flags`](../../docs/core_catalog/bindings/db.lm2#L9897)

  Получите field flag OP_DELETE.

  **Форма вызова [`mcd_rpc_op_delete_get_flags`](../../docs/core_catalog/bindings/db.lm2#L9897):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_delete_get_flags(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_DELETE.

  </details>

  **Реализация C:** [mcd-rpc.c:2420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2420)

  Источник: [mcd-rpc.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-685) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855) · [mcd-rpc.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-689) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fdd9c3fe25bfad07).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:689 (mongo_c_driver: mcd_rpc_op_delete_get_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-689) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

- [`db\document\mcd_rpc_op_delete_get_selector`](../../docs/core_catalog/bindings/db.lm2#L9815)

  Получите field выбора OP_DELETE.

  **Форма вызова [`mcd_rpc_op_delete_get_selector`](../../docs/core_catalog/bindings/db.lm2#L9815):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_delete_get_selector(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_DELETE.

  </details>

  **Реализация C:** [mcd-rpc.c:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2428)

  Источник: [mcd-rpc.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-691) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803) · [mcd-rpc.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-695) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f5e6727df1217596).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:695 (mongo_c_driver: mcd_rpc_op_delete_get_selector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-695) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803)

- [`db\document\mcd_rpc_op_delete_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2611)

  Установите field flag OP_DELETE.

  **Форма вызова [`mcd_rpc_op_delete_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2611):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_delete_set_flags(input_rpc input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_DELETE.

  </details>

  **Реализация C:** [mcd-rpc.c:2451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2451)

  Источник: [mcd-rpc.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-703) · [Адаптер LMX: db.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2603) · [mcd-rpc.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-707) · [Адаптер LMX: db.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2603)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_eeabcaad3fada0e8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:707 (mongo_c_driver: mcd_rpc_op_delete_set_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-707) · [Адаптер LMX: db.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2603)

- [`db\document\mcd_rpc_op_delete_set_selector`](../../docs/core_catalog/bindings/db.lm2#L2525)

  Установите field выбора OP_DELETE.

  **Форма вызова [`mcd_rpc_op_delete_set_selector`](../../docs/core_catalog/bindings/db.lm2#L2525):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_delete_set_selector(input_rpc input_selector)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_DELETE.

  </details>

  **Реализация C:** [mcd-rpc.c:2460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2460)

  Источник: [mcd-rpc.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-709) · [Адаптер LMX: db.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2517) · [mcd-rpc.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-713) · [Адаптер LMX: db.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2517)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e8af4fafe6b3ea9d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:713 (mongo_c_driver: mcd_rpc_op_delete_set_selector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-713) · [Адаптер LMX: db.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2517)

- [`db\document\mcd_rpc_op_get_more_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L9903)

  Получите field OP_GET_MORE numberToReturn .

  **Форма вызова [`mcd_rpc_op_get_more_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L9903):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_get_more_get_number_to_return(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_GET_MORE.

  </details>

  **Реализация C:** [mcd-rpc.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2362)

  Источник: [mcd-rpc.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-648) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855) · [mcd-rpc.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-652) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d0c6b98f3bd60a10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:652 (mongo_c_driver: mcd_rpc_op_get_more_get_number_to_return)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-652) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

- [`db\document\mcd_rpc_op_get_more_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L2668)

  Установите field OP_GET_MORE numberToReturn .

  **Форма вызова [`mcd_rpc_op_get_more_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L2668):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_get_more_set_number_to_return(input_rpc input_number_to_return)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_GET_MORE.

  </details>

  **Реализация C:** [mcd-rpc.c:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2393)

  Источник: [mcd-rpc.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-666) · [Адаптер LMX: db.lm2:2660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2660) · [mcd-rpc.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-670) · [Адаптер LMX: db.lm2:2660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2660)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_193c275ade91b400).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:670 (mongo_c_driver: mcd_rpc_op_get_more_set_number_to_return)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-670) · [Адаптер LMX: db.lm2:2660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2660)

- [`db\document\mcd_rpc_op_insert_get_documents`](../../docs/core_catalog/bindings/db.lm2#L9821)

  Получите pointer на начало array документов OP_INSERT.

  **Форма вызова [`mcd_rpc_op_insert_get_documents`](../../docs/core_catalog/bindings/db.lm2#L9821):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_insert_get_documents(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_INSERT.

  </details>

  **Реализация C:** [mcd-rpc.c:2191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2191)

  Источник: [mcd-rpc.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-530) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803) · [mcd-rpc.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-534) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fc28d2abc1e4609c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:534 (mongo_c_driver: mcd_rpc_op_insert_get_documents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-534) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803)

- [`db\document\mcd_rpc_op_insert_get_documents_len`](../../docs/core_catalog/bindings/db.lm2#L9989)

  Получите длину array документов OP_INSERT.

  **Форма вызова [`mcd_rpc_op_insert_get_documents_len`](../../docs/core_catalog/bindings/db.lm2#L9989):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_insert_get_documents_len(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание: длина — это количество byte, а не количество документов.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_INSERT.

  </details>

  **Реализация C:** [mcd-rpc.c:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2199)

  Источник: [mcd-rpc.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-536) · [Адаптер LMX: db.lm2:9977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9977) · [mcd-rpc.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-542) · [Адаптер LMX: db.lm2:9977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9977)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8d6a4ef4c18438a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:542 (mongo_c_driver: mcd_rpc_op_insert_get_documents_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-542) · [Адаптер LMX: db.lm2:9977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9977)

- [`db\document\mcd_rpc_op_insert_get_flags`](../../docs/core_catalog/bindings/db.lm2#L9909)

  Получите field flag OP_INSERT.

  **Форма вызова [`mcd_rpc_op_insert_get_flags`](../../docs/core_catalog/bindings/db.lm2#L9909):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_insert_get_flags(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_INSERT.

  </details>

  **Реализация C:** [mcd-rpc.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2175)

  Источник: [mcd-rpc.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-518) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855) · [mcd-rpc.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-522) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f02b955386543a87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:522 (mongo_c_driver: mcd_rpc_op_insert_get_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-522) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

- [`db\document\mcd_rpc_op_insert_set_documents`](../../docs/core_catalog/bindings/db.lm2#L2573)

  Установите array документов OP_INSERT.

  **Форма вызова [`mcd_rpc_op_insert_set_documents`](../../docs/core_catalog/bindings/db.lm2#L2573):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_insert_set_documents(input_rpc input_documents input_documents_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `documents_len` должен равняться длине array документов в byte.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_INSERT.

  </details>

  **Реализация C:** [mcd-rpc.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2231)

  Источник: [mcd-rpc.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-556) · [Адаптер LMX: db.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2563) · [mcd-rpc.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-562) · [Адаптер LMX: db.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2563)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bd90bdfdf1f4763f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:562 (mongo_c_driver: mcd_rpc_op_insert_set_documents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-562) · [Адаптер LMX: db.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2563)

- [`db\document\mcd_rpc_op_insert_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2618)

  Установите field flag OP_INSERT.

  **Форма вызова [`mcd_rpc_op_insert_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2618):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_insert_set_flags(input_rpc input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_INSERT.

  </details>

  **Реализация C:** [mcd-rpc.c:2207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2207)

  Источник: [mcd-rpc.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-544) · [Адаптер LMX: db.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2603) · [mcd-rpc.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-548) · [Адаптер LMX: db.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2603)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c69c64131b6fbd4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:548 (mongo_c_driver: mcd_rpc_op_insert_set_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-548) · [Адаптер LMX: db.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2603)

- [`db\document\mcd_rpc_op_msg_get_checksum`](../../docs/core_catalog/bindings/db.lm2#L9799)

  Получите field контрольной суммы OP_MSG.

  **Форма вызова [`mcd_rpc_op_msg_get_checksum`](../../docs/core_catalog/bindings/db.lm2#L9799):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_get_checksum(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает `NULL`, если field не установлено.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.

  </details>

  **Реализация C:** [mcd-rpc.c:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1972)

  Источник: [mcd-rpc.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-369) · [Адаптер LMX: db.lm2:9793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9793) · [mcd-rpc.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-375) · [Адаптер LMX: db.lm2:9793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9793)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7356ce29d073f9cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:375 (mongo_c_driver: mcd_rpc_op_msg_get_checksum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-375) · [Адаптер LMX: db.lm2:9793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9793)

- [`db\document\mcd_rpc_op_msg_get_flag_bits`](../../docs/core_catalog/bindings/db.lm2#L10011)

  Получите field OP_MSG flagBits .

  **Форма вызова [`mcd_rpc_op_msg_get_flag_bits`](../../docs/core_catalog/bindings/db.lm2#L10011):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_get_flag_bits(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.

  </details>

  **Реализация C:** [mcd-rpc.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1956)

  Источник: [mcd-rpc.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-357) · [Адаптер LMX: db.lm2:10005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10005) · [mcd-rpc.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-361) · [Адаптер LMX: db.lm2:10005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10005)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_46aafd756982ddba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:361 (mongo_c_driver: mcd_rpc_op_msg_get_flag_bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-361) · [Адаптер LMX: db.lm2:10005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10005)

- [`db\document\mcd_rpc_op_msg_get_sections_count`](../../docs/core_catalog/bindings/db.lm2#L9995)

  Получите количество разделов в array разделов OP_MSG.

  **Форма вызова [`mcd_rpc_op_msg_get_sections_count`](../../docs/core_catalog/bindings/db.lm2#L9995):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_get_sections_count(input_rpc)
  ```

  <a id="worked-capi_45ffb66debdd6411"></a>
  **Пример на LMX · `mcd_rpc_op_msg_get_sections_count`**

  Сравним результат `mcd_rpc_op_msg_get_sections_count` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := db\document\mongo_c_driver\mcd_rpc_op_msg_get_sections_count(rpc)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.

  </details>

  **Реализация C:** [mcd-rpc.c:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1964)

  Источник: [mcd-rpc.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-363) · [Адаптер LMX: db.lm2:9977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9977) · [mcd-rpc.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-367) · [Адаптер LMX: db.lm2:9977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9977)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_45ffb66debdd6411).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:367 (mongo_c_driver: mcd_rpc_op_msg_get_sections_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-367) · [Адаптер LMX: db.lm2:9977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9977)

- [`db\document\mcd_rpc_op_msg_section_get_body`](../../docs/core_catalog/bindings/db.lm2#L1666)

  Получите pointer на начало отдельного object BSON раздела тела OP_MSG по заданному index.

  **Форма вызова [`mcd_rpc_op_msg_section_get_body`](../../docs/core_catalog/bindings/db.lm2#L1666):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_get_body(input_rpc input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.
  Данный index должен быть допустимым index в array разделов OP_MSG.
  Вид раздела по данному index должен быть равен 0.

  </details>

  **Реализация C:** [mcd-rpc.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1845)

  Источник: [mcd-rpc.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-274) · [Адаптер LMX: db.lm2:1658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1658) · [mcd-rpc.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-281) · [Адаптер LMX: db.lm2:1658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1658)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ab9df2accc42a0e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:281 (mongo_c_driver: mcd_rpc_op_msg_section_get_body)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-281) · [Адаптер LMX: db.lm2:1658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1658)

- [`db\document\mcd_rpc_op_msg_section_get_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L1674)

  Получите pointer на начало последовательности документов раздела последовательности документов OP_MSG по заданному index.

  **Форма вызова [`mcd_rpc_op_msg_section_get_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L1674):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_get_document_sequence(input_rpc input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.
  Данный index должен быть допустимым index в array разделов OP_MSG.
  Вид раздела по данному index должен быть равен 1.

  </details>

  **Реализация C:** [mcd-rpc.c:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1857)

  Источник: [mcd-rpc.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-283) · [Адаптер LMX: db.lm2:1658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1658) · [mcd-rpc.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-290) · [Адаптер LMX: db.lm2:1658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1658)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0c245fe2bbc40d05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:290 (mongo_c_driver: mcd_rpc_op_msg_section_get_document_sequence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-290) · [Адаптер LMX: db.lm2:1658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1658)

- [`db\document\mcd_rpc_op_msg_section_get_document_sequence_length`](../../docs/core_catalog/bindings/db.lm2#L1698)

  Получите длину последовательности документов раздела последовательности документов OP_MSG по заданному index.

  **Форма вызова [`mcd_rpc_op_msg_section_get_document_sequence_length`](../../docs/core_catalog/bindings/db.lm2#L1698):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_get_document_sequence_length(input_rpc input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание: длина — это количество byte, а не количество документов.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.
  Данный index должен быть допустимым index в array разделов OP_MSG.
  Вид раздела по данному index должен быть равен 1.

  </details>

  **Реализация C:** [mcd-rpc.c:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1869)

  Источник: [mcd-rpc.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-292) · [Адаптер LMX: db.lm2:1690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1690) · [mcd-rpc.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-301) · [Адаптер LMX: db.lm2:1690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1690)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f6ad89c881658dad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:301 (mongo_c_driver: mcd_rpc_op_msg_section_get_document_sequence_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-301) · [Адаптер LMX: db.lm2:1690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1690)

- [`db\document\mcd_rpc_op_msg_section_get_identifier`](../../docs/core_catalog/bindings/db.lm2#L1654)

  Получите идентификатор последовательности документов раздела последовательности документов OP_MSG по заданному index.

  **Форма вызова [`mcd_rpc_op_msg_section_get_identifier`](../../docs/core_catalog/bindings/db.lm2#L1654):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_get_identifier(input_rpc input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.
  Данный index должен быть допустимым index в array разделов OP_MSG.
  Вид раздела по данному index должен быть равен 1.

  </details>

  **Реализация C:** [mcd-rpc.c:1833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1833)

  Источник: [mcd-rpc.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-265) · [Адаптер LMX: db.lm2:1646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1646) · [mcd-rpc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-272) · [Адаптер LMX: db.lm2:1646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1646)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9e7025ec7e151e73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:272 (mongo_c_driver: mcd_rpc_op_msg_section_get_identifier)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-272) · [Адаптер LMX: db.lm2:1646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1646)

- [`db\document\mcd_rpc_op_msg_section_get_kind`](../../docs/core_catalog/bindings/db.lm2#L1710)

  Получите byte типа для раздела OP_MSG по заданному index.

  **Форма вызова [`mcd_rpc_op_msg_section_get_kind`](../../docs/core_catalog/bindings/db.lm2#L1710):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_get_kind(input_rpc input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.
  Данный index должен быть допустимым index в array разделов OP_MSG.

  </details>

  **Реализация C:** [mcd-rpc.c:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1801)

  Источник: [mcd-rpc.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-248) · [Адаптер LMX: db.lm2:1702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1702) · [mcd-rpc.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-253) · [Адаптер LMX: db.lm2:1702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1702)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_df246187cc8a0e9f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:253 (mongo_c_driver: mcd_rpc_op_msg_section_get_kind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-253) · [Адаптер LMX: db.lm2:1702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1702)

- [`db\document\mcd_rpc_op_msg_section_get_length`](../../docs/core_catalog/bindings/db.lm2#L1686)

  Получите длину раздела OP_MSG по заданному index.

  **Форма вызова [`mcd_rpc_op_msg_section_get_length`](../../docs/core_catalog/bindings/db.lm2#L1686):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_get_length(input_rpc input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если тип раздела — 0, возвращает длину одного object BSON.
  Если тип раздела — 1, возвращает общую длину раздела.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.
  Данный index должен быть допустимым index в array разделов OP_MSG.

  </details>

  **Реализация C:** [mcd-rpc.c:1810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1810)

  Источник: [mcd-rpc.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-255) · [Адаптер LMX: db.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1678) · [mcd-rpc.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-263) · [Адаптер LMX: db.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1678)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b5d4644142f8f2b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:263 (mongo_c_driver: mcd_rpc_op_msg_section_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-263) · [Адаптер LMX: db.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1678)

- [`db\document\mcd_rpc_op_msg_section_set_body`](../../docs/core_catalog/bindings/db.lm2#L2860)

  Установите object BSON для раздела тела OP_MSG по заданному index.

  **Форма вызова [`mcd_rpc_op_msg_section_set_body`](../../docs/core_catalog/bindings/db.lm2#L2860):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_set_body(input_rpc input_index input_body)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Длина раздела тела OP_MSG равна длине одного object BSON, поэтому не требуется отдельный установщик.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.
  Данный index должен быть допустимым index в array разделов OP_MSG.
  Вид раздела по данному index должен быть равен 0.

  </details>

  **Реализация C:** [mcd-rpc.c:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1919)

  Источник: [mcd-rpc.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-330) · [Адаптер LMX: db.lm2:2850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2850) · [mcd-rpc.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-339) · [Адаптер LMX: db.lm2:2850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2850)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_36b596fc2d4c0738).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:339 (mongo_c_driver: mcd_rpc_op_msg_section_set_body)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-339) · [Адаптер LMX: db.lm2:2850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2850)

- [`db\document\mcd_rpc_op_msg_section_set_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L2877)

  Установите последовательность документов для раздела последовательности документов OP_MSG по заданному index.

  **Форма вызова [`mcd_rpc_op_msg_section_set_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L2877):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_set_document_sequence(input_rpc input_index input_document_sequence input_document_sequence_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `document_sequence_length` должен равняться длине последовательности документа в byte.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.
  Данный index должен быть допустимым index в array разделов OP_MSG.
  Вид раздела по данному index должен быть равен 1.

  </details>

  **Реализация C:** [mcd-rpc.c:1935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1935)

  Источник: [mcd-rpc.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-341) · [Адаптер LMX: db.lm2:2865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2865) · [mcd-rpc.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-351) · [Адаптер LMX: db.lm2:2865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2865)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_15ad42c5f81826a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:351 (mongo_c_driver: mcd_rpc_op_msg_section_set_document_sequence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-351) · [Адаптер LMX: db.lm2:2865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2865)

- [`db\document\mcd_rpc_op_msg_section_set_identifier`](../../docs/core_catalog/bindings/db.lm2#L2845)

  Установите идентификатор последовательности документов раздела последовательности документов OP_MSG по заданному index.

  **Форма вызова [`mcd_rpc_op_msg_section_set_identifier`](../../docs/core_catalog/bindings/db.lm2#L2845):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_set_identifier(input_rpc input_index input_identifier)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.
  Данный index должен быть допустимым index в array разделов OP_MSG.
  Вид раздела по данному index должен быть равен 1.

  </details>

  **Реализация C:** [mcd-rpc.c:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1902)

  Источник: [mcd-rpc.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-321) · [Адаптер LMX: db.lm2:2835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2835) · [mcd-rpc.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-328) · [Адаптер LMX: db.lm2:2835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2835)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_93e59fd8fbe0fb78).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:328 (mongo_c_driver: mcd_rpc_op_msg_section_set_identifier)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-328) · [Адаптер LMX: db.lm2:2835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2835)

- [`db\document\mcd_rpc_op_msg_section_set_kind`](../../docs/core_catalog/bindings/db.lm2#L2907)

  Установите byte типа для раздела OP_MSG по заданному index.

  **Форма вызова [`mcd_rpc_op_msg_section_set_kind`](../../docs/core_catalog/bindings/db.lm2#L2907):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_set_kind(input_rpc input_index input_kind)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.
  Данный index должен быть допустимым index в array разделов OP_MSG.

  </details>

  **Реализация C:** [mcd-rpc.c:1881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1881)

  Источник: [mcd-rpc.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-303) · [Адаптер LMX: db.lm2:2897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2897) · [mcd-rpc.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-308) · [Адаптер LMX: db.lm2:2897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2897)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c94e609ab60334b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:308 (mongo_c_driver: mcd_rpc_op_msg_section_set_kind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-308) · [Адаптер LMX: db.lm2:2897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2897)

- [`db\document\mcd_rpc_op_msg_section_set_length`](../../docs/core_catalog/bindings/db.lm2#L2892)

  Установите длину раздела последовательности документов OP_MSG по заданному index.

  **Форма вызова [`mcd_rpc_op_msg_section_set_length`](../../docs/core_catalog/bindings/db.lm2#L2892):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_set_length(input_rpc input_index input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Длина раздела тела OP_MSG равна длине одного object BSON, поэтому не требуется отдельный установщик.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.
  Данный index должен быть допустимым index в array разделов OP_MSG.
  Вид раздела по данному index должен быть равен 1.

  </details>

  **Реализация C:** [mcd-rpc.c:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1891)

  Источник: [mcd-rpc.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-310) · [Адаптер LMX: db.lm2:2882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2882) · [mcd-rpc.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-319) · [Адаптер LMX: db.lm2:2882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2882)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_491073dd0c358ae3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:319 (mongo_c_driver: mcd_rpc_op_msg_section_set_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-319) · [Адаптер LMX: db.lm2:2882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2882)

- [`db\document\mcd_rpc_op_msg_set_checksum`](../../docs/core_catalog/bindings/db.lm2#L2920)

  Задайте field контрольной суммы OP_MSG.

  **Форма вызова [`mcd_rpc_op_msg_set_checksum`](../../docs/core_catalog/bindings/db.lm2#L2920):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_set_checksum(input_rpc input_checksum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.

  </details>

  **Реализация C:** [mcd-rpc.c:1999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1999)

  Источник: [mcd-rpc.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-389) · [Адаптер LMX: db.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2912) · [mcd-rpc.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-393) · [Адаптер LMX: db.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2912)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_303cfd512de544a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:393 (mongo_c_driver: mcd_rpc_op_msg_set_checksum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-393) · [Адаптер LMX: db.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2912)

- [`db\document\mcd_rpc_op_msg_set_flag_bits`](../../docs/core_catalog/bindings/db.lm2#L2932)

  Установите field OP_MSG flagBits .

  **Форма вызова [`mcd_rpc_op_msg_set_flag_bits`](../../docs/core_catalog/bindings/db.lm2#L2932):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_set_flag_bits(input_rpc input_flag_bits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.

  </details>

  **Реализация C:** [mcd-rpc.c:1980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1980)

  Источник: [mcd-rpc.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-377) · [Адаптер LMX: db.lm2:2924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2924) · [mcd-rpc.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-381) · [Адаптер LMX: db.lm2:2924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2924)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4d2809e7294c99d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:381 (mongo_c_driver: mcd_rpc_op_msg_set_flag_bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-381) · [Адаптер LMX: db.lm2:2924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2924)

- [`db\document\mcd_rpc_op_msg_set_sections_count`](../../docs/core_catalog/bindings/db.lm2#L2830)

  Задайте количество разделов в array разделов OP_MSG.

  **Форма вызова [`mcd_rpc_op_msg_set_sections_count`](../../docs/core_catalog/bindings/db.lm2#L2830):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_set_sections_count(input_rpc input_section_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_MSG.

  </details>

  **Реализация C:** [mcd-rpc.c:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-1989)

  Источник: [mcd-rpc.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-383) · [Адаптер LMX: db.lm2:2823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2823) · [mcd-rpc.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-387) · [Адаптер LMX: db.lm2:2823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2823)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f77f604e78b45c7d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:387 (mongo_c_driver: mcd_rpc_op_msg_set_sections_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-387) · [Адаптер LMX: db.lm2:2823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2823)

- [`db\document\mcd_rpc_op_reply_get_documents`](../../docs/core_catalog/bindings/db.lm2#L9839)

  Получите pointer на начало array документов OP_REPLY.

  **Форма вызова [`mcd_rpc_op_reply_get_documents`](../../docs/core_catalog/bindings/db.lm2#L9839):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_get_documents(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает `NULL`, если field OP_REPLY numberReturned  равно 0.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_REPLY.

  </details>

  **Реализация C:** [mcd-rpc.c:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2042)

  Источник: [mcd-rpc.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-420) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803) · [mcd-rpc.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-426) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_509a57a35bc6f932).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:426 (mongo_c_driver: mcd_rpc_op_reply_get_documents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-426) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803)

- [`db\document\mcd_rpc_op_reply_get_documents_len`](../../docs/core_catalog/bindings/db.lm2#L10001)

  Получите длину array документов OP_REPLY.

  **Форма вызова [`mcd_rpc_op_reply_get_documents_len`](../../docs/core_catalog/bindings/db.lm2#L10001):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_get_documents_len(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание: длина — это количество byte, а не количество документов.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_REPLY.

  </details>

  **Реализация C:** [mcd-rpc.c:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2050)

  Источник: [mcd-rpc.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-428) · [Адаптер LMX: db.lm2:9977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9977) · [mcd-rpc.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-434) · [Адаптер LMX: db.lm2:9977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9977)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b7599a0d9799cb1a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:434 (mongo_c_driver: mcd_rpc_op_reply_get_documents_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-434) · [Адаптер LMX: db.lm2:9977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9977)

- [`db\document\mcd_rpc_op_reply_get_number_returned`](../../docs/core_catalog/bindings/db.lm2#L9939)

  Получите field OP_REPLY numberReturned .

  **Форма вызова [`mcd_rpc_op_reply_get_number_returned`](../../docs/core_catalog/bindings/db.lm2#L9939):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_get_number_returned(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_REPLY.

  </details>

  **Реализация C:** [mcd-rpc.c:2034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2034)

  Источник: [mcd-rpc.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-414) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855) · [mcd-rpc.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-418) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ba0623de858e6c48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:418 (mongo_c_driver: mcd_rpc_op_reply_get_number_returned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-418) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

- [`db\document\mcd_rpc_op_reply_get_response_flags`](../../docs/core_catalog/bindings/db.lm2#L9945)

  Получите field OP_REPLY responseFlags .

  **Форма вызова [`mcd_rpc_op_reply_get_response_flags`](../../docs/core_catalog/bindings/db.lm2#L9945):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_get_response_flags(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_REPLY.

  </details>

  **Реализация C:** [mcd-rpc.c:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2010)

  Источник: [mcd-rpc.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-396) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855) · [mcd-rpc.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-400) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cb2aef9e3bedbaa3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:400 (mongo_c_driver: mcd_rpc_op_reply_get_response_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-400) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

- [`db\document\mcd_rpc_op_reply_get_starting_from`](../../docs/core_catalog/bindings/db.lm2#L9951)

  Получите field OP_REPLY startingFrom .

  **Форма вызова [`mcd_rpc_op_reply_get_starting_from`](../../docs/core_catalog/bindings/db.lm2#L9951):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_get_starting_from(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_REPLY.

  </details>

  **Реализация C:** [mcd-rpc.c:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2026)

  Источник: [mcd-rpc.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-408) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855) · [mcd-rpc.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-412) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a7ffe1799db08df0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:412 (mongo_c_driver: mcd_rpc_op_reply_get_starting_from)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-412) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

- [`db\document\mcd_rpc_op_reply_set_documents`](../../docs/core_catalog/bindings/db.lm2#L2581)

  Установите field документов OP_REPLY.

  **Форма вызова [`mcd_rpc_op_reply_set_documents`](../../docs/core_catalog/bindings/db.lm2#L2581):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_set_documents(input_rpc input_documents input_documents_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `documents_len` должен равняться длине array документов в byte.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_REPLY.

  </details>

  **Реализация C:** [mcd-rpc.c:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2090)

  Источник: [mcd-rpc.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-460) · [Адаптер LMX: db.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2563) · [mcd-rpc.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-466) · [Адаптер LMX: db.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2563)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0901af67c4cc6d94).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:466 (mongo_c_driver: mcd_rpc_op_reply_set_documents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-466) · [Адаптер LMX: db.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2563)

- [`db\document\mcd_rpc_op_reply_set_number_returned`](../../docs/core_catalog/bindings/db.lm2#L2656)

  Установите field OP_REPLY numberReturned .

  **Форма вызова [`mcd_rpc_op_reply_set_number_returned`](../../docs/core_catalog/bindings/db.lm2#L2656):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_set_number_returned(input_rpc input_number_returned)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_REPLY.

  </details>

  **Реализация C:** [mcd-rpc.c:2082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2082)

  Источник: [mcd-rpc.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-454) · [Адаптер LMX: db.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2648) · [mcd-rpc.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-458) · [Адаптер LMX: db.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2648)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f6397ca7ca96cfba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:458 (mongo_c_driver: mcd_rpc_op_reply_set_number_returned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-458) · [Адаптер LMX: db.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2648)

- [`db\document\mcd_rpc_op_reply_set_response_flags`](../../docs/core_catalog/bindings/db.lm2#L2736)

  Установите field OP_REPLY responseFlags .

  **Форма вызова [`mcd_rpc_op_reply_set_response_flags`](../../docs/core_catalog/bindings/db.lm2#L2736):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_set_response_flags(input_rpc input_response_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_REPLY.

  </details>

  **Реализация C:** [mcd-rpc.c:2058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2058)

  Источник: [mcd-rpc.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-436) · [Адаптер LMX: db.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2728) · [mcd-rpc.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-440) · [Адаптер LMX: db.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2728)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fbb33686292842de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:440 (mongo_c_driver: mcd_rpc_op_reply_set_response_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-440) · [Адаптер LMX: db.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2728)

- [`db\document\mcd_rpc_op_reply_set_starting_from`](../../docs/core_catalog/bindings/db.lm2#L2760)

  Установите field OP_REPLY startingFrom .

  **Форма вызова [`mcd_rpc_op_reply_set_starting_from`](../../docs/core_catalog/bindings/db.lm2#L2760):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_set_starting_from(input_rpc input_starting_from)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_REPLY.

  </details>

  **Реализация C:** [mcd-rpc.c:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2074)

  Источник: [mcd-rpc.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-448) · [Адаптер LMX: db.lm2:2752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2752) · [mcd-rpc.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-452) · [Адаптер LMX: db.lm2:2752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2752)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_054b4703a6003627).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:452 (mongo_c_driver: mcd_rpc_op_reply_set_starting_from)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-452) · [Адаптер LMX: db.lm2:2752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2752)

- [`db\document\mcd_rpc_op_update_get_flags`](../../docs/core_catalog/bindings/db.lm2#L9957)

  Получите field flag OP_UPDATE.

  **Форма вызова [`mcd_rpc_op_update_get_flags`](../../docs/core_catalog/bindings/db.lm2#L9957):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_get_flags(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_UPDATE.

  </details>

  **Реализация C:** [mcd-rpc.c:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2111)

  Источник: [mcd-rpc.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-475) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855) · [mcd-rpc.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-479) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c63c1ce6af420225).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:479 (mongo_c_driver: mcd_rpc_op_update_get_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-479) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

- [`db\document\mcd_rpc_op_update_get_selector`](../../docs/core_catalog/bindings/db.lm2#L9845)

  Получите field выбора OP_UPDATE.

  **Форма вызова [`mcd_rpc_op_update_get_selector`](../../docs/core_catalog/bindings/db.lm2#L9845):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_get_selector(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_UPDATE.

  </details>

  **Реализация C:** [mcd-rpc.c:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2119)

  Источник: [mcd-rpc.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-481) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803) · [mcd-rpc.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-485) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_537fef85174662dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:485 (mongo_c_driver: mcd_rpc_op_update_get_selector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-485) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803)

- [`db\document\mcd_rpc_op_update_get_update`](../../docs/core_catalog/bindings/db.lm2#L9851)

  Получите field обновления OP_UPDATE.

  **Форма вызова [`mcd_rpc_op_update_get_update`](../../docs/core_catalog/bindings/db.lm2#L9851):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_get_update(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_UPDATE.

  </details>

  **Реализация C:** [mcd-rpc.c:2127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2127)

  Источник: [mcd-rpc.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-487) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803) · [mcd-rpc.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-491) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c0ca6d7e4694bb4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:491 (mongo_c_driver: mcd_rpc_op_update_get_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-491) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803)

- [`db\document\mcd_rpc_op_update_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2632)

  Установите field flag OP_UPDATE.

  **Форма вызова [`mcd_rpc_op_update_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2632):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_set_flags(input_rpc input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_UPDATE.

  </details>

  **Реализация C:** [mcd-rpc.c:2150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2150)

  Источник: [mcd-rpc.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-499) · [Адаптер LMX: db.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2603) · [mcd-rpc.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-503) · [Адаптер LMX: db.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2603)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_905adad63c0e71b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:503 (mongo_c_driver: mcd_rpc_op_update_set_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-503) · [Адаптер LMX: db.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2603)

- [`db\document\mcd_rpc_op_update_set_selector`](../../docs/core_catalog/bindings/db.lm2#L2532)

  Установите field выбора OP_UPDATE.

  **Форма вызова [`mcd_rpc_op_update_set_selector`](../../docs/core_catalog/bindings/db.lm2#L2532):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_set_selector(input_rpc input_selector)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_UPDATE.

  </details>

  **Реализация C:** [mcd-rpc.c:2158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2158)

  Источник: [mcd-rpc.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-505) · [Адаптер LMX: db.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2517) · [mcd-rpc.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-509) · [Адаптер LMX: db.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2517)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fc03a319a7940979).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:509 (mongo_c_driver: mcd_rpc_op_update_set_selector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-509) · [Адаптер LMX: db.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2517)

- [`db\document\mcd_rpc_op_update_set_update`](../../docs/core_catalog/bindings/db.lm2#L2544)

  Установите field обновления OP_UPDATE.

  **Форма вызова [`mcd_rpc_op_update_set_update`](../../docs/core_catalog/bindings/db.lm2#L2544):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_set_update(input_rpc input_update)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_UPDATE.

  </details>

  **Реализация C:** [mcd-rpc.c:2166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2166)

  Источник: [mcd-rpc.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-511) · [Адаптер LMX: db.lm2:2536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2536) · [mcd-rpc.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-515) · [Адаптер LMX: db.lm2:2536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2536)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ba5445b5c846da3f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:515 (mongo_c_driver: mcd_rpc_op_update_set_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-515) · [Адаптер LMX: db.lm2:2536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2536)

### Сокеты и адреса

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `stream` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `flags` | Поля заголовка и секций RPC: тип операции, длина, идентификаторы запроса/ответа, флаги и индекс нужной секции. |
| `sock`, `addr`, `addrlen`, `socket`, `domain`, `type`, `protocol`, `backlog` | Сокет или адрес назначения. addrlen описывает размер структуры адреса; domain/type/protocol выбирают семейство и вид сокета. |
| `expire_at`, `buf`, `buflen`, `iov`, `iovcnt`, `timeoutms` | Буфер/массив буферов, объём передачи и срок ожидания. Имена с msec/ms задают миллисекунды; expire_at — абсолютный срок по контракту сокетного API. |
| `level`, `optname`, `optval`, `optlen` | Уровень и имя настройки сокета, значение и его размер; initiator создаёт поток с переданным user_data, events выбирает ожидаемые события. |

- [`db\document\mongoc_client_set_sockettimeoutms`](../../docs/core_catalog/bindings/db.lm2#L5155)

  **Форма вызова [`mongoc_client_set_sockettimeoutms`](../../docs/core_catalog/bindings/db.lm2#L5155):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_sockettimeoutms(input_client input_timeoutms)
  ```

  **Реализация C:** [mongoc-client.c:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1231)

  Источник: [mongoc-client.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-115) · [Адаптер LMX: db.lm2:5148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5148) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:5148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5148)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_256da4c7fa4f0bed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_accept`](../../docs/core_catalog/bindings/db.lm2#L7292)

  **Форма вызова [`mongoc_socket_accept`](../../docs/core_catalog/bindings/db.lm2#L7292):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_accept(input_sock input_expire_at)
  ```

  **Реализация C:** [mongoc-socket.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-628)

  Источник: [mongoc-socket.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-63) · [Адаптер LMX: db.lm2:7284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7284)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_14ef4ae79714c700).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_bind`](../../docs/core_catalog/bindings/db.lm2#L7343)

  **Форма вызова [`mongoc_socket_bind`](../../docs/core_catalog/bindings/db.lm2#L7343):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_bind(input_sock input_addr input_addrlen)
  ```

  **Реализация C:** [mongoc-socket.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-738)

  Источник: [mongoc-socket.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-65) · [Адаптер LMX: db.lm2:7334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7334)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_373a5604f9fdd8bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_check_closed`](../../docs/core_catalog/bindings/db.lm2#L12578)

  **Форма вызова [`mongoc_socket_check_closed`](../../docs/core_catalog/bindings/db.lm2#L12578):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_check_closed(input_sock)
  ```

  <a id="worked-capi_f1318cc6d8a1348d"></a>
  **Пример на LMX · `mongoc_socket_check_closed`**

  Сохраним ответ `mongoc_socket_check_closed` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_socket_check_closed(sock)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [mongoc-socket.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-1478)

  Источник: [mongoc-socket.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-91) · [Адаптер LMX: db.lm2:12573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12573)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f1318cc6d8a1348d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_close`](../../docs/core_catalog/bindings/db.lm2#L12604)

  **Форма вызова [`mongoc_socket_close`](../../docs/core_catalog/bindings/db.lm2#L12604):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_close(input_socket)
  ```

  **Реализация C:** [mongoc-socket.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-759)

  Источник: [mongoc-socket.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-67) · [Адаптер LMX: db.lm2:12599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12599)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f398889238e31a09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_connect`](../../docs/core_catalog/bindings/db.lm2#L7360)

  **Форма вызова [`mongoc_socket_connect`](../../docs/core_catalog/bindings/db.lm2#L7360):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_connect(input_sock input_addr input_addrlen input_expire_at)
  ```

  **Реализация C:** [mongoc-socket.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-821)

  Источник: [mongoc-socket.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:7348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7348)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a0da628b8187a3e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_destroy`](../../docs/core_catalog/bindings/db.lm2#L12595)

  **Форма вызова [`mongoc_socket_destroy`](../../docs/core_catalog/bindings/db.lm2#L12595):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_destroy(input_sock)
  ```

  **Реализация C:** [mongoc-socket.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-889)

  Источник: [mongoc-socket.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-73) · [Адаптер LMX: db.lm2:12591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12591)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_76b0c6453a0845f3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_errno`](../../docs/core_catalog/bindings/db.lm2#L12569)

  **Форма вызова [`mongoc_socket_errno`](../../docs/core_catalog/bindings/db.lm2#L12569):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_errno(input_sock)
  ```

  **Реализация C:** [mongoc-socket.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-576)

  Источник: [mongoc-socket.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:12564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12564)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3a8ee6d7f888d645).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_getnameinfo`](../../docs/core_catalog/bindings/db.lm2#L12587)

  **Форма вызова [`mongoc_socket_getnameinfo`](../../docs/core_catalog/bindings/db.lm2#L12587):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_getnameinfo(input_sock)
  ```

  **Реализация C:** [mongoc-socket.c:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-1452)

  Источник: [mongoc-socket.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-71) · [Адаптер LMX: db.lm2:12582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12582)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0b25d3a543f254ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_getsockname`](../../docs/core_catalog/bindings/db.lm2#L7391)

  **Форма вызова [`mongoc_socket_getsockname`](../../docs/core_catalog/bindings/db.lm2#L7391):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_getsockname(input_sock input_addr input_addrlen)
  ```

  **Реализация C:** [mongoc-socket.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-1433)

  Источник: [mongoc-socket.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-77) · [Адаптер LMX: db.lm2:7382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7382)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ec28b4a52c8c2216).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_inet_ntop`](../../docs/core_catalog/bindings/db.lm2#L8017)

  **Форма вызова [`mongoc_socket_inet_ntop`](../../docs/core_catalog/bindings/db.lm2#L8017):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_inet_ntop(input_rp input_buf input_buflen)
  ```

  **Реализация C:** [mongoc-socket.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-1520)

  Источник: [mongoc-socket.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-93) · [Адаптер LMX: db.lm2:8009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8009) · [mongoc-socket.c:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-1521)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_708cea12f2e8657c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_listen`](../../docs/core_catalog/bindings/db.lm2#L7403)

  **Форма вызова [`mongoc_socket_listen`](../../docs/core_catalog/bindings/db.lm2#L7403):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_listen(input_sock input_backlog)
  ```

  **Реализация C:** [mongoc-socket.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-917)

  Источник: [mongoc-socket.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-79) · [Адаптер LMX: db.lm2:7396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7396)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d8fb372e75dcc5b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_new`](../../docs/core_catalog/bindings/db.lm2#L1302)

  **Форма вызова [`mongoc_socket_new`](../../docs/core_catalog/bindings/db.lm2#L1302):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_new(input_domain input_type input_protocol)
  ```

  **Реализация C:** [mongoc-socket.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-958)

  Источник: [mongoc-socket.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:1293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1293)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fc5ac73e84445caa).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_poll`](../../docs/core_catalog/bindings/db.lm2#L7262)

  **Форма вызова [`mongoc_socket_poll`](../../docs/core_catalog/bindings/db.lm2#L7262):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_poll(input_sds input_nsds input_timeout)
  ```

  **Реализация C:** [mongoc-socket.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-285)

  Источник: [mongoc-socket.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-95) · [Адаптер LMX: db.lm2:7253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7253)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b20f3530cb438d0d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_recv`](../../docs/core_catalog/bindings/db.lm2#L7329)

  **Форма вызова [`mongoc_socket_recv`](../../docs/core_catalog/bindings/db.lm2#L7329):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_recv(input_sock input_buf input_buflen input_flags input_expire_at)
  ```

  **Реализация C:** [mongoc-socket.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-1047)

  Источник: [mongoc-socket.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-83) · [Адаптер LMX: db.lm2:7315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7315)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a6bb2f853cc2f4d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_send`](../../docs/core_catalog/bindings/db.lm2#L7279)

  **Форма вызова [`mongoc_socket_send`](../../docs/core_catalog/bindings/db.lm2#L7279):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_send(input_sock input_buf input_buflen input_expire_at)
  ```

  **Реализация C:** [mongoc-socket.c:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-1146)

  Источник: [mongoc-socket.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-87) · [Адаптер LMX: db.lm2:7267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7267)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_54f7d12408bb2999).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_sendv`](../../docs/core_catalog/bindings/db.lm2#L7377)

  **Форма вызова [`mongoc_socket_sendv`](../../docs/core_catalog/bindings/db.lm2#L7377):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_sendv(input_sock input_iov input_iovcnt input_expire_at)
  ```

  **Реализация C:** [mongoc-socket.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-1339)

  Источник: [mongoc-socket.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-89) · [Адаптер LMX: db.lm2:7365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7365)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_749190dce0ad60ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L7310)

  **Форма вызова [`mongoc_socket_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L7310):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_setsockopt(input_sock input_level input_optname input_optval input_optlen)
  ```

  **Реализация C:** [mongoc-socket.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=ru#line-1105)

  Источник: [mongoc-socket.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=ru#line-85) · [Адаптер LMX: db.lm2:7297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7297)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d852689b28afac91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_socket_get_socket`](../../docs/core_catalog/bindings/db.lm2#L12633)

  **Форма вызова [`mongoc_stream_socket_get_socket`](../../docs/core_catalog/bindings/db.lm2#L12633):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_socket_get_socket(input_stream)
  ```

  **Реализация C:** [mongoc-stream-socket.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-socket.c&lang=ru#line-246)

  Источник: [mongoc-stream-socket.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-socket.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:12628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12628)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_beb268dd898aabae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_socket_new`](../../docs/core_catalog/bindings/db.lm2#L12613)

  **Форма вызова [`mongoc_stream_socket_new`](../../docs/core_catalog/bindings/db.lm2#L12613):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_socket_new(input_socket)
  ```

  **Реализация C:** [mongoc-stream-socket.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-socket.c&lang=ru#line-317)

  Источник: [mongoc-stream-socket.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-socket.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:12608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12608)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_58b5b487470c1ad6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Потоки байтов и конфигурация обмена

| Аргументы | Назначение и использование |
| --- | --- |
| `stream`, `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `flags` | Поля заголовка и секций RPC: тип операции, длина, идентификаторы запроса/ответа, флаги и индекс нужной секции. |
| `host`, `fd`, `path` | Сокет или адрес назначения. addrlen описывает размер структуры адреса; domain/type/protocol выбирают семейство и вид сокета. |
| `timeout_msec`, `buf`, `count`, `iov`, `iovcnt`, `min_bytes`, `timeout_ms` | Буфер/массив буферов, объём передачи и срок ожидания. Имена с msec/ms задают миллисекунды; expire_at — абсолютный срок по контракту сокетного API. |
| `level`, `optname`, `optval`, `optlen`, `initiator`, `user_data`, `events` | Уровень и имя настройки сокета, значение и его размер; initiator создаёт поток с переданным user_data, events выбирает ожидаемые события. |

- [`db\document\mongoc_client_get_handshake_description`](../../docs/core_catalog/bindings/db.lm2#L5447)

  **Форма вызова [`mongoc_client_get_handshake_description`](../../docs/core_catalog/bindings/db.lm2#L5447):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_handshake_description(input_client input_server_id input_opts input_error)
  ```

  **Реализация C:** [mongoc-client.c:2764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2764)

  Источник: [mongoc-client.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-277) · [Адаптер LMX: db.lm2:5433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5433) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:5433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5433)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_757cf63add125718).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_stream_initiator`](../../docs/core_catalog/bindings/db.lm2#L5182)

  **Форма вызова [`mongoc_client_set_stream_initiator`](../../docs/core_catalog/bindings/db.lm2#L5182):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_stream_initiator(input_client input_initiator input_user_data)
  ```

  **Реализация C:** [mongoc-client.c:2343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2343)

  Источник: [mongoc-client.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-121) · [Адаптер LMX: db.lm2:5172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5172) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:5172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5172)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f56d9c528973eacb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_handshake_data_append`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_be90ed8e12fcbce7)

  Установите некоторые значения в нашей глобальной структуре рукопожатия. Эти значения будут отправлены на сервер как часть первоначального подтверждения соединения (привет). Если эта function вызывается более одного раза или после того, как мы подключились к монгоду, она ничего не сделает и вернет false. Он вернет true, если успешно установит значения.

  **Форма вызова `mongoc_handshake_data_append`:** Не удалось разрешить извлечённое исходное объявление

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Все argument являются необязательными.

  </details>

  **Реализация C:** [mongoc-handshake.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-handshake.c&lang=ru#line-892)

  Источник: [mongoc-handshake.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-handshake.c&lang=ru#line-882) · [mongoc-handshake.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-handshake.h&lang=ru#line-32) · [Описание LMX: databases_mongo_c_driver.lmx:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2173)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_be90ed8e12fcbce7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_buffered_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_05035cc02f2de152)

  **Форма вызова `mongoc_stream_buffered_new`:** Не удалось разрешить извлечённое исходное объявление

  **Реализация C:** [mongoc-stream-buffered.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-buffered.c&lang=ru#line-320)

  Источник: [mongoc-stream-buffered.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-buffered.h&lang=ru#line-32) · [Описание LMX: databases_mongo_c_driver.lmx:2402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2402)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_05035cc02f2de152).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_check_closed`](../../docs/core_catalog/bindings/db.lm2#L12680)

  **Форма вызова [`mongoc_stream_check_closed`](../../docs/core_catalog/bindings/db.lm2#L12680):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_check_closed(input_stream)
  ```

  <a id="worked-capi_45b83623a749cb91"></a>
  **Пример на LMX · `mongoc_stream_check_closed`**

  Сохраним ответ `mongoc_stream_check_closed` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_stream_check_closed(stream)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [mongoc-stream.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-383)

  Источник: [mongoc-stream.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:12670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12670)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_45b83623a749cb91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_close`](../../docs/core_catalog/bindings/db.lm2#L12659)

  mongoc_stream_close:

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`mongoc_stream_close`](../../docs/core_catalog/bindings/db.lm2#L12659):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_close(input_stream)
  ```

  **Реализация C:** [mongoc-stream.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-57)

  Источник: [mongoc-stream.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-48) · [mongoc-stream.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:12652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12652)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_007c555a6672ac0a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L12700)

  mongoc_stream_destroy:

  **Форма вызова [`mongoc_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L12700):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_destroy(input_stream)
  ```

  **Реализация C:** [mongoc-stream.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-108)

  Источник: [mongoc-stream.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-100) · [mongoc-stream.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=ru#line-64) · [Адаптер LMX: db.lm2:12694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12694)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9858a54ecd60c858).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_failed`](../../docs/core_catalog/bindings/db.lm2#L12708)

  mongoc_stream_failed:

  **Форма вызова [`mongoc_stream_failed`](../../docs/core_catalog/bindings/db.lm2#L12708):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_failed(input_stream)
  ```

  **Реализация C:** [mongoc-stream.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-84)

  Источник: [mongoc-stream.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-73) · [mongoc-stream.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:12694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12694)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b1445432eb2e2514).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_file_get_fd`](../../docs/core_catalog/bindings/db.lm2#L12623)

  **Форма вызова [`mongoc_stream_file_get_fd`](../../docs/core_catalog/bindings/db.lm2#L12623):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_file_get_fd(input_stream)
  ```

  **Реализация C:** [mongoc-stream-file.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.c&lang=ru#line-269)

  Источник: [mongoc-stream-file.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:12618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12618)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9b36b478530fd412).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_file_new`](../../docs/core_catalog/bindings/db.lm2#L1311)

  **Форма вызова [`mongoc_stream_file_new`](../../docs/core_catalog/bindings/db.lm2#L1311):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_file_new(input_fd)
  ```

  **Реализация C:** [mongoc-stream-file.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.c&lang=ru#line-221)

  Источник: [mongoc-stream-file.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:1306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1306)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_315802806209df26).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_file_new_for_path`](../../docs/core_catalog/bindings/db.lm2#L1413)

  **Форма вызова [`mongoc_stream_file_new_for_path`](../../docs/core_catalog/bindings/db.lm2#L1413):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_file_new_for_path(input_path input_flags input_mode)
  ```

  **Реализация C:** [mongoc-stream-file.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.c&lang=ru#line-244)

  Источник: [mongoc-stream-file.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1404)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_39b284c1c6723f47).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_flush`](../../docs/core_catalog/bindings/db.lm2#L12666)

  mongoc_stream_flush:

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`mongoc_stream_flush`](../../docs/core_catalog/bindings/db.lm2#L12666):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_flush(input_stream)
  ```

  **Реализация C:** [mongoc-stream.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-133)

  Источник: [mongoc-stream.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-124) · [mongoc-stream.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:12652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12652)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_96ed72cf085d70a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_get_base_stream`](../../docs/core_catalog/bindings/db.lm2#L12643)

  **Форма вызова [`mongoc_stream_get_base_stream`](../../docs/core_catalog/bindings/db.lm2#L12643):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_get_base_stream(input_stream)
  ```

  **Реализация C:** [mongoc-stream.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-294)

  Источник: [mongoc-stream.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=ru#line-58) · [Адаптер LMX: db.lm2:12638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12638)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_81dff6b6e4744a91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_get_tls_stream`](../../docs/core_catalog/bindings/db.lm2#L12648)

  **Форма вызова [`mongoc_stream_get_tls_stream`](../../docs/core_catalog/bindings/db.lm2#L12648):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_get_tls_stream(input_stream)
  ```

  **Реализация C:** [mongoc-stream.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-319)

  Источник: [mongoc-stream.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=ru#line-60) · [Адаптер LMX: db.lm2:12638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12638)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dd208adee074b314).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_poll`](../../docs/core_catalog/bindings/db.lm2#L7417)

  **Форма вызова [`mongoc_stream_poll`](../../docs/core_catalog/bindings/db.lm2#L7417):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_poll(input_streams input_nstreams input_timeout_ms)
  ```

  **Реализация C:** [mongoc-stream.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-330)

  Источник: [mongoc-stream.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=ru#line-96) · [Адаптер LMX: db.lm2:7408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7408) · [mongoc-stream.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=ru#line-91) · [Адаптер LMX: db.lm2:7408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7408)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_638f5fb1c7eaf09b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_read`](../../docs/core_catalog/bindings/db.lm2#L7532)

  mongoc_stream_read:

  **Результат:** -1 в случае сбоя, в противном случае количество прочитанных byte.

  **Форма вызова [`mongoc_stream_read`](../../docs/core_catalog/bindings/db.lm2#L7532):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_read(input_stream input_buf input_count input_min_bytes input_timeout_msec)
  ```

  **Реализация C:** [mongoc-stream.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-259)

  Источник: [mongoc-stream.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-243) · [mongoc-stream.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=ru#line-77) · [Адаптер LMX: db.lm2:7515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7515)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c44f81b93fff1c36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_readv`](../../docs/core_catalog/bindings/db.lm2#L7585)

  mongoc_stream_readv:

  **Результат:** количество прочитанных byte или -1 в случае сбоя.

  **Форма вызова [`mongoc_stream_readv`](../../docs/core_catalog/bindings/db.lm2#L7585):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_readv(input_stream input_iov input_iovcnt input_min_bytes input_timeout_msec)
  ```

  **Реализация C:** [mongoc-stream.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-222)

  Источник: [mongoc-stream.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-206) · [mongoc-stream.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=ru#line-74) · [Адаптер LMX: db.lm2:7568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7568)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c1f77bd7e501e69f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L7491)

  **Форма вызова [`mongoc_stream_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L7491):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_setsockopt(input_stream input_level input_optname input_optval input_optlen)
  ```

  **Реализация C:** [mongoc-stream.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-281)

  Источник: [mongoc-stream.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=ru#line-79) · [Адаптер LMX: db.lm2:7478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7478)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fcc7826f50bd2fc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_should_retry`](../../docs/core_catalog/bindings/db.lm2#L12685)

  **Форма вызова [`mongoc_stream_should_retry`](../../docs/core_catalog/bindings/db.lm2#L12685):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_should_retry(input_stream)
  ```

  **Реализация C:** [mongoc-stream.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-410)

  Источник: [mongoc-stream.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=ru#line-85) · [Адаптер LMX: db.lm2:12670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12670)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bd5edff7af94fea6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_timed_out`](../../docs/core_catalog/bindings/db.lm2#L12690)

  **Форма вызова [`mongoc_stream_timed_out`](../../docs/core_catalog/bindings/db.lm2#L12690):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_timed_out(input_stream)
  ```

  **Реализация C:** [mongoc-stream.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-399)

  Источник: [mongoc-stream.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=ru#line-83) · [Адаптер LMX: db.lm2:12670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12670)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7f7e6e7d75228f1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_tls_handshake`](../../docs/core_catalog/bindings/db.lm2#L7454)

  mongoc_stream_tls_handshake:

  **Форма вызова [`mongoc_stream_tls_handshake`](../../docs/core_catalog/bindings/db.lm2#L7454):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_tls_handshake(input_stream input_host input_timeout_msec input_events input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Исполняет танец рукопожатия TLS.

  </details>

  **Реализация C:** [mongoc-stream-tls.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.c&lang=ru#line-61)

  Источник: [mongoc-stream-tls.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.c&lang=ru#line-55) · [mongoc-stream-tls.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:7439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7439)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e4c0f0934d894425).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_tls_handshake_block`](../../docs/core_catalog/bindings/db.lm2#L7434)

  **Форма вызова [`mongoc_stream_tls_handshake_block`](../../docs/core_catalog/bindings/db.lm2#L7434):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_tls_handshake_block(input_stream input_host input_timeout_msec input_error)
  ```

  **Реализация C:** [mongoc-stream-tls.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.c&lang=ru#line-75)

  Источник: [mongoc-stream-tls.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:7422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7422) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:7422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7422)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d8204866ae1e07ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_tls_new_with_hostname`](../../docs/core_catalog/bindings/db.lm2#L7473)

  mongoc_stream_tls_new_with_hostname создает stream TLS.

  **Форма вызова [`mongoc_stream_tls_new_with_hostname`](../../docs/core_catalog/bindings/db.lm2#L7473):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_tls_new_with_hostname(input_base_stream input_host input_opt input_client)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Побочный эффект: можно установить для opt->allow_invalid_hostname значение true.

  Возвращает новый stream в случае успеха. Возвращает `NULL` в случае сбоя.

  </details>

  **Реализация C:** [mongoc-stream-tls.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.c&lang=ru#line-141)

  Источник: [mongoc-stream-tls.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.c&lang=ru#line-130) · [mongoc-stream-tls.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.h&lang=ru#line-41) · [Адаптер LMX: db.lm2:7459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7459)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_26ab5e748308fd26).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_tls_openssl_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e1e21fa4cfa3d9d6)

  --------------------------------------------------------------------------

  **Результат:** NULL в случае сбоя, в противном случае — mongoc_stream_t.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова `mongoc_stream_tls_openssl_new`:** Не удалось разрешить извлечённое исходное объявление

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_stream_tls_openssl_new --

  Создаёт новый mongoc_stream_tls_openssl_t для обмена с удалённым
  server через TLS stream.

  @base_stream должен быть stream, владение которым перейдёт
  созданному tls stream. Он будет использоваться для raw I/O.

  </details>

  **Реализация C:** [mongoc-stream-tls-openssl.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-openssl.c&lang=ru#line-832)

  Источник: [mongoc-stream-tls-openssl.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-openssl.c&lang=ru#line-811) · [mongoc-stream-tls-openssl.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-openssl.h&lang=ru#line-30) · [Описание LMX: databases_mongo_c_driver.lmx:2438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2438)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e1e21fa4cfa3d9d6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_tls_secure_channel_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d5f856518647a711)

  **Форма вызова `mongoc_stream_tls_secure_channel_new`:** Не удалось разрешить извлечённое исходное объявление

  **Реализация C:** [mongoc-stream-tls-secure-channel.c:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-secure-channel.c&lang=ru#line-1033)

  Источник: [mongoc-stream-tls-secure-channel.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-secure-channel.h&lang=ru#line-33) · [Описание LMX: databases_mongo_c_driver.lmx:2440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2440)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d5f856518647a711).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_tls_secure_transport_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_164493795b1450b5)

  **Форма вызова `mongoc_stream_tls_secure_transport_new`:** Не удалось разрешить извлечённое исходное объявление

  **Реализация C:** [mongoc-stream-tls-secure-transport.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-secure-transport.c&lang=ru#line-620)

  Источник: [mongoc-stream-tls-secure-transport.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-secure-transport.h&lang=ru#line-33) · [Описание LMX: databases_mongo_c_driver.lmx:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2442)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_164493795b1450b5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_write`](../../docs/core_catalog/bindings/db.lm2#L7510)

  mongoc_stream_write:

  **Результат:** -1 в случае сбоя, в противном случае количество записанных byte.

  **Форма вызова [`mongoc_stream_write`](../../docs/core_catalog/bindings/db.lm2#L7510):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_write(input_stream input_buf input_count input_timeout_msec)
  ```

  **Реализация C:** [mongoc-stream.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-186)

  Источник: [mongoc-stream.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-174) · [mongoc-stream.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=ru#line-72) · [Адаптер LMX: db.lm2:7496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7496)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_575286f2fe6c729f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_writev`](../../docs/core_catalog/bindings/db.lm2#L7563)

  mongoc_stream_writev:

  **Результат:** количество записанных byte или -1 в случае сбоя.

  **Форма вызова [`mongoc_stream_writev`](../../docs/core_catalog/bindings/db.lm2#L7563):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_writev(input_stream input_iov input_iovcnt input_timeout_msec)
  ```

  **Реализация C:** [mongoc-stream.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-151)

  Источник: [mongoc-stream.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=ru#line-140) · [mongoc-stream.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=ru#line-70) · [Адаптер LMX: db.lm2:7550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7550)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_11a88e7f389e0b8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
